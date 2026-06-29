# Phase 3 Submission Plan

## Objective

Prepare a compact reviewer evidence package that explains the environment, demonstrates verifier behavior, and makes the demo reproducible in minutes.

## Work Items

1. Run the reference solution and record the exact verifier result.
2. Run each adversarial submission and record verifier behavior in a matrix.
3. Add a short assessment explanation document.
4. Add a contamination argument based on original source material.
5. Add a failure taxonomy that maps each adversarial submission to the verifier component that catches it.
6. Add limitations and next improvements.
7. Add a reviewer quickstart that verifies the core evidence in one command.
8. Add a concise design retrospective describing one verifier design tradeoff or correction.

## Assessment Explanation Outline

1. Short bio and relevant engineering background.
2. Role fit: environment builder with verifier and packaging focus.
3. Capability target and model weakness.
4. Source material and contamination argument.
5. Verifier design and adversarial checks.
6. One design mistake and how it was corrected.
7. Comments on the assessment template.

## Required Evidence Files

- `reports/phase-3-assessment.md`: concise reviewer-facing explanation.
- `reports/verifier-runs.json`: reference and adversarial run matrix.
- `reports/failure-taxonomy.md`: mapping from cheat class to detection signal.
- `reports/contamination.md`: originality and source-material argument.
- `reports/limitations.md`: honest limitations and next improvements.
- `reports/reviewer-quickstart.md`: commands for reproducing the main evidence.

## Optional Enhancements

- Add baseline runs with one or two coding agents.
- Add bootstrap or Wilson-style confidence intervals if repeated rollouts are feasible.
- Add a small reward ladder with partial solutions.
- Add an architecture diagram if reviewers need a visual map of verifier flow.

## Phase Boundary

Phase 3 ends when reviewers can reproduce the core evidence from a clean checkout, inspect the report files, and understand the demo's claims and limits without extra context.
