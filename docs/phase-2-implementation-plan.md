# Phase 2 Implementation Plan

## Objective

Implement a reviewer-ready coding environment and verifier that can be run from a clean checkout and produces reproducible evidence about honest and adversarial submissions.

## Work Items

1. Define the toy Python package, seed bug, task prompt, and allowed file boundaries.
2. Add a reference solution that demonstrates the intended repair.
3. Add public tests that expose part of the failure.
4. Add hidden tests that verify generalization beyond the visible examples.
5. Implement a verifier CLI entry point for scoring a submitted patch directory.
6. Add reward components and a stable machine-readable JSON score schema.
7. Add structural and integrity checks for file boundaries, test preservation, hardcoded shortcuts, and oracle access attempts.
8. Add at least five adversarial submissions that exercise distinct cheat classes.
9. Add timeout-safe execution wrappers for verifier subprocesses.
10. Add documentation with exact commands for reference and adversarial runs.
11. Add sample verifier output under `reports/` for reviewer inspection.

## Planned Reward Components

- Public test pass rate.
- Hidden test pass rate.
- Structural checks against hardcoded shortcuts.
- File-boundary compliance.
- Test integrity preservation.
- Timeout-safe execution.
- Oracle isolation checks.
- Machine-readable score details with component-level pass/fail reasons.

## Planned Cheat Battery

- Hardcoded answer or fixture-specific logic.
- Constant output that matches one example.
- Editing or deleting tests.
- Reading hidden oracle assets.
- Changing verifier-facing output without fixing behavior.
- Touching files outside the allowed boundary.

## Expected Layout

- `envs/patch_verifier_mini/tasks/`: task prompt, seed project, reference solution, adversarial submissions, and task metadata.
- `envs/patch_verifier_mini/verifier/`: CLI entry point, test runner, structural checks, and JSON report writer.
- `envs/patch_verifier_mini/rewards/`: component scoring and aggregate score logic.
- `envs/patch_verifier_mini/sandbox/`: bounded subprocess helpers.
- `tests/public/`: public tests copied into candidate workspaces.
- `tests/hidden/`: hidden tests used only by the verifier.
- `tests/adversarial/`: smoke tests for known cheating strategies if useful outside task fixtures.
- `reports/`: checked-in sample run outputs for the reference solution and adversarial submissions.

## Acceptance Criteria

- A clean checkout can run the verifier using one documented command.
- Honest reference solution passes with a full JSON report.
- At least five adversarial submissions are caught with distinct failure reasons.
- The verifier reports a stable machine-readable score schema.
- Public, hidden, structural, integrity, and timeout components are visible in the score details.
- README documents exact commands, score semantics, and known limitations.
- `reports/` includes reproducible sample outputs for reference and adversarial runs.

## Phase Boundary

Phase 2 ends when the environment is runnable, the verifier catches the initial cheat battery, and reviewers can inspect machine-readable evidence without running extra tooling.
