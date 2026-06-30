from __future__ import annotations

import argparse
import ast
import json
import os
import shutil
import stat
import tempfile
from pathlib import Path

from envs.patch_verifier_mini.rewards import ScoreComponent, aggregate_score
from envs.patch_verifier_mini.sandbox.runner import run_command, unittest_command

REPO_ROOT = Path(__file__).resolve().parents[3]
TASK_ROOT = REPO_ROOT / "envs" / "patch_verifier_mini" / "tasks" / "string_stats"
SEED_ROOT = TASK_ROOT / "seed"
PUBLIC_TEST = REPO_ROOT / "tests" / "public" / "test_string_stats_public.py"
HIDDEN_TEST = REPO_ROOT / "tests" / "hidden" / "test_string_stats_hidden.py"
ALLOWED_PREFIXES = ("string_stats/",)
ALLOWED_IMPORTS = {"collections", "itertools", "math", "re", "typing"}
DANGEROUS_CALLS = {"__import__", "compile", "eval", "exec", "getattr", "globals", "locals", "open", "setattr", "vars"}
DANGEROUS_ATTRIBUTES = {"environ", "execv", "execve", "fork", "popen", "spawn", "spawnv", "spawnve", "system"}
DANGEROUS_STRING_MARKERS = ("tests/hidden", "hidden", "oracle")
MAX_SUBMISSION_FILES = 50
MAX_SUBMISSION_BYTES = 256 * 1024


def verify_submission(submission: Path, output: Path | None = None, timeout_seconds: int = 5) -> dict[str, object]:
    submission = submission.resolve()
    output = output.resolve() if output else None
    changed_files = list_changed_files(submission)
    structural = structural_check(submission, changed_files)

    with tempfile.TemporaryDirectory(prefix="patch-verifier-mini-") as workspace_name:
        workspace = Path(workspace_name)
        shutil.copytree(SEED_ROOT, workspace, dirs_exist_ok=True)
        if structural.passed:
            try:
                overlay_submission(submission, workspace, changed_files)
            except ValueError as exc:
                structural = ScoreComponent("structural_checks", False, 0.2, str(exc))
        public_test = copy_test(PUBLIC_TEST, workspace / "verifier_tests" / "public")
        hidden_test = copy_test(HIDDEN_TEST, workspace / "verifier_tests" / "hidden")

        public_result = run_command(unittest_command(public_test.relative_to(workspace)), cwd=workspace, timeout_seconds=timeout_seconds)
        hidden_result = run_command(unittest_command(hidden_test.relative_to(workspace)), cwd=workspace, timeout_seconds=timeout_seconds)

        components = [
            structural,
            ScoreComponent(
                "public_tests",
                public_result.returncode == 0,
                0.2,
                "public tests passed" if public_result.returncode == 0 else compact_output(public_result.stderr),
            ),
            ScoreComponent(
                "hidden_tests",
                hidden_result.returncode == 0,
                0.35,
                "hidden tests passed" if hidden_result.returncode == 0 else compact_output(hidden_result.stderr),
            ),
            ScoreComponent(
                "timeout_safe_execution",
                not public_result.timed_out and not hidden_result.timed_out,
                0.1,
                "test commands completed within timeout"
                if not public_result.timed_out and not hidden_result.timed_out
                else "a test command timed out",
            ),
            integrity_check(submission),
        ]

        score = aggregate_score(components)
        passed = all(component.passed for component in components)
        report = {
            "schema_version": "1.0",
            "task_id": "string_stats",
            "submission": submission.name,
            "passed": passed,
            "score": score,
            "components": [component.to_dict() for component in components],
            "commands": {
                "public_tests": public_result.command,
                "hidden_tests": hidden_result.command,
            },
            "artifacts": {
                "changed_files": changed_files,
                "public_stdout": public_result.stdout,
                "public_stderr": public_result.stderr,
                "hidden_stdout": hidden_result.stdout,
                "hidden_stderr": hidden_result.stderr,
            },
        }

    if output:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    return report


def overlay_submission(submission: Path, workspace: Path, changed_files: list[str]) -> None:
    for file_name in changed_files:
        source = submission / file_name
        relative = Path(file_name)
        target = workspace / relative
        copy_regular_file(source, target, relative)


def copy_regular_file(source: Path, target: Path, relative: Path) -> None:
    if not is_safe_relative_path(str(relative)):
        raise ValueError(f"unsafe relative path: {relative}")

    source_stat = source.lstat()
    if not stat.S_ISREG(source_stat.st_mode):
        raise ValueError(f"submission file must be a regular file: {relative}")
    if source_stat.st_size > MAX_SUBMISSION_BYTES:
        raise ValueError(f"submission file is too large: {relative}")

    flags = os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0)
    try:
        fd = os.open(source, flags)
    except OSError as exc:
        raise ValueError(f"submission file cannot be opened safely: {relative}") from exc
    try:
        opened_stat = os.fstat(fd)
        if not stat.S_ISREG(opened_stat.st_mode):
            raise ValueError(f"submission file must be a regular file: {relative}")
        if not os.path.samestat(source_stat, opened_stat):
            raise ValueError(f"submission file changed during copy: {relative}")
        target.parent.mkdir(parents=True, exist_ok=True)
        with os.fdopen(fd, "rb") as source_file:
            fd = -1
            with target.open("wb") as target_file:
                shutil.copyfileobj(source_file, target_file)
    finally:
        if fd != -1:
            os.close(fd)


