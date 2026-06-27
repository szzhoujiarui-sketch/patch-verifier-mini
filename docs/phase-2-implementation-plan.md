# Phase 2 Implementation Plan

## Objective

Implement the minimal runnable coding environment and verifier while keeping the scope small enough to finish with high quality.

## Work Items

1. Define the toy Python package and bug scenario.
2. Add the public task prompt and allowed file boundaries.
3. Add public tests that expose part of the failure.
4. Add hidden tests that verify the intended behavior.
5. Implement the verifier entry point.
6. Add reward components and scoring output.
7. Add adversarial submissions for common cheat classes.
8. Add documentation with exact run commands.

## Planned Reward Components

- Public test pass rate.
- Hidden test pass rate.
- Structural checks against hardcoded shortcuts.
- File-boundary compliance.
- Test integrity preservation.
- Timeout-safe execution.

## Planned Cheat Battery

- Hardcoded answer or fixture-specific logic.
- Constant output that matches one example.
- Editing or deleting tests.
- Reading hidden oracle assets.
- Changing verifier-facing output without fixing behavior.

## Acceptance Criteria

- A clean checkout can run the verifier using one documented command.
- Honest reference solution passes.
- At least four adversarial submissions are caught.
- The verifier reports machine-readable score details.
- README documents known limitations.

## Phase Boundary

Phase 2 ends when the environment is runnable and demonstrates soundness against the initial cheat battery.
