# Basic RAG Application — Learning Project

## Project Overview

A Basic Document Question Answering RAG application built from scratch for learning purposes.


## Main Features

- **PDF Upload**: Upload documents through a web interface
- **Text Extraction**: Extract text from PDF pages using PyMuPDF
- **Text Chunking**: Split text into overlapping chunks preserving page metadata
- **Embedding Generation**: Convert chunks to vectors using Sentence Transformers
- **Vector Storage**: Store embeddings in ChromaDB with persistent storage
- **Semantic Search**: Retrieve the most relevant chunks for a question
- **LLM Integration**: Generate answers using OpenRouter LLM
- **Streamlit UI**: Interactive web interface

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend development |
| PyMuPDF | PDF text extraction |
| Sentence Transformers | Embedding generation |
| ChromaDB | Vector database |
| OpenRouter | LLM API access |
| Streamlit | Frontend interface |
| python-dotenv | Environment variable management |

**Installed versions**: pymupdf 1.28.2, sentence-transformers 6.1.0, chromadb, openai, streamlit 1.67.0, python-dotenv 1.2.4

## Security Review Status

A security review identified issues that should be addressed before exposing this learning app to multiple or untrusted users:

- Uploaded filenames are used to construct filesystem paths; uploads need server-generated names and path-containment checks.
- Ingestion resets a shared ChromaDB collection, so users are not currently isolated from one another's documents.
- Retrieved PDF text is untrusted input and may contain prompt-injection instructions.
- The app has no authenticated user identity or per-user usage quota. The approved target is 20 paid LLM questions per authenticated user per UTC day, with a separate ingestion guard.

These are documented findings and planned safeguards, not completed code changes. See [Security Considerations](docs/17-security-considerations.md), [Prompt Engineering](docs/12-prompt-engineering.md), and [Future Improvements](docs/24-future-improvements.md). Do not treat the current app as safe for untrusted multi-user deployment.

## High-Level Architecture

```mermaid
flowchart TD
    A[Streamlit UI] --> B[PDF Upload]
    B --> C[pdf_loader.py]
    C --> D[chunking.py]
    D --> E[embeddings.py]
    E --> F[vector_store.py]
    F --> G[ChromaDB]

    H[User Question] --> I[retriever.py]
    I --> J[llm.py]
    J --> K[Streamlit UI]

    G --> I
```

## Project Folder Structure

```
basic-rag/
├── .venv/                      # Python virtual environment
├── app/
│   ├── __init__.py
│   ├── pdf_loader.py           # Phase 2: PDF text extraction
│   ├── chunking.py             # Phase 3: Text chunking
│   ├── embeddings.py           # Phase 4: Embedding generation
│   ├── vector_store.py         # Phase 5: ChromaDB integration
│   ├── retriever.py            # Phase 6: Semantic search
│   ├── llm.py                  # Phase 7: LLM integration
│   ├── rag_pipeline.py         # Phase 7: End-to-end orchestration
│   └── services/
│       └── __init__.py
├── ui/
│   └── streamlit_app.py        # Phase 8: Streamlit UI
├── data/
│   └── uploads/                # User PDF uploads
├── chroma_db/                  # Persistent ChromaDB storage
├── docs/                       # Documentation index
│   ├── 01-project-overview.md
│   ├── 02-requirements-and-technology-stack.md
│   ├── 03-system-architecture.md
│   ├── 04-rag-workflow.md
│   ├── 05-project-structure.md
│   ├── 06-pdf-text-extraction.md
│   ├── 07-text-chunking.md
│   ├── 08-embedding-generation.md
│   ├── 09-vector-database-chromadb.md
│   ├── 10-semantic-search-and-retrieval.md
│   ├── 11-llm-integration.md
│   ├── 12-prompt-engineering.md
│   ├── 13-streamlit-ui.md
│   ├── 14-data-flow-and-module-interaction.md
│   ├── 15-error-handling.md
│   ├── 16-testing-and-validation.md
│   ├── 17-security-considerations.md
│   ├── 18-configuration-and-environment-variables.md
│   ├── 19-setup-and-installation.md
│   ├── 20-execution-guide.md
│   ├── 21-troubleshooting.md
│   ├── 22-learning-notes.md
│   ├── 23-architecture-decisions.md
│   ├── 24-future-improvements.md
│   └── 25-glossary.md
├── tests/
│   ├── make_sample_pdf.py      # Generates test PDF
│   └── test_pdf_loader.py     # PDF loader unit tests
├── .env                        # Environment variables
├── .gitignore                  # Git ignore rules
├── pyproject.toml              # Python project config
├── requirements.txt            # Dependencies
└── README.md                   # This file
```

