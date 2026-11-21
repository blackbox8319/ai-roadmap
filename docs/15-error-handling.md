# 15 — Error Handling

## Current Error Handling

| Module | Error Type | Handling |
|---|---|---|
| `pdf_loader` | `FileNotFoundError` | Raise with clear message |
| `pdf_loader` | `ValueError` | Raise for non-PDF |
| `pdf_loader` | `RuntimeError` | Wrap extraction errors |
| `llm` | API errors | try/except + user-friendly message |
| `rag_pipeline` | Missing context | Return "not found" |

## Error Response Shape

```json
{
  "error": "message",
  "type": "file_not_found"
}
```

## Planned Errors

- **Chunking**: Oversized chunk -> split further / use larger size.
- **Embedding**: Model load failure -> retry once.
- **Vector store**: Connection issue -> fallback.
- **LLM**: Timeout, rate limit, invalid key.

## UI Error Display

Streamlit should catch and display friendly error messages to user.

## Current Status

Implemented in `pdf_loader`. LLM error handling to be added in Phase 7.