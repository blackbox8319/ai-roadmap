# Phase 4: Embedding Generation — Plan

## Goal
Create `app/embeddings.py` that converts text chunks and user questions into 384-dimensional vectors using Sentence Transformers (all-MiniLM-L6-v2).

## Why Embeddings?
1. **Semantic meaning as numbers** — embeddings convert text into dense vectors where similar meanings are geometrically close
2. **Same vector space for chunks and questions** — the SAME model must embed both document chunks and user questions so cosine similarity works
3. **384 dimensions** — all-MiniLM-L6-v2 produces 384-dim vectors, small enough for fast search, large enough for good quality
4. **Reusable** — same function used during ingestion (chunks) and querying (questions)

## Implementation Details

### Functions
- `load_model()` — loads SentenceTransformer model once, returns model object
- `generate_embedding(text) -> list[float]` — embed a single string
- `generate_embeddings(texts) -> list[list[float]]` — embed a list of strings (batch)

### Model
- `sentence-transformers/all-MiniLM-L6-v2`
- 384 output dimensions
- ~80MB, CPU-friendly, good quality for English

### Critical Design Decision
**Same model for chunks AND questions.** If you use different models, vectors live in different spaces and similarity search breaks.

## Input / Output
**Input:** List of chunk strings (from chunking.py)

**Output:** List of 384-dim vectors aligned with chunks

## Files to Create/Modify
| File | Action |
|------|--------|
| `app/embeddings.py` | **Create** — embedding generation module |
| `tests/test_embeddings.py` | **Create** — unit tests for embeddings |
| `docs/08-embedding-generation.md` | **Update** — add implementation details |
| `README.md` | **Update** — mark Phase 4 status |

## Commands to Execute
```powershell
cd D:\Ai-eng\ai-roadmap
# Test embedding generation
.\.venv\Scripts\python.exe app/embeddings.py
# Run end-to-end test (phases 2+3+4)
.\.venv\Scripts\python.exe tests/test_embeddings.py
```

## Validation Checklist
- [ ] Model loads successfully (downloads on first run, caches locally)
- [ ] Single embedding returns 384 floats
- [ ] Batch embeddings return correct count
- [ ] Same text produces same vector (deterministic)
- [ ] Similar texts produce similar vectors (cosine similarity > 0.5)
- [ ] Different texts produce dissimilar vectors (cosine similarity < 0.5)