# 24 — Future Improvements

## Security Hardening Priorities

These items come from the security review and should be addressed before exposing the app to untrusted multi-user traffic:

1. **Secure uploads** — generate server-side filenames, enforce upload-directory containment, validate PDF content, and enforce a size limit.
2. **Add trusted identity and isolate data** — use deployment authentication or Streamlit OIDC; scope vector-store writes and reads per authenticated user and remove global collection resets.
3. **Limit paid usage** — enforce 20 LLM questions per user per UTC calendar day, with a separate ingestion guard. Use durable atomic quota storage; a multi-instance deployment needs shared storage.
4. **Reduce prompt-injection risk** — separate system instructions, retrieved document evidence, and the user question; retain grounding and source checks while documenting that prompt wording cannot eliminate injection.
5. **Harden errors and supply chain** — show generic client errors, keep diagnostics and secrets out of user-visible output, and pin dependencies/model artifacts to verified immutable versions where supported.
6. **Test and document the controls** — add focused upload, tenant-isolation, prompt-injection, and quota tests, and update the security/configuration docs.

The items above are planned, not implemented. See [17 — Security Considerations](17-security-considerations.md) for the findings and [03 — System Architecture](03-system-architecture.md) for the proposed target boundaries.

## Other Planned Enhancements

1. Hybrid search (BM25 + vector).
2. Reranking.
3. Metadata filtering.
4. Conversation memory.
5. RAGAS evaluation.
6. FastAPI backend.
7. Docker deployment.

## Current Status

Security review completed and the hardening work documented; no security fixes have been implemented yet. Other enhancements remain an outline for future phases.
