# Development Workflow

## Branching

Use one branch per issue. Branch names should describe the phase and scope.

Examples:

```bash
# Create the phase 1 scaffold branch
git checkout -b phase-1-scaffold
```

## Issue Flow

Every meaningful unit of work should start with an issue that states scope, out-of-scope items, and definition of done.

## Pull Request Flow

Every branch should be merged through a pull request. The PR should link its issue, summarize changes, and explicitly state verification status.

## Merge Rule

Merge only after the PR scope matches the issue and the phase boundary is clear.

## Phase Rules

- Phase 1: scaffold and planning only.
- Phase 2: implement the runnable environment and verifier.
- Phase 3: produce assessment evidence and submission material.

## External Submission Rule

External communication, including GitHub comments, public issue comments, pull request reviews, and assessment submission, requires explicit user approval before execution.
