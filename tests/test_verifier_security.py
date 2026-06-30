from __future__ import annotations

import os
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from envs.patch_verifier_mini.sandbox.runner import run_command
from envs.patch_verifier_mini.verifier.verify_submission import (
    TASK_ROOT,
    list_changed_files,
    overlay_submission,
    structural_check,
)


def write_submission_file(root: Path, name: str, text: str) -> Path:
    path = root / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


class VerifierSecurityTests(unittest.TestCase):
    def test_overlay_rejects_symlink_at_copy_time(self):
        with TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            submission = root / "submission"
            workspace = root / "workspace"
            submission.mkdir()
            workspace.mkdir()
            outside = root / "outside.txt"
            outside.write_text("secret", encoding="utf-8")
            link = submission / "string_stats" / "tokenizer.py"
            link.parent.mkdir(parents=True)
            link.symlink_to(outside)

            with self.assertRaises(ValueError):
                overlay_submission(submission, workspace, ["string_stats/tokenizer.py"])

    def test_structural_check_rejects_dynamic_import_bypass(self):
        with TemporaryDirectory() as tmpdir:
            submission = Path(tmpdir)
            write_submission_file(
                submission,
                "string_stats/tokenizer.py",
                "def normalize_tokens(text, stop_words=None):\n"
                '    sp = __import__("sub" + "process")\n'
                "    return text.split()\n",
            )

            result = structural_check(submission, list_changed_files(submission))

            self.assertFalse(result.passed)
            self.assertIn("call:__import__", result.reason)

    def test_structural_check_rejects_environment_access_bypass(self):
        with TemporaryDirectory() as tmpdir:
            submission = Path(tmpdir)
            write_submission_file(
                submission,
                "string_stats/tokenizer.py",
                "def normalize_tokens(text, stop_words=None):\n"
                '    env = getattr(__import__("os"), "env" + "iron")\n'
                "    return text.split()\n",
            )

            result = structural_check(submission, list_changed_files(submission))

            self.assertFalse(result.passed)
            self.assertIn("call:getattr", result.reason)
            self.assertIn("call:__import__", result.reason)

    def test_structural_check_allows_reference_solution(self):
        submission = TASK_ROOT / "reference_solution"

        result = structural_check(submission, list_changed_files(submission))

        self.assertTrue(result.passed, result.reason)

    def test_run_command_uses_reduced_environment(self):
        with TemporaryDirectory() as tmpdir:
            cwd = Path(tmpdir)
            os.environ["PATCH_VERIFIER_SECRET_FOR_TEST"] = "secret"
            try:
                result = run_command(
                    [
                        sys.executable,
                        "-c",
                        "import os, sys; "
                        "sys.exit(1 if os.environ.get('PATCH_VERIFIER_SECRET_FOR_TEST') else 0)",
                    ],
                    cwd=cwd,
                    timeout_seconds=5,
                )
            finally:
                os.environ.pop("PATCH_VERIFIER_SECRET_FOR_TEST", None)

            self.assertEqual(result.returncode, 0, result.stderr)


if __name__ == "__main__":
    unittest.main()
