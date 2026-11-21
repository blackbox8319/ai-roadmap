# 18 — Configuration and Environment Variables

## Current Variables

```env
APP_NAME=AI Roadmap
ENVIRONMENT=development
OPENROUTER_API_KEY=<secret>
OPENROUTER_BASE_URL=https://openrouter.ai/api/v1
OPENROUTER_MODEL=google/gemini-2.5-flash
```

Keep the API key in an environment-specific secret store or an untracked local `.env` file. Never commit a real key or display it in diagnostics.

## Usage

```python
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv("OPENROUTER_API_KEY")
base_url = os.getenv("OPENROUTER_BASE_URL", "https://openrouter.ai/api/v1")
model = os.getenv("OPENROUTER_MODEL", "google/gemini-2.5-flash")
```

## Future Variables

- CHROMA_DB_PATH
- COLLECTION_NAME
- TOP_K
- CHUNK_SIZE
- CHUNK_OVERLAP

## Security Configuration Planned

The following settings describe the approved target behavior; they are **not implemented configuration options yet**:

- A daily limit of 20 paid LLM questions per authenticated user, resetting at 00:00 UTC.
- A separate configurable ingestion guard and upload-size limit.
- Trusted identity from deployment authentication, with Streamlit OIDC as the planned fallback.
- Durable quota storage: SQLite for a single-host learning deployment; a shared store is required for multiple instances.
- A verified immutable embedding-model revision and reproducibly constrained dependencies.

Exact setting names and deployment-specific authentication configuration should be chosen when implementing these controls. Do not assume that setting a quota value alone provides protection: the identity and quota store must both be trusted and available.
