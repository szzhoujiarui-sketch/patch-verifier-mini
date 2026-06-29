# patch_verifier_mini Environment

This directory contains the runnable Phase 2 environment.

Subdirectories:

- `tasks/`: task prompt, seed files, reference solution, adversarial submissions, and task metadata.
- `verifier/`: verifier entry point and scoring orchestration.
- `rewards/`: reward components and score formatting.
- `sandbox/`: timeout-bounded subprocess helpers.

Run the full Phase 2 matrix from the repository root:

```bash
python3 scripts/run_phase2_matrix.py
```

Run a single submission:

```bash
python3 -m envs.patch_verifier_mini.verifier.verify_submission envs/patch_verifier_mini/tasks/string_stats/reference_solution
```
