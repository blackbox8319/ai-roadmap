# 07 — Text Chunking

## Module: `app/chunking.py` (IMPLEMENTED)

## What is chunking?

Chunking is the process of splitting long documents into smaller, manageable pieces. This is necessary because:

1. **Embedding models have token limits** — typically 512 tokens for `all-MiniLM-L6-v2`.
2. **Small chunks improve retrieval quality** — easier to find relevant context.
3. **Small chunks reduce LLM context bloat** — only send what's needed.
4. **Page metadata must survive chunking** — without page numbers on chunks, we can't cite sources later.

## Chunking Strategy

**Current approach:** Character-based sliding window with overlap.

| Parameter | Value | Reason |
|---|---|---|
| `chunk_size` | 300 characters | Safe for 512-token limit (~700 chars) |
| `overlap` | 50 characters | Prevents context loss at chunk boundaries |

**Character-based** is simpler and works well for educational purposes. For production, semantic chunking (by sentences/paragraphs) is better but requires more complexity.

## Implementation Details

### `chunk_text(text, chunk_size=300, overlap=50) -> list[str]`
Splits a single text string into overlapping chunks using a sliding window.

### `chunk_pages(pages, chunk_size=300, overlap=50) -> list[dict]`
Splits all pages into chunks, preserving `page_number` from the PDF loader and assigning sequential `chunk_index`.

## Example Output

Input pages:
```python
[
    {"page_number": 1, "text": "..."},
    {"page_number": 2, "text": ""},  # blank page
    {"page_number": 3, "text": "..."},
]
```

Output chunks (with `chunk_size=200`, `overlap=50`):
```python
[
    {"text": "...", "page_number": 1, "chunk_index": 0},
    {"text": "...", "page_number": 1, "chunk_index": 1},
    {"text": "...", "page_number": 3, "chunk_index": 2},
]
```

**Note:** Blank page 2 produces no chunks. Chunk indices are sequential across all pages.

## Test Results

End-to-end test with `data/sample.pdf` (3 pages, 1 blank):
- **3 PDF pages** extracted (page 2 blank)
- **2 chunks** generated (blank page correctly skipped)
- **Page numbers preserved** on every chunk
- **Sequential chunk indices** (0, 1)

## Why This Matters for RAG

When the LLM returns an answer, we show the source: "Found on page 3." This traceability is impossible if we lose metadata during chunking.

## Current Status

**Phase 3 complete ✅** — `app/chunking.py` implemented and tested end-to-end with Phase 2.