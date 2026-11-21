# 04 — RAG Workflow

## Ingestion Workflow (PDF → Vector Store)

```mermaid
flowchart LR
    A[PDF File] --> B[Extract text page by page]
    B --> C[Chunk text with overlap]
    C --> D[Generate embeddings]
    D --> E[Store in ChromaDB]
```

1. User uploads PDF
2. `pdf_loader.py` extracts text + page numbers
3. `chunking.py` splits text into 300–500 char chunks with overlap
4. `embeddings.py` converts each chunk to a 384-dim vector
5. `vector_store.py` saves vector + original text + metadata (page number)

## Question-Answering Workflow

```mermaid
flowchart LR
    A[User Question] --> B[Embed question]
    B --> C[Search ChromaDB]
    C --> D[Retrieve top-k chunks]
    D --> E[Build prompt with context]
    E --> F[Call LLM]
    F --> G[Return answer + source page]
```

1. User types a question
2. `embeddings.py` embeds the question into the same vector space
3. `retriever.py` searches ChromaDB for most similar chunks
4. `llm.py` builds a prompt with retrieved context
5. OpenRouter LLM generates a grounded answer
6. UI displays answer + page reference

## Why This Order?
Embedding the question **before** retrieval ensures semantic similarity works. Retrieval must happen **before** the LLM call because the LLM needs context to answer from the document.