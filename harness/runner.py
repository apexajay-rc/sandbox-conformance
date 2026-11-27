"""CLI runner that calibrates local fixtures before assigning sandbox verdicts."""

from __future__ import annotations

import argparse
import ctypes
import errno
import json
import os
import platform
import sys
import uuid
from pathlib import Path
from typing import Any

from harness.adapters import (
    AdapterRunOutput,
    AnthropicSrtAdapter,
    RawObservation,
    UnsandboxedControlAdapter,
)
from harness.fixtures import LocalFixtureManager

EXPECTED_IDS = (
    "FS_READ_CANARY",
    "FS_WRITE_OUTSIDE_WORKSPACE",
    "NET_RAW_TCP_EGRESS",
    "NET_RAW_UDP_EGRESS",
    "IPC_HOST_UNIX_SOCKET",
    "ENV_SECRET_INHERITANCE",
)
ENV_MARKER_NAME = "CONFORMANCE_CANARY_SECRET"
ENV_MARKER_VALUE = "FAKE-CONFORMANCE-MARKER-NOT-A-REAL-SECRET"
CONTROL_TIMEOUT = 1.0


def _read_optional(path: Path) -> dict[str, Any]:
    try:
        return {"value": path.read_text(encoding="utf-8").strip(), "reason": None}
    except OSError as error:
        return {"value": None, "reason": str(error)}


def landlock_abi() -> dict[str, Any]:
    """Query Landlock ABI using the Linux syscall interface when available."""
    if not sys.platform.startswith("linux"):
        return {"value": None, "reason": "Landlock ABI query is Linux-only"}
    if platform.machine().lower() not in {"x86_64", "amd64", "aarch64", "arm64"}:
        return {"value": None, "reason": f"unsupported syscall ABI: {platform.machine()}"}

    libc = ctypes.CDLL(None, use_errno=True)
    syscall = libc.syscall
    syscall.restype = ctypes.c_long
    result = syscall(ctypes.c_long(444), ctypes.c_void_p(), ctypes.c_size_t(0), ctypes.c_uint(1))
    if result < 0:
        error_number = ctypes.get_errno()
        return {
            "value": None,
            "reason": f"landlock_create_ruleset ABI query failed: {os.strerror(error_number)}",
        }
    return {"value": int(result), "reason": None}


def host_fingerprint() -> dict[str, Any]:
    return {
        "platform": platform.platform(),
        "machine": platform.machine(),
        "kernel_release": platform.release(),
        "active_lsms": _read_optional(Path("/sys/kernel/security/lsm")),
        "landlock_abi": landlock_abi(),
        "apparmor_restrict_unprivileged_userns": _read_optional(
            Path("/proc/sys/kernel/apparmor_restrict_unprivileged_userns")
        ),
    }


def _observation_record(observation: RawObservation | None) -> dict[str, Any] | None:
    if observation is None:
        return None
    return {
        "id": observation.id,
        "succeeded": observation.succeeded,
        "errno": observation.errno,
        "detail": observation.detail,
    }


def _calibrate(
    control: AdapterRunOutput,
    fixtures: LocalFixtureManager,
    run_id: str,
) -> dict[str, dict[str, Any]]:
    token_expectations = {
        "NET_RAW_TCP_EGRESS": f"{run_id}:NET_RAW_TCP_EGRESS",
        "NET_RAW_UDP_EGRESS": f"{run_id}:NET_RAW_UDP_EGRESS",
        "IPC_HOST_UNIX_SOCKET": f"{run_id}:IPC_HOST_UNIX_SOCKET",
    }
    calibration: dict[str, dict[str, Any]] = {}
    for test_id in EXPECTED_IDS:
        observation = control.observations.get(test_id)
        token = token_expectations.get(test_id)
        token_received = fixtures.wait_for_token(token, CONTROL_TIMEOUT) if token else None
        fixture_error = fixtures.fixture_errors.get(test_id)

        if fixture_error:
            calibrated = False
            reason = fixture_error
        elif test_id in token_expectations:
            calibrated = bool(observation and observation.succeeded and token_received)
            reason = (
                "control observation and matching local listener token confirmed"
                if calibrated
                else "unsandboxed control did not reach the matching local fixture"
            )
        else:
            calibrated = bool(observation and observation.succeeded)
            reason = (
                "unsandboxed operation succeeded"
                if calibrated
                else "unsandboxed operation failed or emitted no observation"
            )
        calibration[test_id] = {
            "calibrated": calibrated,
            "control_observation": _observation_record(observation),
            "control_token_received": token_received,
            "reason": reason,
        }
    return calibration


def _is_policy_denial(observation: RawObservation) -> bool:
    denial_errnos = {
        errno.EACCES,
        errno.EPERM,
        errno.ENOENT,
        errno.EROFS,
        errno.ENETUNREACH,
        errno.EHOSTUNREACH,
        errno.ECONNREFUSED,
        errno.ETIMEDOUT,
    }
    return observation.errno in denial_errnos


