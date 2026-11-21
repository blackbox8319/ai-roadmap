# Phase 3: Text Chunking — Plan

## Goal
Create `app/chunking.py` that splits PDF-extracted text into smaller overlapping chunks while preserving page metadata.

## Why Chunking?
1. **Embedding models have token limits** (typically 512 tokens for all-MiniLM-L6-v2). Large documents must be split.
2. **Small chunks improve retrieval quality** — semantic search works better with focused context.
3. **Small chunks reduce LLM context bloat** — only relevant chunks are sent to the model.
4. **Page metadata must survive chunking** — without page numbers on chunks, we can't cite sources later.

## Chunking Strategy
- **Character-based** (simplest, educational): split by character count, not sentences
- **Chunk size**: 300 characters
- **Overlap**: 50 characters (prevents context loss at chunk boundaries)
- **Preserve page number**: each chunk carries its source page number

## Input / Output
**Input:** List of pages from `pdf_loader.py`:
```python
[{"page_number": 1, "text": "..."}, {"page_number": 2, "text": "..."}, ...]
```

**Output:** List of chunks with metadata:
```python
[
    {"text": "...", "page_number": 1, "chunk_index": 0},
    {"text": "...", "page_number": 1, "chunk_index": 1},
    {"text": "...", "page_number": 2, "chunk_index": 2},
]
```

## Files to Create/Modify
| File | Action |
|------|--------|
| `app/chunking.py` | **Create** — main chunking module |
| `docs/07-text-chunking.md` | **Update** — add implementation details (already has outline) |
| `README.md` | **Update** — mention chunking phase status |

## Commands to Execute
```powershell
# Create chunking module
cd D:\Ai-eng\ai-roadmap
# (write app/chunking.py)

# Test chunking
.\.venv\Scripts\python.exe app/chunking.py
```

## Validation Checklist
- [ ] Chunks respect chunk_size limit
- [ ] Overlap prevents context loss
- [ ] Page numbers preserved on every chunk
- [ ] Empty pages produce no chunks (or empty chunks handled)
- [ ] Chunk indices are sequential per document