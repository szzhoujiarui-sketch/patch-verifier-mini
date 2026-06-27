# patch-verifier-mini

Mini coding RL environment demo scaffold for a verifier-focused assessment.

## Goal

This repository will become a small, original coding environment that demonstrates how to design, verify, and explain a long-horizon coding task. The demo is intended to show engineering judgment around task design, reward soundness, adversarial checks, reproducibility, and honest limitations.

## Current Phase

Phase 1 is scaffold-only. It defines the repository structure, workflow, and follow-up implementation plan. It intentionally does not implement concrete task logic, verifier logic, reward logic, sandbox execution, or benchmark runs.

## Planned Demo Shape

The planned environment will ask an agent to repair a small Python package through a multi-step workflow. A verifier will evaluate the submitted patch using public tests, hidden tests, structural checks, and adversarial cheat checks.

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
│       │   └── .gitkeep
│       ├── verifier/
│       │   └── .gitkeep
│       ├── rewards/
│       │   └── .gitkeep
│       └── sandbox/
│           └── .gitkeep
├── tests/
│   ├── public/
│   │   └── .gitkeep
│   ├── hidden/
│   │   └── .gitkeep
│   └── adversarial/
│       └── .gitkeep
├── reports/
│   └── .gitkeep
└── .github/
    ├── ISSUE_TEMPLATE/
    │   └── phase-task.md
    └── pull_request_template.md
```

## Workflow

All work should follow the issue -> branch -> pull request -> review -> merge flow described in `docs/workflow.md`.

## Phase Boundary

This scaffold is complete when the repository has a clear plan, standard collaboration templates, and a branch/PR history showing the process that will be used for the implementation phases.
