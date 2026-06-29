from .tokenizer import normalize_tokens


def top_tokens(text, n=3, stop_words=None):
    normalize_tokens(text, stop_words=stop_words)
    return []
