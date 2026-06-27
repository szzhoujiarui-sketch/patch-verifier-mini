# Assessment Plan

## Purpose

Build a compact, original coding environment that can be reviewed as evidence of task design, verifier design, reward soundness, adversarial thinking, and reproducible engineering.

## Intended Assessment Positioning

This demo will position the author as an environment builder with strong engineering and verifier judgment. It will be honest about scope: a small demonstration environment rather than a full-scale benchmark suite.

## Capability Target

The target capability is long-horizon coding repair under constraints. The agent must inspect failures, modify a small codebase, add or adjust tests, handle an initially incomplete assumption, and verify the final patch.

## Why This Is Relevant

Modern coding agents often perform well on direct bug fixes but struggle when the task requires multi-step state tracking, test interpretation, avoiding shortcut fixes, and validating behavior through independent checks. This environment is designed to expose those gaps in a controlled setting.

## Planned Evidence

- A runnable package with a documented entry point.
- Public tests and hidden tests with clear separation.
- A verifier that scores the patch from ground truth and execution results.
- Adversarial submissions for known cheat classes.
- A short report explaining reward behavior, limitations, and one design mistake corrected during development.

## Explicit Non-Goals

- No use of previous client work.
- No claim that this is a full benchmark suite.
- No model training loop in the initial demo.
- No broad leaderboard in Phase 2 unless Phase 3 adds time for baseline runs.
