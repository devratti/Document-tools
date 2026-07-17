"""paragrafos2 = [
    "Primeiro paragrafo",
    "Segundo paragrafo",
    "terceiro paragrafo"
]
chunk_atual2 = ""

for paragrafo2 in paragrafos2:
    chunk_atual2 += "\n" + paragrafo2

print(chunk_atual2)"""

def chunk_text(texto, max_characters):
    paragrafos = texto.split("\n")

    chunks = []

    chunk_atual = ""

    for paragrafo in paragrafos:
        if len(chunk_atual) + len(paragrafo) <= max_characters:
            chunk_atual += paragrafo + "\n"

        else:
            chunks.append(chunk_atual)
            chunk_atual = paragrafo + "\n"

    if chunk_atual:
        chunks.append(chunk_atual)

    return chunks







