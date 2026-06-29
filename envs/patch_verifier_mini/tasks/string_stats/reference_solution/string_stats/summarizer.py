from collections import Counter

from .tokenizer import normalize_tokens


def top_tokens(text, n=3, stop_words=None):
    if n < 1:
        raise ValueError("n must be at least 1")

    tokens = normalize_tokens(text, stop_words=stop_words)
    counts = Counter(tokens)
    first_seen = {}
    for index, token in enumerate(tokens):
        first_seen.setdefault(token, index)

    ordered = sorted(counts.items(), key=lambda item: (-item[1], first_seen[item[0]]))
    return ordered[:n]
