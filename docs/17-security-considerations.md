# 17 — Security Considerations

## Review Summary

A code review identified the following issues. The application is a learning project and should not be exposed to untrusted multi-user traffic until the high-priority items are addressed.

| Severity | Finding | Affected code | Confidence |
|---|---|---|---|
| High | An uploaded filename is used to construct a filesystem path, creating a path-traversal/overwrite risk. | `ui/streamlit_app.py` | 8/10 |
| High | Ingestion resets a shared ChromaDB collection; users can overwrite one another's documents and retrieve content across user boundaries. | `app/rag_pipeline.py`, `app/vector_store.py`, `app/retriever.py` | 9/10 |
| Medium | Retrieved PDF text and the question are passed into the LLM as untrusted text without a dependable prompt-injection boundary. | `app/llm.py` | 9/10 |
| Medium | There is no authenticated user identity or per-user quota on upload, ingestion, and paid LLM calls. | `ui/streamlit_app.py`, `app/llm.py` | 9/10 |

These are review findings, not fixes already applied.

## API Key Management

- Stored in `.env` (gitignored).
- Loaded via `python-dotenv`.
- Never committed to source control.
- Never expose credentials or raw exception details to users. Log only sanitized diagnostic details server-side, and do not log document contents.

## Upload Safety

- A `.pdf` filename or MIME type alone does not prove that the file is a valid PDF.
- Generate server-side upload names; never use a client filename as a path.
- Resolve and verify the destination remains under the upload directory.
- Enforce a configured size limit (the existing documentation suggests 10 MB) and validate PDF content before parsing.
- Handle malformed, encrypted, and unusually large documents safely; do not execute uploaded content.

## Identity, Isolation, and Rate Limits

- Use a trusted identity supplied by the deployment when available; otherwise, the planned fallback is Streamlit OIDC. Do not treat an IP address or transient browser session as a durable user identity.
- Verify that the deployed Streamlit version supports the selected OIDC flow before implementation; the currently documented minimum dependency may need to be raised.
- Scope ingestion and retrieval to the authenticated user. Use a user-specific collection or enforce tenant metadata filters on every operation; do not reset a global collection.
- The approved learning-project target is **20 paid LLM questions per authenticated user per UTC calendar day**. Guard ingestion separately because it consumes local CPU and storage.
- SQLite is the proposed quota store for a single-host learning deployment. It must use atomic updates and durable storage. Multiple app instances require a shared quota store (for example, Redis) and shared tenant-safe vector storage.
- Return an explicit limit-reached response. If identity or quota state cannot be verified, do not allow a paid LLM request to proceed.

## Prompt Injection and Data Handling

- Treat uploaded documents, extracted text, retrieved chunks, and user questions as untrusted input.
- Separate system instructions from document evidence and the question, and preserve source/page metadata.
- Prompt delimiters and instructions are defense in depth only; they cannot guarantee that the model will ignore malicious document instructions.
- Avoid logging document contents. Define data retention and deletion behavior for uploaded files, vectors, and quota records.

## Dependencies and Model Artifacts

- Pin or reproducibly constrain dependencies and use a verified immutable embedding-model revision/hash where supported.
- Review dependency and model updates before deploying them.

## Sensitive Data

- Avoid logging document contents.
- Consider data retention policies.

## Current Status

The above controls are findings and recommendations from the review. Apart from existing API-key handling and basic file-extension checks, the planned upload, identity, isolation, prompt-injection, and quota controls are **not yet implemented**. Reassess this status after the code changes and tests land.
