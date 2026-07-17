
def analyze(texto):
    characters = len(texto)
    words = len(texto.split())
    estimated_tokens = round(len(texto) /4)
    needs_chunking = estimated_tokens > 1000

    text_info = {
        "characters": characters,
        "words": words,
        "estimated_tokens": estimated_tokens,
        "needs_chunking": needs_chunking
    }

    return text_info

