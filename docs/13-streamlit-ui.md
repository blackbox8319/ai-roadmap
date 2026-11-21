# 13 — Streamlit UI

## Module: `ui/streamlit_app.py`

## Planned Components

- PDF file uploader (accept multiple).
- Processing status indicator.
- Question input.
- Answer display.
- Source references (page numbers).

## Planned Workflow

```mermaid
flowchart LR
    A[Upload PDF] --> B[Process] --> C[Store in DB]
    D[Ask Question] --> E[Retrieve] --> F[Generate] --> G[Display]
```

## Streamlit Basics

```python
import streamlit as st
st.title("Basic RAG")
uploaded_file = st.file_uploader("Upload PDF", type=["pdf"])
question = st.text_input("Ask a question")
result = st.empty()
st.write(result)
```

## Design Decisions

- Keep state in session.
- Disable buttons while processing.
- Show sources per answer.

## Current Status

**Phase 8 complete ✅** — `ui/streamlit_app.py` provides PDF upload, indexing status, question input, answers, and page sources.

---

# 14 — Data Flow and Module Interaction

## End-to-End Flow

```mermaid
flowchart TD
    A[Streamlit UI] --> B[PDF Upload]
    B --> C[pdf_loader]
    C --> D[chunking]
    D --> E[embeddings]
    E --> F[vector_store]
    F --> G[ChromaDB]

    H[User Question] --> I[retriever]
    I --> J[llm]
    J --> K[Streamlit UI]

    G --> I
```

## Module Communication

| Module | Calls | Called By |
|---|---|---|
| `pdf_loader` | - | user action |
| `chunking` | - | `pdf_loader` output |
| `embeddings` | - | `chunking`, `retriever` |
| `vector_store` | `embeddings` | `rag_pipeline` |
| `retriever` | `embeddings`, `vector_store` | `rag_pipeline` |
| `llm` | `retriever` output | `rag_pipeline` |
| `rag_pipeline` | all | `streamlit_app` |

## Key Interfaces

- `pdf_loader.extract_text_from_pdf(path) -> list[dict]`
- `chunking.chunk(text, page_number, ...) -> list[dict]`
- `embeddings.generate_embedding(text) -> list[float]`
- `vector_store.add(collection, texts, embeddings, metadatas) -> None`
- `retriever.retrieve(question_embedding, top_k) -> list[dict]`
- `llm.generate_answer(context, question) -> str`

## Current Status

Modules under construction. Document updated as phases complete.