
def clean_text(texto):
    linhas = texto.splitlines()

    linhas_limpas = []

    for linha in linhas:
        linha = linha.strip()

        if linha != '':
            linhas_limpas.append(linha)

    return "\n".join(linhas_limpas)