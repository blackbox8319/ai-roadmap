# 11 — LLM Integration

## Module: `app/llm.py`

## Current Setup

```python
from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(
    base_url=os.getenv("OPENROUTER_BASE_URL", "https://openrouter.ai/api/v1"),
    api_key=os.getenv("OPENROUTER_API_KEY"),
)

response = client.chat.completions.create(
    model=os.getenv("OPENROUTER_MODEL", "google/gemini-2.5-flash"),
    messages=messages,
    max_tokens=150,
)
```

## Why OpenRouter?

- Single API key for multiple models (Google, Meta, Anthropic, etc.).
- OpenAI-compatible interface, easy switch to official OpenAI if needed.
- Pay-as-you-go, simple for learning.

## API Call Flow

```mermaid
flowchart LR
    A[Build messages list] --> B[client.chat.completions.create]
    B --> C[OpenRouter API]
    C --> D[Model - Gemini]
    D --> E[Response]
    E --> F[Extract content]
```

## Response Handling

```python
answer = response.choices[0].message.content
```

## Security

- API key in `.env` (gitignored).
- Never hardcode in source.

## Error Handling

Wrap call in try/except:
- Network errors -> retry later.
- Rate limits -> wait / backoff.
- Invalid key -> fix `.env`.

## Current Status

Implemented in `app/llm.py` and wired into `app/rag_pipeline.py`.

---

# 12 — Prompt Engineering

## Module: `app/llm.py` (prompt template lives here)

## Purpose

Construct the prompt sent to the LLM with retrieved context.

## Recommended Prompt Template

```
You are a helpful assistant. Answer the question using ONLY the provided context.

Context:
{context}

Question: {question}

Answer:
```

## Hallucination Prevention

- **Grounding**: Force LLM to use only retrieved context.
- **Instructions**: Explicitly say "do not use outside knowledge".
- **Format**: Ask for a clear, concise answer.

## Future Improvements

- Conversation history (multi-turn).
- Citation generation (which chunk used).
- Answer validation (if no context, say "not found").

## Current Status

Design phase - implement in Phase 7.