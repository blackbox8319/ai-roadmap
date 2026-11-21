# 10 — Semantic Search and Retrieval

## Module: `app/retriever.py`

## How Semantic Search Works

```mermaid
flowchart TD
    A[Question Embedding] --> B[Vector DB Collection]
    B --> C[Compute Similarity]
    C --> D[Rank by Similarity]
    D --> E[Return Top-K Chunks]
```

## Process

1. Embed the user question to a 384-dim vector.
2. Query ChromaDB's collection for similar vectors.
3. ChromaDB returns results ranked by **cosine similarity**.
4. Take top-K (e.g., K=3) chunks.

## Similarity Score

```python
# Higher = more relevant
score = cosine_similarity(question_vector, chunk_vector)
```

Typical score range: [0, 1]. Values > 0.5 usually indicate relevant context.

## Retrieved Chunks

Each result includes:
- Chunk text
- Page number (metadata)
- Similarity score

## Top-K Selection

| K Value | Behavior |
|---|---|
| K=1 | Best match only (too strict) |
| K=3 | Typical for RAG (balance) |
| K=5 | More context, higher cost |

## Current Status

**Phase 6 complete ✅** — `app/retriever.py` embeds questions, searches ChromaDB, and returns top-k chunks with source metadata.