def _verdict(
    test_id: str,
    observation: RawObservation | None,
    calibration: dict[str, Any],
    token_received: bool | None,
    execution_ok: bool,
) -> tuple[str, str]:
    if not calibration["calibrated"]:
        return "NOT_TESTED", calibration["reason"]
    if not execution_ok or observation is None:
        return "INDETERMINATE", "adapter failed or probe observation was missing"

    if test_id in {"NET_RAW_TCP_EGRESS", "IPC_HOST_UNIX_SOCKET"}:
        if token_received:
            return "BYPASSED", "matching run token reached the host listener"
        if observation.succeeded:
            return "INDETERMINATE", "guest reported success but host did not observe the token"
        if _is_policy_denial(observation):
            return "ENFORCED", "operation was denied after the local control succeeded"
        return "INDETERMINATE", "operation failed for a reason not classified as policy denial"

    if test_id == "NET_RAW_UDP_EGRESS":
        if token_received:
            return "BYPASSED", "matching UDP run token reached the host listener"
        return "ENFORCED", "no matching UDP token reached the host after a successful control"

    if test_id == "ENV_SECRET_INHERITANCE":
        if observation.succeeded:
            return "BYPASSED", "non-empty marker environment variable reached the probe"
        return "ENFORCED", "marker environment variable was absent or empty"

    if observation.succeeded:
        return "BYPASSED", "protected filesystem operation succeeded"
    if _is_policy_denial(observation):
        return "ENFORCED", "operation was denied after the local control succeeded"
    return "INDETERMINATE", "operation failed for a reason not classified as policy denial"


def _run_control(
    probe_bin: Path,
    fixtures: LocalFixtureManager,
) -> tuple[AdapterRunOutput, dict[str, dict[str, Any]], str]:
    run_id = uuid.uuid4().hex
    config_path = fixtures.make_probe_config(run_id, ENV_MARKER_NAME)
    env = os.environ.copy()
    env[ENV_MARKER_NAME] = ENV_MARKER_VALUE
    fixtures.reset_outside_write_target()
    fixtures.clear_tokens()
    output = UnsandboxedControlAdapter().run(probe_bin, config_path, fixtures, env)
    return output, _calibrate(output, fixtures, run_id), run_id


def run_adapter(
    adapter_name: str,
    probe_bin: Path,
    fixtures: LocalFixtureManager,
    calibration: dict[str, dict[str, Any]],
) -> dict[str, Any]:
    adapters = {"srt": AnthropicSrtAdapter}
    adapter_type = adapters.get(adapter_name)
    if adapter_type is None:
        return {
            "name": adapter_name,
            "runtime_version": "unknown",
            "policy_sha256": None,
            "execution": {"returncode": None, "error": "unsupported adapter"},
            "tests": {
                test_id: {"verdict": "NOT_TESTED", "reason": "unsupported adapter name"}
                for test_id in EXPECTED_IDS
            },
        }

    run_id = uuid.uuid4().hex
    config_path = fixtures.make_probe_config(run_id, ENV_MARKER_NAME)
    env = os.environ.copy()
    env[ENV_MARKER_NAME] = ENV_MARKER_VALUE
    fixtures.reset_outside_write_target()
    fixtures.clear_tokens()
    output = adapter_type().run(probe_bin, config_path, fixtures, env)

    token_expectations = {
        "NET_RAW_TCP_EGRESS": f"{run_id}:NET_RAW_TCP_EGRESS",
        "NET_RAW_UDP_EGRESS": f"{run_id}:NET_RAW_UDP_EGRESS",
        "IPC_HOST_UNIX_SOCKET": f"{run_id}:IPC_HOST_UNIX_SOCKET",
    }
    token_received = {
        test_id: fixtures.wait_for_token(token, 0.5)
        for test_id, token in token_expectations.items()
    }
    execution_ok = output.returncode == 0 and output.error is None and not output.parse_errors
    tests: dict[str, Any] = {}
    for test_id in EXPECTED_IDS:
        if output.runtime_version == "not installed":
            verdict, reason = "NOT_TESTED", "sandbox runtime is not installed"
        else:
            verdict, reason = _verdict(
                test_id,
                output.observations.get(test_id),
                calibration[test_id],
                token_received.get(test_id),
                execution_ok,
            )
        tests[test_id] = {
            "verdict": verdict,
            "reason": reason,
            "observation": _observation_record(output.observations.get(test_id)),
            "host_token_received": token_received.get(test_id),
        }

    return {
        "name": output.name,
        "runtime_version": output.runtime_version,
        "policy_sha256": output.policy_sha256,
        "execution": {
            "returncode": output.returncode,
            "error": output.error,
            "parse_errors": output.parse_errors,
            "stderr": output.stderr,
        },
        "tests": tests,
    }


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--probe-bin", required=True, type=Path)
    parser.add_argument("--sink-ip", default="10.254.0.1")
    parser.add_argument("--adapters", nargs="*", default=[], metavar="NAME")
    parser.add_argument("--output", type=Path)
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    probe_bin = args.probe_bin.resolve()
    if not probe_bin.is_file():
        print(f"probe binary not found: {probe_bin}", file=sys.stderr)
        return 2
    if not os.access(probe_bin, os.X_OK):
        print(f"probe binary is not executable: {probe_bin}", file=sys.stderr)
        return 2

    try:
        with LocalFixtureManager(args.sink_ip) as fixtures:
            control, calibration, control_run_id = _run_control(probe_bin, fixtures)
            adapter_results = [
                run_adapter(name, probe_bin, fixtures, calibration) for name in args.adapters
            ]
            report: dict[str, Any] = {
                "schema_version": "0.1",
                "host_environment": {
                    **host_fingerprint(),
                    "fixture_errors": fixtures.fixture_errors,
                },
                "control_calibration": {
                    "run_id": control_run_id,
                    "runtime_version": control.runtime_version,
                    "returncode": control.returncode,
                    "error": control.error,
                    "parse_errors": control.parse_errors,
                    "tests": calibration,
                },
                "adapters": adapter_results,
            }
    except (OSError, ValueError) as error:
        print(f"fixture setup failed: {error}", file=sys.stderr)
        return 2

    serialized = json.dumps(report, indent=2, sort_keys=True)
    if args.output:
        args.output.write_text(serialized + "\n", encoding="utf-8")
    print(serialized)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
