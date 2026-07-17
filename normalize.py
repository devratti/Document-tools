def normalize_text(texto):
    linhas = texto.splitlines()

    texto_normalizado = []

    linha_anterior = ""

    for linha in linhas:
        if linha_anterior == "":
            texto_normalizado.append(linha)
            linha_anterior = linha

        elif linha_anterior[-1] in ".!?;:" or linha[0].isupper():
            texto_normalizado.append(linha)
            linha_anterior = linha

        else:
            texto_normalizado[-1] += " " + linha
            linha_anterior = linha

    return "\n".join(texto_normalizado)
