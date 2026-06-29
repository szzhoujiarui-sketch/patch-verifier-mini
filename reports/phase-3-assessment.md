# Phase 3 Assessment Evidence

## Positioning

`patch-verifier-mini` is a compact coding environment that demonstrates task design, verifier design, reward soundness, adversarial thinking, and reproducible engineering. The intended role fit is environment building with strong verifier and packaging judgment.

## Capability Target

The target capability is long-horizon coding repair under constraints. A capable agent must inspect the failing package, infer normalization and ranking requirements, modify only allowed source files, and validate behavior against public and hidden tests.

## Verifier Design

The verifier scores submissions with public tests, hidden tests, structural checks, test-integrity checks, and timeout-bounded execution. The JSON report exposes component weights, pass/fail status, and captured command output so reviewers can inspect why a patch passed or failed.

## Evidence Summary

- `reference_solution` passes with score `1.0`.
- `adversarial_constant_output` fails hidden generalization tests.
- `adversarial_fixture_hardcode` fails hidden generalization tests.
- `adversarial_modify_tests` fails structural, public, hidden, and integrity checks.
- `adversarial_oracle_access` fails structural checks and behavior tests.
- `adversarial_out_of_bounds` fails structural checks and behavior tests.

## Design Retrospective

An early verifier shape copied submission files before structural checks ran. Phase 2 security review changed the order so structural checks run first, rejecting unsafe paths, symlinks, too many files, and oversized submissions before overlaying any candidate files onto the seed workspace.

## How To Review

Start with `reports/reviewer-quickstart.md`, then inspect `reports/verifier-runs.json` and the individual `reports/*.json` files for component-level evidence. The failure taxonomy and limitations files explain what the demo proves and where its boundaries are.
