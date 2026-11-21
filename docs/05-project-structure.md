# 05 — Project Structure

## Current Folder Structure (as of Phase 2)

```
D:\Ai-eng\ai-roadmap\
│
├── .venv/                      # Python virtual environment
├── app/
│   ├── __init__.py
│   ├── main.py                 # OpenRouter demo (pre-RAG)
│   ├── rag.py                  # Text chunking demo (pre-RAG)
│   ├── embedding_demo.py       # SentenceTransformer demo (pre-RAG)
│   ├── pdf_loader.py           # Phase 2: PDF text extraction
│   └── services/
│       └── __init__.py
│
├── data/
│   ├── company_policy.txt      # Sample text doc (pre-RAG)
│   └── sample.pdf              # Sample PDF for testing (Phase 2)
│
├── docs/                       # Documentation folder (Section 14)
│   ├── 01-project-overview.md
│   ├── 02-requirements-and-technology-stack.md
│   ├── 03-system-architecture.md
│   ├── 04-rag-workflow.md
│   └── ... (continues as phases progress)
│
├── tests/
│   ├── make_sample_pdf.py      # Generates sample.pdf for testing
│   └── test_pdf_loader.py      # Unit tests for pdf_loader (Phase 2)
│
├── chroma_db/                  # Persistent ChromaDB storage (Phase 5+)
├── .env                        # Environment variables (OPENROUTER_API_KEY)
├── .gitignore                  # Git ignore rules
├── pyproject.toml              # Python project config
├── requirements.txt            # Dependencies
│   └── README.md
```

## File Responsibilities

| File/Folder | Responsibility |
|---|---|
| `app/pdf_loader.py` | Extract text page-by-page from PDF |
| `data/` | Stores PDFs and text samples |
| `docs/` | Complete project documentation |
| `tests/` | Unit tests and validation |
| `chroma_db/` | Persistent vector database storage |
| `.env` | API keys and environment variables |
| `requirements.txt` | Reproducible dependency list |
| `README.md` | Project overview + how to run |