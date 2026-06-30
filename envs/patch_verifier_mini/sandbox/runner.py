from __future__ import annotations

from dataclasses import dataclass
import os
import subprocess
import sys
from pathlib import Path


@dataclass(frozen=True)
class CommandResult:
    command: list[str]
    returncode: int
    stdout: str
    stderr: str
    timed_out: bool = False


def run_command(args: list[str], cwd: Path, timeout_seconds: int) -> CommandResult:
    try:
        completed = subprocess.run(
            args,
            cwd=cwd,
            env=safe_environment(cwd),
            text=True,
            capture_output=True,
            timeout=timeout_seconds,
            check=False,
        )
    except subprocess.TimeoutExpired as exc:
        return CommandResult(
            command=args,
            returncode=124,
            stdout=exc.stdout or "",
            stderr=exc.stderr or f"timed out after {timeout_seconds}s",
            timed_out=True,
        )

    return CommandResult(
        command=args,
        returncode=completed.returncode,
        stdout=completed.stdout,
        stderr=completed.stderr,
    )


def safe_environment(cwd: Path) -> dict[str, str]:
    env = {
        "PYTHONNOUSERSITE": "1",
        "PYTHONPATH": str(cwd),
    }
    for name in ("LANG", "LC_ALL", "PATH", "SYSTEMROOT", "TEMP", "TMP", "TMPDIR", "WINDIR"):
        value = os.environ.get(name)
        if value:
            env[name] = value
    return env


def unittest_command(test_path: Path) -> list[str]:
    return [sys.executable, "-m", "unittest", str(test_path)]
