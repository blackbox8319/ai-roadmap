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

## Security Boundaries and Review Findings

The current flow does not yet enforce a trusted user identity or per-user data boundary. In particular, ingestion resets a shared ChromaDB collection, and retrieval queries that shared collection. This means the current design must not be considered tenant-isolated.

The security review also found that upload filenames reach filesystem path construction and that retrieved document text is placed into the LLM prompt as untrusted text. The application currently has no per-user quota on paid LLM requests.

### Planned Target Flow

Before supporting untrusted multi-user access, the architecture should add:

1. A trusted authenticated principal from the deployment, with Streamlit OIDC as the planned fallback when no deployment identity is available.
2. A 20-question-per-user-per-UTC-day LLM quota, plus a separate ingestion guard. SQLite is the proposed durable store for a single-host learning deployment; multi-instance deployments need shared quota storage.
3. User-scoped vector collections or mandatory tenant metadata filters. Ingestion must not clear other users' data.
4. Server-generated upload names, path-containment checks, size limits, and PDF content validation.
5. Clear separation between system instructions and untrusted retrieved content, with the understanding that prompt wording alone cannot prevent prompt injection.

These are planned controls, not implemented architecture. See [17 — Security Considerations](17-security-considerations.md) for findings and [24 — Future Improvements](24-future-improvements.md) for priorities.

## Key Architecture Decision
**Why not LangChain?** Each component is plain Python. This makes the data flow explicit and educational. When moving to production, replacing any component with a framework is straightforward.