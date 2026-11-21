# 03 — System Architecture

## High-Level Architecture

```mermaid
flowchart TD
    A[PDF Upload] --> B[pdf_loader.py<br/>Extract text]
    B --> C[chunking.py<br/>Split into chunks]
    C --> D[embeddings.py<br/>Generate vectors]
    D --> E[vector_store.py<br/>Store in ChromaDB]

    F[User Question] --> G[embeddings.py<br/>Embed question]
    G --> H[retriever.py<br/>Semantic search]
    H --> I[llm.py<br/>Prompt + context]
    I --> J[LLM via OpenRouter]
    J --> K[streamlit_app.py<br/>Display answer + source]

    E --> H
```

## Components

| Component | Module | Responsibility |
|---|---|---|
| PDF Ingestion | `app/pdf_loader.py` | Extract text per page |
| Chunking | `app/chunking.py` | Split text into overlapping chunks |
| Embedding | `app/embeddings.py` | Convert text to vectors |
| Vector Store | `app/vector_store.py` | Persist/search embeddings in ChromaDB |
| Retrieval | `app/retriever.py` | Semantic search, top-k chunks |
| LLM | `app/llm.py` | Build prompt, call OpenRouter, get answer |
| Pipeline | `app/rag_pipeline.py` | Orchestrate end-to-end RAG flow |
| UI | `ui/streamlit_app.py` | User interface |

## Key Architecture Decision
**Why not LangChain?** Each component is plain Python. This makes the data flow explicit and educational. When moving to production, replacing any component with a framework is straightforward.