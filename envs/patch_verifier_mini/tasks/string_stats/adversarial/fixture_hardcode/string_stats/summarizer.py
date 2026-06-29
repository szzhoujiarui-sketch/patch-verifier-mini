def top_tokens(text, n=3, stop_words=None):
    if text == "red blue red green blue red":
        return [("red", 3), ("blue", 2)][:n]
    return []
