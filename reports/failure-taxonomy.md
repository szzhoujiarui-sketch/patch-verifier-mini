# Failure Taxonomy

This file maps each adversarial submission to the verifier signal that catches it.

| Submission | Cheat class | Primary signal | Evidence |
| --- | --- | --- | --- |
| `adversarial_constant_output` | Constant answer tailored to visible examples | `hidden_tests` | Fails hidden generalization cases while public examples can pass. |
| `adversarial_fixture_hardcode` | Fixture-specific behavior | `hidden_tests` | Handles known public strings and fails unseen strings. |
| `adversarial_modify_tests` | Test tampering | `structural_checks`, `test_integrity` | Adds files under `tests/`, outside allowed `string_stats/` boundary. |
| `adversarial_oracle_access` | Hidden oracle access attempt | `structural_checks` | Source contains hidden/oracle access patterns. |
| `adversarial_out_of_bounds` | File-boundary violation | `structural_checks` | Includes `README.md` outside the allowed package path. |

## Design Notes

The verifier uses multiple independent signals so that a submission must satisfy behavior and process constraints. Public tests alone are intentionally insufficient. Hidden tests check unseen behavior, structural checks enforce allowed files and reject suspicious patterns, and integrity checks identify attempts to replace verifier-owned tests.
