def normalize_tokens(text, stop_words=None):
    words = text.lower().split()
    if stop_words:
        words = [word for word in words if word not in stop_words]
    return words
