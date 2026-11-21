# 12 — Prompt Engineering

## Module: `app/prompt.py` (prompt template lives in `llm.py`)

## Purpose

Construct the prompt sent to the LLM with retrieved context. This is one of the most important parts of RAG — the quality of the answer depends heavily on how well we frame the context and question for the model.

## Prompt Components

A well-designed RAG prompt has three parts:

1. **System instruction** — defines the assistant's role and behavior
2. **Context section** — the retrieved document chunks
3. **Question section** — the user's question

## Recommended Prompt Template

```
You are a helpful assistant. Answer the question using ONLY the provided context.

If the answer cannot be found in the context, say "I don't have enough information to answer that question based on the document."

Context:
{context}

Question: {question}

Answer:
```

## Hallucination Prevention

| Technique | How it works |
|---|---|
| Grounding | Force LLM to use only retrieved context |
| Negative instruction | Explicitly say "do not use outside knowledge" |
| Unknown fallback | Tell model to admit when answer isn't available |
| Short answers | Request concise answers to reduce fabrication risk |

## Context Formatting

Each retrieved chunk should be labeled with its source:

```
Context:
[Chunk 1 from Page 12]: Employees receive 20 paid leave days per year.
[Chunk 2 from Page 3]: Managers approve or reject leave requests.

Question: How many paid leave days do employees get?
Answer:
```

## Why This Matters

- **Grounding** prevents the model from hallucinating facts not in the document.
- **Explicit instructions** reduce the chance the model makes up citations.
- **Clear structure** makes it easier to extract and verify sources.

## Current Status

Implemented in `app/llm.py`; the prompt grounds answers in retrieved chunks and includes an explicit unknown-answer fallback.