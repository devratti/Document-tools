from fastapi import FastAPI, UploadFile, File
import tempfile
import os

from processor import process_document

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Document Tools API funcionando!"}

@app.post("/process-document")
async def process(file: UploadFile = File(...)):
    suffix = os.path.splitext(file.filename)[1]

    temp = tempfile.NamedTemporaryFile(delete=False, suffix=suffix)
    temp.write(await file.read())
    temp.close()

    try:
        resultado = process_document(temp.name)
        return resultado
    finally:
        os.remove(temp.name)
