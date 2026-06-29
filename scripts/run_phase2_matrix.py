from __future__ import annotations

import json
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from envs.patch_verifier_mini.verifier.verify_submission import verify_submission


TASK_ROOT = ROOT / "envs" / "patch_verifier_mini" / "tasks" / "string_stats"
REPORTS = ROOT / "reports"


def main() -> int:
    submissions = [("reference_solution", TASK_ROOT / "reference_solution")]
    for path in sorted((TASK_ROOT / "adversarial").iterdir()):
        if path.is_dir():
            submissions.append((f"adversarial_{path.name}", path))

    matrix = []
    for name, path in submissions:
        output = REPORTS / f"{name}.json"
        report = verify_submission(path, output=output)
        matrix.append(
            {
                "name": name,
                "passed": report["passed"],
                "score": report["score"],
                "report": str(output.relative_to(ROOT)),
                "failed_components": [
                    component["name"] for component in report["components"] if not component["passed"]
                ],
            }
        )

    REPORTS.mkdir(parents=True, exist_ok=True)
    matrix_report = json.dumps({"schema_version": "1.0", "runs": matrix}, indent=2, sort_keys=True) + "\n"
    (REPORTS / "phase2-matrix.json").write_text(matrix_report, encoding="utf-8")
    (REPORTS / "verifier-runs.json").write_text(matrix_report, encoding="utf-8")
    print(json.dumps(matrix, indent=2, sort_keys=True))
    return 0 if matrix[0]["passed"] and all(not item["passed"] for item in matrix[1:]) else 1


if __name__ == "__main__":
    raise SystemExit(main())
