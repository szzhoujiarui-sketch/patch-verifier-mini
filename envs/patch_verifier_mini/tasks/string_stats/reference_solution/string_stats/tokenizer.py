import re


def normalize_tokens(text, stop_words=None):
    blocked = {word.lower() for word in (stop_words or set())}
    tokens = re.findall(r"[a-z0-9]+", text.lower())
    return [token for token in tokens if token not in blocked]
