# 18 — Configuration and Environment Variables

## Current Variables

```env
APP_NAME=AI Roadmap
ENVIRONMENT=development
OPENROUTER_API_KEY=sk-or-v1-...
OPENROUTER_BASE_URL=https://openrouter.ai/api/v1
OPENROUTER_MODEL=google/gemini-2.5-flash
```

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