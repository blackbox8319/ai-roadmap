# 16 — Testing and Validation

## Test Strategy

| Phase | Test Type |
|---|---|
| 2 | Manual PDF extraction test |
| 3+ | Unit tests per module |
| 9 | End-to-end with real PDFs |

## Current Tests

| File | Status |
|---|---|
| `tests/make_sample_pdf.py` | Created |
| `tests/test_pdf_loader.py` | Created |
| `tests/test_chunking_e2e.py` | Created |
| `tests/test_embeddings_e2e.py` | Created |
| `tests/test_remaining_components.py` | Created |

## Validation Criteria

- PDF text extraction correct for 10-50 page docs.
- Chunking preserves page numbers.
- Embedding similarity works.
- RAG answer grounded in source.

## Current Status

Manual testing via sample PDFs. Unit tests will be added as each module completes.