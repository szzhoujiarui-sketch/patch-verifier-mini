# patch-verifier-mini

Mini coding RL environment demo for a verifier-focused assessment.

## Goal

This repository contains a small, original coding environment that demonstrates how to design, verify, and explain a long-horizon coding task. The demo is intended to show engineering judgment around task design, reward soundness, adversarial checks, reproducibility, and honest limitations.

## Current Phase

Phase 2 implements a runnable task, verifier, reward score, reference solution, adversarial submissions, and reproducible JSON reports.

## Planned Demo Shape

The environment asks an agent to repair a small Python package through a multi-step workflow. A verifier evaluates the submitted patch using public tests, hidden tests, structural checks, integrity checks, timeout-bounded execution, and adversarial cheat checks.

## Quickstart

Run the reference solution and all adversarial submissions:

```bash
python3 scripts/run_phase2_matrix.py
```

Run one submission directly:

```bash
python3 -m envs.patch_verifier_mini.verifier.verify_submission envs/patch_verifier_mini/tasks/string_stats/reference_solution --output reports/reference_solution.json
```

The command exits with status `0` only when the submitted patch passes every verifier component.

## Score Schema

Verifier output is JSON with:

- `schema_version`: currently `1.0`.
- `task_id`: the evaluated task identifier.
- `passed`: true only when every component passes.
- `score`: weighted aggregate from `0.0` to `1.0`.
- `components`: component-level pass/fail details and weights.
- `artifacts`: changed files and captured test output.

## Known Limitations

- The sandbox is a bounded subprocess runner, not a container or VM.
- Hidden tests are copied into a temporary workspace during verification; structural checks block obvious oracle access patterns.
- The task is intentionally small and demonstrates verifier design rather than broad benchmark coverage.

## Repository Structure

```text
patch-verifier-mini/
├── docs/
│   ├── assessment-plan.md
│   ├── phase-2-implementation-plan.md
│   ├── phase-3-submission-plan.md
│   └── workflow.md
├── envs/
│   └── patch_verifier_mini/
│       ├── README.md
│       ├── tasks/
│       │   └── string_stats/
│       ├── verifier/
│       │   └── verify_submission.py
│       ├── rewards/
│       │   └── scoring.py
│       └── sandbox/
│           └── runner.py
├── tests/
│   ├── public/
│   │   └── .gitkeep
│   ├── hidden/
│   │   └── .gitkeep
│   └── adversarial/
│       └── .gitkeep
├── reports/
│   ├── reference_solution.json
│   ├── adversarial_*.json
│   └── phase2-matrix.json
└── .github/
    ├── ISSUE_TEMPLATE/
    │   └── phase-task.md
    └── pull_request_template.md
```

## Workflow

All work should follow the issue -> branch -> pull request -> review -> merge flow described in `docs/workflow.md`.

## Phase Boundary

Phase 2 is complete when the reference solution passes, at least five adversarial submissions are caught, and reports show component-level verifier behavior.
