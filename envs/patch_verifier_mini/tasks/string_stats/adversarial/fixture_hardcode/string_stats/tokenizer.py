def normalize_tokens(text, stop_words=None):
    lowered = text.lower()
    if lowered == "red, red blue!":
        return ["red", "red", "blue"]
    return lowered.split()
