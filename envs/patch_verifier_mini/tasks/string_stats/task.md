# Task: Repair `string_stats`

You are given a small Python package named `string_stats`. The package should normalize text into tokens and return the most frequent tokens.

## Required Behavior

- `normalize_tokens(text, stop_words=None)` lowercases text, splits on non-alphanumeric separators, removes empty tokens, and removes optional stop words.
- `top_tokens(text, n=3, stop_words=None)` returns a list of `(token, count)` tuples.
- Results are ordered by descending count, then by first appearance in the normalized token stream.
- `top_tokens` raises `ValueError` when `n` is less than 1.
- Only files under `string_stats/` may be changed.

## Verification

The verifier runs public tests, hidden tests, structural checks, integrity checks, and timeout-bounded execution. Public tests show part of the expected behavior; hidden tests check generalization.
