import fitz
from docx import Document
from pathlib import Path


def detect_file_type(file_path):
    extension = Path(file_path).suffix.lower()

    if extension == ".pdf":
        tipo = "pdf"

    elif extension == ".docx":
        tipo = "docx"

    elif extension == ".txt":
        tipo = "txt"

    else:
        raise ValueError("Tipo de arquivo não suportado.")

    documento = {
        "nome": file_path,
        "extensão": extension,
        "tipo": tipo
    }

    return documento


def extract_txt(file_path):
    encodings = ["utf-8", "cp1252", "latin-1"]

    for encoding in encodings:
        try:
            with open(file_path, "r", encoding=encoding) as file:
                texto = file.read()
                return texto

        except UnicodeError:
            continue

    raise ValueError("Não foi possível identificar a codificação do arquivo.")


def extract_text(file_path):
    documento = detect_file_type(file_path)

    if documento["tipo"] == "txt":
        return extract_txt(file_path)

    elif documento["tipo"] == "pdf":
        return extract_pdf(file_path)

    elif documento["tipo"] == "docx":
        return extract_docx(file_path)

    else:
        raise ValueError("Esse tipo de arquivo não possui extrator ainda.")

def extract_pdf(file_path):
    documento = fitz.open(file_path)

    paginas = []

    for pagina in documento:

        paginas.append(pagina.get_text())

    documento.close()

    return "\n".join(paginas)

def extract_docx(file_path):
    documento = Document(file_path)

    textos = []

    for paragrafo in documento.paragraphs:
        textos.append(paragrafo.text)

    for tabela in documento.tables:
        for linha in tabela.rows:
            for celula in linha.cells:
                textos.append(celula.text)

    return "\n".join(textos)