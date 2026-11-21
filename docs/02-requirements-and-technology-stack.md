# 02 — Requirements and Technology Stack

## Technologies

| Technology | Purpose | Reason for selection |
|---|---|---|
| Python 3.14 | Backend language | Simplicity, ecosystem |
| PyMuPDF (`pymupdf`) | PDF text extraction | Fast, pure Python, page-level access |
| sentence-transformers | Embedding generation | High-quality, easy API |
| ChromaDB | Vector database | Local, persistent, simple API |
| OpenRouter | LLM API access | Single key for many models |
| Streamlit | Frontend | Pure Python, fast prototyping |
| python-dotenv | Env variable management | Standard practice |

## Installed Versions (actual, from venv)

| Package | Version |
|---|---|
| pymupdf | 1.28.2 |
| sentence-transformers | 6.1.0 |
| chromadb | (see `pip show chromadb`) |
| openai | (see `pip show openai`) |
| streamlit | 1.67.0 |
| python-dotenv | 1.2.4 |

## Deliberately Excluded
- **LangChain / LlamaIndex** — would hide the underlying RAG concepts.
- **Flask/FastAPI** — Streamlit covers the UI need without a separate backend.

## Dependency Installation
```powershell
cd D:\Ai-eng\ai-roadmap
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```