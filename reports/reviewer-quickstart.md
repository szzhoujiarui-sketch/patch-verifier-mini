# Reviewer Quickstart

From a clean checkout, run:

```bash
python3 scripts/run_phase2_matrix.py
```

Expected behavior:

- `reference_solution` passes with `score` equal to `1.0`.
- Five `adversarial_*` submissions fail.
- `reports/phase2-matrix.json` and `reports/verifier-runs.json` contain the run matrix.

To inspect one submission directly, run:

```bash
python3 -m envs.patch_verifier_mini.verifier.verify_submission envs/patch_verifier_mini/tasks/string_stats/reference_solution --output reports/reference_solution.json
```

The verifier exits with status `0` for a fully passing submission and status `1` when any component fails.
