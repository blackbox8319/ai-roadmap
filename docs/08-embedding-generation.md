# 08 — Embedding Generation

## Module: `app/embeddings.py`

## What are embeddings?

Embeddings are **dense vector representations** of text. They capture semantic meaning, not just keywords.

**Example:**
```
Text: "I love machine learning"
Embedding: [0.23, -0.45, 0.78, ..., 0.12]  # 384 dimensions
```

## Why embeddings?

- **Semantic search**: "machine learning" and "AI" are semantically similar even if they don't share keywords.
- **Vector comparison**: Embeddings allow similarity calculations (cosine similarity, Euclidean distance).
- **Cross-lingual**: Same model maps different languages to similar spaces.

## Model: sentence-transformers/all-MiniLM-L6-v2

| Property | Value |
|---|---|
| Parameters | 22M |
| Vector dimensions | 384 |
| Model size | ~80MB |
| Speed | Fast (CPU-friendly) |
| Quality | Good for English text |

## Embedding Generation Process

```mermaid
flowchart LR
    A[Input Text] --> B[Tokenize]
    B --> C[Model forward pass]
    C --> D[Pool embeddings]
    D --> E[Normalize]
    E --> F[Output Vector]
```

1. Tokenize text (split into words/subwords)
2. Run through transformer model (6 layers)
3. Average/pooled layer embeddings
4. L2 normalize
5. Return 384-dimensional vector

## Chunks vs. Questions

**Critical:** The SAME embedding model must be used for:
- Embedding document chunks during ingestion
- Embedding user questions during query

This ensures both live in the same vector space and semantic similarity works.

## Vector Similarity

To compare two vectors:
```python
similarity = cosine_similarity(chunk_vector, question_vector)
# Returns value between -1 and 1 (higher = more similar)
```

## Current Status

**Phase 4 complete ✅** — `app/embeddings.py` generates single and batch vectors.

Existing demo: `app/embedding_demo.py` shows basic usage.