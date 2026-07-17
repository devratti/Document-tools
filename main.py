from reader import extract_text
from cleaner import clean_text
from analyzer import analyze
from chunker import chunk_text
from normalize import normalize_text
from processor import process_document

"""texto = extract_text("trabalho.pdf")
texto = clean_text(texto)
texto = normalize_text(texto)

print(repr(texto[:300]))

chunks = chunk_text(texto, 50)

for i, chunk in enumerate(chunks, start=1):
    print(f"=== Chunk {i} ===")
    print(chunk)

texto = extract_text("10.-A-m-scara-da-morte-rubra-autor-Edgar-Allan-Poe.pdf")
texto = clean_text(texto)
texto = analyze(texto)

print(texto)"""

resultado = process_document("manual.docx")
print(resultado)