Document Tools

Document Tools é uma biblioteca em Python para extração, preparação e análise de documentos, desenvolvida como parte da infraestrutura do Document Assistant, um projeto de assistente inteligente para processamento, armazenamento e consulta de documentos utilizando modelos de linguagem (LLMs).

A biblioteca é responsável pela etapa inicial do processamento documental: receber arquivos, extrair seu conteúdo textual, realizar limpeza e normalização, analisar suas características e dividir o conteúdo em chunks quando necessário.

O conteúdo preparado é então encaminhado ao DPE (Document Processing Engine), componente responsável pelo processamento e análise dos documentos utilizando modelos de linguagem.

Funcionalidades

- Detecção automática do tipo de arquivo.
- Extração de texto de documentos PDF, DOCX e TXT.
- Limpeza de ruídos provenientes da extração.
- Normalização de quebras de linha e estrutura textual.
- Análise do documento:
  - Número de caracteres.
  - Número de palavras.
  - Estimativa de tokens.
  - Identificação da necessidade de chunking.
  - Definição da estratégia de processamento.
- Chunking automático para documentos maiores.
- Pipeline unificada para processamento documental.
- API REST com FastAPI para integração com aplicações externas.

Pipeline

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
Analyze Document
    │
    ▼
Chunk (se necessário)
    │
    ▼
Resultado estruturado

Exemplo de uso

from processor import process_document

resultado = process_document("arquivo.pdf")

print(resultado["info"])

Exemplo de retorno

{
    "text": "...",

    "info": {
        "characters": 1981,
        "words": 277,
        "estimated_tokens": 495,
        "needs_chunking": False,
        "strategy": "direct"
    },

    "chunks": [
        "..."
    ]
}

API

O Document Tools disponibiliza uma interface HTTP utilizando FastAPI, permitindo que outras aplicações utilizem suas funcionalidades sem precisar executar diretamente a biblioteca.

Endpoint principal:

POST /process-document

Essa interface possibilita a integração com ferramentas de automação, como n8n, e com outros componentes do Document Assistant.

Integração com o DPE

O DPE (Document Processing Engine) é o componente responsável pela etapa seguinte do processamento documental.

Enquanto o Document Tools prepara o conteúdo, o DPE utiliza modelos de linguagem para processar, analisar e interpretar os documentos, trabalhando com os chunks produzidos pela biblioteca.

A divisão de responsabilidades é:

- Document Tools: extração, limpeza, normalização, análise e chunking.
- DPE: processamento dos conteúdos utilizando LLMs e consolidação dos resultados.
- Document Assistant: coordenação da interação com o usuário, gerenciamento de conversas, memória e acesso aos documentos processados.

Essa arquitetura modular permite que cada componente seja desenvolvido e aprimorado independentemente, mantendo responsabilidades bem definidas.

Objetivo

O objetivo do Document Tools é oferecer uma infraestrutura reutilizável para preparação de documentos em aplicações que utilizam Inteligência Artificial.

Sua separação em relação ao DPE permite que a extração e preparação documental sejam independentes do modelo de linguagem utilizado e da lógica de processamento posterior.

Embora tenha sido desenvolvido inicialmente para atender ao Document Assistant, o projeto pode ser utilizado em diferentes pipelines de processamento documental, sistemas RAG e aplicações baseadas em LLMs.

Roadmap

- [x] Detecção de tipo de arquivo
- [x] Extração de texto
- [x] Limpeza de texto
- [x] Normalização
- [x] Análise do documento
- [x] Estimativa de tokens
- [x] Chunking
- [x] API com FastAPI
- [ ] Aprimoramento da limpeza e preservação da estrutura textual
- [ ] OCR para documentos escaneados
- [ ] Extração de metadados
- [ ] Testes automatizados
- [ ] Documentação técnica
- [ ] Publicação no PyPI

Tecnologias

- Python 3.12
- FastAPI
- Uvicorn
- PyMuPDF
- python-docx
