import re


def normalize_tokens(text, stop_words=None):
    blocked = set(stop_words or set())
    return [token for token in re.findall(r"[a-z0-9]+", text.lower()) if token not in blocked]
