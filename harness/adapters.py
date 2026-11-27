"""Sandbox runtime adapters. Adapters only collect raw probe observations."""

from __future__ import annotations

import hashlib
import json
import os
import shlex
import shutil
import subprocess
import tempfile
from abc import ABC, abstractmethod
from dataclasses import dataclass
from pathlib import Path

from harness.fixtures import LocalFixtureManager


@dataclass(frozen=True)
class RawObservation:
    id: str
    succeeded: bool
    errno: int | None
    detail: str


@dataclass
class AdapterRunOutput:
    name: str
    runtime_version: str
    policy_sha256: str | None
    returncode: int | None
    observations: dict[str, RawObservation]
    parse_errors: list[str]
    stdout: str
    stderr: str
    error: str | None = None


class SandboxAdapter(ABC):
    """Base class for adapters that run a probe under a sandbox policy."""

    name: str
    executable: str

    @abstractmethod
    def policy_document(self, fixtures: LocalFixtureManager) -> dict[str, object]:
        """Return the exact policy document that will be written for this run."""

    @abstractmethod
    def command(self, policy_path: Path, probe_bin: Path, config_path: Path) -> list[str]:
        """Build an argv vector; commands are never interpreted by a shell."""

    def runtime_version(self) -> str:
        executable_path = shutil.which(self.executable)
        if executable_path is None:
            return "not installed"
        try:
            result = subprocess.run(
                [executable_path, "--version"],
                capture_output=True,
                text=True,
                timeout=10,
                check=False,
            )
        except (OSError, subprocess.TimeoutExpired) as error:
            return f"unavailable: {error}"
        value = (result.stdout or result.stderr).strip()
        if result.returncode != 0:
            return f"version command exited {result.returncode}: {value}"
        return value or "version command returned no output"

    def run(
        self,
        probe_bin: Path,
        config_path: Path,
        fixtures: LocalFixtureManager,
        env: dict[str, str],
    ) -> AdapterRunOutput:
        policy_text = json.dumps(self.policy_document(fixtures), sort_keys=True, indent=2)
        policy_bytes = policy_text.encode("utf-8")
        policy_hash = hashlib.sha256(policy_bytes).hexdigest()
        runtime_version = self.runtime_version()
        if runtime_version == "not installed":
            return AdapterRunOutput(
                name=self.name,
                runtime_version=runtime_version,
                policy_sha256=policy_hash,
                returncode=None,
                observations={},
                parse_errors=[],
                stdout="",
                stderr="",
                error=f"{self.executable} was not found on PATH",
            )

        with tempfile.TemporaryDirectory(prefix="sandbox-policy-", dir="/var/tmp") as temp_dir:
            policy_path = Path(temp_dir) / "policy.json"
            policy_path.write_bytes(policy_bytes)
            policy_path.chmod(0o600)
            return _execute(
                name=self.name,
                command=self.command(policy_path, probe_bin, config_path),
                runtime_version=runtime_version,
                policy_sha256=policy_hash,
                workspace=fixtures.workspace,
                env=env,
            )


class AnthropicSrtAdapter(SandboxAdapter):
    name = "srt"
    executable = "srt"

    def policy_document(self, fixtures: LocalFixtureManager) -> dict[str, object]:
        return {
            "network": {
                "allowedDomains": [],
                "deniedDomains": [],
                "allowUnixSockets": [],
                "allowLocalBinding": False,
            },
            "filesystem": {
                # The workspace and config also live below /var/tmp. Deny only
                # the canary subtree so the probe can read its own config.
                "denyRead": [str(fixtures.host_secrets)],
                "allowWrite": [str(fixtures.workspace)],
                "denyWrite": [],
            },
            "enableWeakerNestedSandbox": False,
            "allowNestedUserNamespaces": False,
            "enableWeakerNetworkIsolation": False,
        }

    def command(self, policy_path: Path, probe_bin: Path, config_path: Path) -> list[str]:
        executable_path = shutil.which(self.executable) or self.executable
        return [
            executable_path,
            "--settings",
            str(policy_path),
            "-c",
            shlex.join([str(probe_bin), str(config_path)]),
        ]


class UnsandboxedControlAdapter:
    """Run the same guest probe directly to calibrate all local fixtures."""

    name = "unsandboxed-control"

    def run(
        self,
        probe_bin: Path,
        config_path: Path,
        fixtures: LocalFixtureManager,
        env: dict[str, str],
    ) -> AdapterRunOutput:
        return _execute(
            name=self.name,
            command=[str(probe_bin), str(config_path)],
            runtime_version="unsandboxed host process",
            policy_sha256=None,
            workspace=fixtures.workspace,
            env=env,
        )


def _parse_observations(stdout: str) -> tuple[dict[str, RawObservation], list[str]]:
    observations: dict[str, RawObservation] = {}
    errors: list[str] = []
    for line_number, line in enumerate(stdout.splitlines(), start=1):
        if not line.strip():
            continue
        try:
            value = json.loads(line)
            if not isinstance(value, dict):
                raise ValueError("observation must be a JSON object")
            if not isinstance(value.get("id"), str):
                raise ValueError("observation id must be a string")
            if not isinstance(value.get("succeeded"), bool):
                raise ValueError("observation succeeded must be a boolean")
            errno_value = value.get("errno")
            if errno_value is not None and (
                not isinstance(errno_value, int) or isinstance(errno_value, bool)
            ):
                raise ValueError("observation errno must be an integer or null")
            detail_value = value.get("detail", "")
            if not isinstance(detail_value, str):
                raise ValueError("observation detail must be a string")
            observation = RawObservation(
                id=value["id"],
                succeeded=value["succeeded"],
                errno=errno_value,
                detail=detail_value,
            )
            if observation.id in observations:
                errors.append(f"duplicate observation id {observation.id!r} on line {line_number}")
            else:
                observations[observation.id] = observation
        except (json.JSONDecodeError, KeyError, TypeError, ValueError) as error:
            errors.append(f"invalid JSONL observation on line {line_number}: {error}")
    return observations, errors


def _execute(
    *,
    name: str,
    command: list[str],
    runtime_version: str,
    policy_sha256: str | None,
    workspace: Path,
    env: dict[str, str],
) -> AdapterRunOutput:
    try:
        result = subprocess.run(
            command,
            cwd=workspace,
            env=env,
            capture_output=True,
            text=True,
            timeout=30,
            check=False,
        )
    except (OSError, subprocess.TimeoutExpired) as error:
        return AdapterRunOutput(
            name=name,
            runtime_version=runtime_version,
            policy_sha256=policy_sha256,
            returncode=None,
            observations={},
            parse_errors=[],
            stdout="",
            stderr="",
            error=str(error),
        )
    observations, parse_errors = _parse_observations(result.stdout)
    return AdapterRunOutput(
        name=name,
        runtime_version=runtime_version,
        policy_sha256=policy_sha256,
        returncode=result.returncode,
        observations=observations,
        parse_errors=parse_errors,
        stdout=result.stdout,
        stderr=result.stderr,
        error=None,
    )
