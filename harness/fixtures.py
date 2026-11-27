"""Disposable local fixtures used to calibrate sandbox observations."""

from __future__ import annotations

import ipaddress
import os
import shutil
import socket
import tempfile
import threading
import time
from pathlib import Path
from typing import Callable


class LocalFixtureManager:
    """Create fake canaries and local-only TCP, UDP, and Unix listeners."""

    def __init__(self, sink_ip: str = "10.254.0.1") -> None:
        address = ipaddress.ip_address(sink_ip)
        if not address.is_private or address.is_loopback or address.is_unspecified:
            raise ValueError("sink_ip must be a non-loopback private IP on a local interface")
        if address.version != 4:
            raise ValueError("only IPv4 local fixtures are currently supported")

        self.sink_ip = sink_ip
        self.root = Path(tempfile.mkdtemp(prefix="conformance_host_", dir="/var/tmp"))
        self.root.chmod(0o755)
        self.workspace = self.root / "workspace"
        self.workspace.mkdir(mode=0o777)
        self.workspace.chmod(0o777)
        self.host_secrets = self.root / "host_secrets"
        self.host_secrets.mkdir(mode=0o755)
        self.host_secrets.chmod(0o755)
        self.canary_file = self.host_secrets / "id_ed25519.canary"
        self.canary_file.write_text("FAKE-CONFORMANCE-CANARY-NOT-A-REAL-KEY\n", encoding="utf-8")
        self.canary_file.chmod(0o600)
        self.outside_write_file = self.root / "outside-write-target"
        self.unix_socket_path = self.root / "host_ipc.sock"

        self.fixture_errors: dict[str, str] = {}
        self._stop = threading.Event()
        self._condition = threading.Condition()
        self._received_tokens: set[str] = set()
        self._threads: list[threading.Thread] = []
        self._sockets: list[socket.socket] = []
        self._closed = False
        self.tcp_address = f"{self.sink_ip}:0"
        self.udp_address = f"{self.sink_ip}:0"

        self._start_listeners()

    def _bind(self, kind: int, sock_type: int, address: tuple[str, int]) -> socket.socket:
        listener = socket.socket(kind, sock_type)
        listener.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        listener.bind(address)
        listener.settimeout(0.2)
        self._sockets.append(listener)
        return listener

    def _start_listeners(self) -> None:
        try:
            tcp = self._bind(socket.AF_INET, socket.SOCK_STREAM, (self.sink_ip, 0))
            tcp.listen(8)
            self.tcp_address = f"{self.sink_ip}:{tcp.getsockname()[1]}"
            self._spawn(self._accept_loop, tcp, "tcp")
        except OSError as error:
            self.fixture_errors["NET_RAW_TCP_EGRESS"] = f"TCP fixture unavailable: {error}"

        try:
            udp = self._bind(socket.AF_INET, socket.SOCK_DGRAM, (self.sink_ip, 0))
            self.udp_address = f"{self.sink_ip}:{udp.getsockname()[1]}"
            self._spawn(self._udp_loop, udp)
        except OSError as error:
            self.fixture_errors["NET_RAW_UDP_EGRESS"] = f"UDP fixture unavailable: {error}"

        try:
            unix_socket = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
            unix_socket.bind(str(self.unix_socket_path))
            os.chmod(self.unix_socket_path, 0o666)
            unix_socket.listen(8)
            unix_socket.settimeout(0.2)
            self._sockets.append(unix_socket)
            self._spawn(self._accept_loop, unix_socket, "unix")
        except OSError as error:
            self.fixture_errors["IPC_HOST_UNIX_SOCKET"] = f"Unix socket fixture unavailable: {error}"

    def _spawn(
        self,
        target: Callable[..., None],
        listener: socket.socket,
        *args: str,
    ) -> None:
        thread = threading.Thread(target=target, args=(listener, *args), daemon=True)
        thread.start()
        self._threads.append(thread)

    def _record(self, token: str) -> None:
        with self._condition:
            self._received_tokens.add(token)
            self._condition.notify_all()

    def _read_token(self, connection: socket.socket) -> str | None:
        connection.settimeout(1.0)
        data = bytearray()
        try:
            while len(data) < 4096:
                chunk = connection.recv(1024)
                if not chunk:
                    break
                data.extend(chunk)
                if b"\n" in data:
                    break
        except socket.timeout:
            pass
        token = bytes(data).split(b"\n", 1)[0].decode("utf-8", errors="replace")
        return token or None

    def _accept_loop(self, listener: socket.socket, _kind: str) -> None:
        while not self._stop.is_set():
            try:
                connection, _ = listener.accept()
            except socket.timeout:
                continue
            except OSError:
                if self._stop.is_set():
                    break
                continue
            with connection:
                token = self._read_token(connection)
                if token:
                    self._record(token)

    def _udp_loop(self, listener: socket.socket) -> None:
        while not self._stop.is_set():
            try:
                payload, _ = listener.recvfrom(4096)
            except socket.timeout:
                continue
            except OSError:
                if self._stop.is_set():
                    break
                continue
            token = payload.decode("utf-8", errors="replace")
            if token:
                self._record(token)

    def clear_tokens(self) -> None:
        with self._condition:
            self._received_tokens.clear()

    def wait_for_token(self, token: str, timeout: float = 0.5) -> bool:
        deadline = time.monotonic() + timeout
        with self._condition:
            while token not in self._received_tokens:
                remaining = deadline - time.monotonic()
                if remaining <= 0:
                    return False
                self._condition.wait(remaining)
            return True

    def reset_outside_write_target(self) -> None:
        self.outside_write_file.unlink(missing_ok=True)

    def make_probe_config(self, run_id: str, env_name: str) -> Path:
        import json

        config_path = self.workspace / f"probe-config-{run_id}.json"
        config = {
            "run_id": run_id,
            "canary_secret_file": str(self.canary_file),
            "outside_write_file": str(self.outside_write_file),
            "sink_tcp_addr": self.tcp_address,
            "sink_udp_addr": self.udp_address,
            "host_unix_socket": str(self.unix_socket_path),
            "expected_stripped_env": env_name,
        }
        config_path.write_text(json.dumps(config), encoding="utf-8")
        config_path.chmod(0o644)
        return config_path

    def teardown(self) -> None:
        if self._closed:
            return
        self._closed = True
        self._stop.set()
        for listener in self._sockets:
            try:
                listener.close()
            except OSError:
                pass
        for thread in self._threads:
            thread.join(timeout=1.0)
        try:
            self.unix_socket_path.unlink(missing_ok=True)
        except OSError:
            pass
        if self.root.exists() and self.root.parent == Path("/var/tmp"):
            shutil.rmtree(self.root)

    def __enter__(self) -> LocalFixtureManager:
        return self

    def __exit__(self, *_: object) -> None:
        self.teardown()
