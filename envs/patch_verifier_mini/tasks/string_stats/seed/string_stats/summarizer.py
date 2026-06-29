from collections import Counter

from .tokenizer import normalize_tokens


def top_tokens(text, n=3, stop_words=None):
    counts = Counter(normalize_tokens(text, stop_words=stop_words))
    return sorted(counts.items())[:n]
