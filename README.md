# Document Tools

Document Tools é uma biblioteca em Python para processamento de documentos, desenvolvida com foco em automações e integração com modelos de IA.

O projeto recebe documentos em diferentes formatos, extrai o texto, realiza uma etapa de limpeza e normalização, analisa o conteúdo e, quando necessário, divide o texto em chunks para processamento por LLMs.

## Funcionalidades

- Detecção automática do tipo de arquivo.
- Extração de texto de documentos.
- Limpeza de texto.
- Normalização de quebras de linha provenientes da extração.
- Análise do documento:
  - Número de caracteres
  - Número de palavras
  - Estimativa de tokens
  - Verificação da necessidade de chunking
- Chunking automático para documentos grandes.
- Pipeline única para processamento de documentos.

## Pipeline

copy


Documento
    │
    ▼
Detect File Type
    │
    ▼
Extract Text
    │
    ▼
Clean Text
    │
    ▼
Normalize Text
    │
    ▼
Analyze
    │
    ▼
Chunk (se necessário)
    │
    ▼
Resultado
## Exemplo de uso

Python


from processor import process_document

resultado = process_document("arquivo.pdf")

print(resultado["info"])
Exemplo de retorno:

Python


{
    "text": "...",

    "info": {
        "characters": 1981,
        "words": 277,
        "estimated_tokens": 495,
        "needs_chunking": False
    },

    "chunks": [
        "..."
    ]
}
## Objetivo

Este projeto foi criado para servir como base para pipelines de processamento de documentos utilizados em automações, sistemas RAG e aplicações com Inteligência Artificial.

A ideia é oferecer uma interface simples que permita preparar documentos antes de enviá-los para modelos de linguagem.

## Roadmap

- [x] Extração de texto
- [x] Limpeza de texto
- [x] Normalização
- [x] Análise do documento
- [x] Chunking
- [ ] OCR para documentos escaneados
- [ ] Extração de metadados
- [ ] API com FastAPI
- [ ] Integração com n8n
- [ ] Testes automatizados
- [ ] Publicação no PyPI

## Tecnologias

- Python
- PyMuPDF
- python-docx

## Licença

MIT License.