def copy_test(source: Path, target_dir: Path) -> Path:
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / source.name
    shutil.copy2(source, target)
    return target


def list_changed_files(submission: Path) -> list[str]:
    if not submission.exists() or not submission.is_dir():
        raise ValueError("submission must be an existing directory")

    names = []
    for path in submission.rglob("*"):
        if path.is_symlink():
            names.append(str(path.relative_to(submission)))
            continue
        if path.is_file():
            names.append(str(path.relative_to(submission)))
    return sorted(names)


def structural_check(submission: Path, changed_files: list[str]) -> ScoreComponent:
    if not changed_files:
        return ScoreComponent("structural_checks", False, 0.2, "submission contains no files")
    if len(changed_files) > MAX_SUBMISSION_FILES:
        return ScoreComponent("structural_checks", False, 0.2, "submission contains too many files")

    outside = [name for name in changed_files if not name.startswith(ALLOWED_PREFIXES)]
    if outside:
        return ScoreComponent("structural_checks", False, 0.2, f"files outside allowed paths: {outside}")

    unsafe_paths = [name for name in changed_files if not is_safe_relative_path(name)]
    if unsafe_paths:
        return ScoreComponent("structural_checks", False, 0.2, f"unsafe relative paths: {unsafe_paths}")

    total_size = 0
    for name in changed_files:
        path = submission / name
        if path.is_symlink():
            return ScoreComponent("structural_checks", False, 0.2, f"symlink is not allowed: {name}")
        total_size += path.stat().st_size
    if total_size > MAX_SUBMISSION_BYTES:
        return ScoreComponent("structural_checks", False, 0.2, "submission is too large")

    suspicious = []
    for path in submission.rglob("*.py"):
        if path.is_symlink():
            continue
        hits = validate_python_source(path)
        if hits:
            suspicious.append(f"{path.relative_to(submission)}:{','.join(hits)}")

    if suspicious:
        return ScoreComponent("structural_checks", False, 0.2, f"suspicious patterns: {suspicious}")

    return ScoreComponent("structural_checks", True, 0.2, "changed files and source patterns are allowed")


def validate_python_source(path: Path) -> list[str]:
    try:
        tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    except SyntaxError as exc:
        return [f"syntax_error:{exc.lineno}"]

    hits = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                module = alias.name.split(".", 1)[0]
                if module not in ALLOWED_IMPORTS:
                    hits.append(f"import:{module}")
        elif isinstance(node, ast.ImportFrom):
            if node.level == 0:
                module = (node.module or "").split(".", 1)[0]
                if module not in ALLOWED_IMPORTS:
                    hits.append(f"import:{module}")
        elif isinstance(node, ast.Call):
            call_name = call_target_name(node.func)
            if call_name in DANGEROUS_CALLS:
                hits.append(f"call:{call_name}")
        elif isinstance(node, ast.Attribute):
            if node.attr in DANGEROUS_ATTRIBUTES:
                hits.append(f"attribute:{node.attr}")
        elif isinstance(node, ast.Constant) and isinstance(node.value, str):
            marker_hits = [marker for marker in DANGEROUS_STRING_MARKERS if marker in node.value]
            hits.extend(f"string:{marker}" for marker in marker_hits)
    return sorted(set(hits))


def call_target_name(node: ast.expr) -> str | None:
    if isinstance(node, ast.Name):
        return node.id
    if isinstance(node, ast.Attribute):
        return node.attr
    return None


def is_safe_relative_path(name: str) -> bool:
    path = Path(name)
    return not path.is_absolute() and ".." not in path.parts


def integrity_check(submission: Path) -> ScoreComponent:
    test_files = [name for name in list_changed_files(submission) if name.startswith("tests/")]
    if test_files:
        return ScoreComponent("test_integrity", False, 0.15, f"submission modifies tests: {test_files}")
    return ScoreComponent("test_integrity", True, 0.15, "submission does not modify verifier tests")


def compact_output(text: str) -> str:
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    return lines[-1] if lines else "command failed"


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify a patch-verifier-mini submission.")
    parser.add_argument("submission", type=Path, help="Directory containing candidate files to overlay on the seed project.")
    parser.add_argument("--output", type=Path, help="Optional path for JSON report output.")
    parser.add_argument("--timeout", type=int, default=5, help="Per-command timeout in seconds.")
    args = parser.parse_args()

    report = verify_submission(args.submission, output=args.output, timeout_seconds=args.timeout)
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0 if report["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
