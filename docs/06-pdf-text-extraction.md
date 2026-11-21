# 06 — PDF Text Extraction

## Module: `app/pdf_loader.py`

## Process Flow

```mermaid
flowchart LR
    A[PDF File] --> B{Valid file?}
    B -- No --> C[Raise Error]
    B -- Yes --> D[Open with PyMuPDF]
    D --> E[Loop through pages]
    E --> F[Extract text per page]
    F --> G[Normalize whitespace]
    G --> H[Return pages with page_number]
```

## Key Functions

### `extract_text_from_pdf(pdf_path: str) -> list[dict]`

**Input:** Path to a PDF file.

**Output:**
```python
[
    {"page_number": 1, "text": "..."},
    {"page_number": 2, "text": "..."},
    {"page_number": 3, "text": "..."},  # empty pages included
]
```

**Implementation details:**
- Uses `pymupdf` (not `fitz` — deprecated alias).
- Validates file exists and is `.pdf` before opening.
- Normalizes whitespace: strips blank lines, trims whitespace.
- Preserves page numbers (1-based, as humans count).
- Keeps empty pages in the output for accurate page numbering.

### `load_pdf(pdf_path: str) -> str`

Convenience helper: returns all text as one string (pages joined, blanks skipped).

## Page Number Preservation

```mermaid
flowchart TD
    A[Raw PDF] --> B[Page 1]
    A --> C[Page 2<br/>EMPTY]
    A --> D[Page 3]
    B --> E[Extract text]
    C --> F[Empty string]
    D --> G[Extract text]
    E --> H[chunk.py gets<br/>page 1 metadata]
    F --> I[chunk.py gets<br/>page 2 metadata]
    G --> J[chunk.py gets<br/>page 3 metadata]
```

**Why it matters:** Phase 3 (chunking) needs page numbers to tag each chunk. Phase 7 (LLM) uses them to show source references.

## Limitations

1. **Scanned PDFs**: Image-only PDFs return empty text. PyMuPDF reads the text layer only.
2. **Complex layouts**: Multi-column PDFs may interleave text from different columns.
3. **Tables**: Table data becomes linear text without structure.

**Future improvement:** Add OCR (Tesseract) for scanned PDFs.

## Test Results

Sample PDF (`data/sample.pdf`):
- **3 pages extracted**
- Page 1: Text about RAG
- Page 2: Empty (intentionally blank)
- Page 3: Text about ChromaDB

See `tests/test_pdf_loader.py` for unit tests.