## Installation

1. Clone / open the project at `D:\Ai-eng\ai-roadmap`
2. Activate venv:
   ```powershell
   cd D:\Ai-eng\ai-roadmap
   .\.venv\Scripts\Activate.ps1
   ```
3. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```
4. Ensure `.env` file exists with OPENROUTER_API_KEY:
   ```powershell
   type .env
   ```
5. Generate sample PDF for testing:
   ```powershell
   python tests\make_sample_pdf.py
   ```

## Usage Examples

### Generate Sample PDF

```powershell
python tests\make_sample_pdf.py
```

### Test PDF Loader

```powershell
python app\pdf_loader.py data\sample.pdf
```

### Run the Full Application

```powershell
streamlit run ui\streamlit_app.py
```

## Documentation Index

All project documentation is in the `docs/` folder. Files are organized by phase/concern:

- [01. Project Overview](docs/01-project-overview.md)
- [02. Requirements and Technology Stack](docs/02-requirements-and-technology-stack.md)
- [03. System Architecture](docs/03-system-architecture.md)
- [04. RAG Workflow](docs/04-rag-workflow.md)
- [05. Project Structure](docs/05-project-structure.md)
- [06. PDF Text Extraction](docs/06-pdf-text-extraction.md)
- [07. Text Chunking](docs/07-text-chunking.md)
- [08. Embedding Generation](docs/08-embedding-generation.md)
- [09. Vector Database](docs/09-vector-database-chromadb.md)
- [10. Semantic Search](docs/10-semantic-search-and-retrieval.md)
- [11. LLM Integration](docs/11-llm-integration.md)
- [12. Prompt Engineering](docs/12-prompt-engineering.md)
- [13. Streamlit UI](docs/13-streamlit-ui.md)
- [14. Data Flow](docs/14-data-flow-and-module-interaction.md)
- [15. Error Handling](docs/15-error-handling.md)
- [16. Testing and Validation](docs/16-testing-and-validation.md)
- [17. Security Considerations](docs/17-security-considerations.md)
- [18. Configuration](docs/18-configuration-and-environment-variables.md)
- [19. Setup and Installation](docs/19-setup-and-installation.md)
- [20. Execution Guide](docs/20-execution-guide.md)
- [21. Troubleshooting](docs/21-troubleshooting.md)
- [22. Learning Notes](docs/22-learning-notes.md)
- [23. Architecture Decisions](docs/23-architecture-decisions.md)
- [24. Future Improvements](docs/24-future-improvements.md)
- [25. Glossary](docs/25-glossary.md)

## Current Project Status

**Phase 1 (Project Setup)** — Complete ✅
- Project environment verified
- Dependencies installed
- `.env` configured with OpenRouter key
- Directory skeleton created
- 25 documentation files created

**Phase 2 (PDF Text Extraction)** — Complete ✅
- `app/pdf_loader.py` created and tested
- Extracts text page-by-page
- Preserves page numbers
- Handles blank pages
- Proper error handling

**Phase 3 (Text Chunking)** — Complete ✅
- `app/chunking.py` created and tested
- Character-based sliding window with overlap
- Preserves page numbers and sequential chunk indices
- Blank pages correctly skipped

**Phase 4 (Embedding Generation)** — Complete ✅
- `app/embeddings.py` generates single and batch vectors
- Uses `all-MiniLM-L6-v2` in the same vector space for chunks and questions

**Phase 5 (Vector Storage)** — Complete ✅
- `app/vector_store.py` persists ChromaDB collections
- Stores text, source names, page numbers, and chunk indices

**Phase 6 (Semantic Retrieval)** — Complete ✅
- `app/retriever.py` embeds questions and retrieves top-k chunks

**Phase 7 (LLM Integration)** — Complete ✅
- `app/llm.py` builds grounded prompts and calls OpenRouter
- `app/rag_pipeline.py` orchestrates ingestion and answering

**Phase 8 (Streamlit UI)** — Complete ✅
- `ui/streamlit_app.py` supports PDF upload, indexing, questions, answers, and sources

## Future Improvements

- Address the security review findings before untrusted multi-user deployment; see [24 — Future Improvements](docs/24-future-improvements.md).
- Hybrid search (BM25 + vector)
- Reranking
- Metadata filtering
- Conversation memory
- RAGAS evaluation
- FastAPI backend
- Docker deployment

---

*This project was built as a learning exercise in Basic RAG application development.*
