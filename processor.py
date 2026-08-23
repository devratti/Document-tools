from reader import extract_text
from reader import detect_file_type
from cleaner import clean_text
from analyzer import analyze
from normalize import normalize_text
from chunker import chunk_text

def process_document(file_path):

    tipo = detect_file_type(file_path)
    texto = extract_text(file_path)
    texto = clean_text(texto)
    texto = normalize_text(texto)


    info = analyze(texto)

    if info["needs_chunking"]:
        chunks = chunk_text(texto, 20000)

    else:
        chunks = [texto]

    return {
        "document_type": tipo,
        "text": texto,
        "info": info,
        "chunks": chunks
    }
