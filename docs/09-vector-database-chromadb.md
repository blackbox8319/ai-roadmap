# 09 — Vector Database (ChromaDB)

## Module: `app/vector_store.py`

## What is ChromaDB?

ChromaDB is a **vector database** — a specialized database for storing and searching high-dimensional vector embeddings.

## Why Vector Database?

- **Persists embeddings** to disk (survives restarts).
- **Fast similarity search** over millions of vectors using ANN algorithms (HNSW).
- **Metadata support**: store page numbers, document IDs alongside vectors.

## ChromaDB Concepts

| Concept | Meaning |
|---|---|
| **Collection** | A group of vectors (like a table). One collection for our app. |
| **Embedding** | The vector (e.g., 384 floats). |
| **Metadata** | JSON dict of extra info (e.g., `{"page_number": 2}`). |
| **ID** | Unique identifier (we use chunk UUID or deterministic ID). |

## API Usage (planned)

```python
import chromadb

client = chromadb.PersistentClient(path="./chroma_db")
collection = client.get_or_create_collection(name="rag_documents")

collection.add(
    ids=["chunk_1"],
    embeddings=[embeddings_array],
    documents=["Original chunk text"],
    metadatas=[{"page_number": 1, "source": "policy.pdf"}],
)

results = collection.query(
    query_embeddings=[question_embedding],
    n_results=5,
)
```

## Persistence

```python
client = chromadb.PersistentClient(path="./chroma_db")
# Stores data in ./chroma_db directory (survives restarts)
```

This is critical: without persistence, the vector DB is wiped on every run. With `PersistentClient`, it saves to disk.

## Current Status

**Phase 5 complete ✅** — `app/vector_store.py` creates, resets, and persists a cosine-similarity collection.