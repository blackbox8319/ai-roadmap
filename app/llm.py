"""OpenRouter LLM integration and grounded prompt construction."""

import os

from dotenv import load_dotenv
from openai import OpenAI


UNKNOWN_ANSWER = "I don't have enough information to answer that question based on the document."


def build_prompt(question: str, retrieved_chunks: list[dict]) -> list[dict]:
    """Build a grounded chat prompt with numbered source chunks."""
    context_lines = []
    for index, chunk in enumerate(retrieved_chunks, start=1):
        context_lines.append(
            f"[Chunk {index} | Page {chunk['page_number']}]: {chunk['text']}"
        )

    context = "\n\n".join(context_lines) if context_lines else "No relevant context was retrieved."
    system = (
        "You are a document question-answering assistant. Answer only from the supplied context. "
        f"If the answer is not supported by the context, say exactly: \"{UNKNOWN_ANSWER}\" "
        "Keep the answer concise and identify the page numbers used."
    )
    user = f"Context:\n{context}\n\nQuestion: {question}\n\nAnswer:"
    return [
        {"role": "system", "content": system},
        {"role": "user", "content": user},
    ]


def generate_answer(question: str, retrieved_chunks: list[dict]) -> str:
    """Call OpenRouter and return the generated answer."""
    load_dotenv()
    api_key = os.getenv("OPENROUTER_API_KEY")
    if not api_key:
        raise RuntimeError("OPENROUTER_API_KEY is missing. Add it to your .env file.")

    client = OpenAI(
        base_url=os.getenv("OPENROUTER_BASE_URL", "https://openrouter.ai/api/v1"),
        api_key=api_key,
    )
    model = os.getenv("OPENROUTER_MODEL", "google/gemini-2.5-flash")
    messages = build_prompt(question, retrieved_chunks)

    try:
        response = client.chat.completions.create(
            model=model,
            messages=messages,
            max_tokens=300,
            temperature=0.2,
        )
        content = response.choices[0].message.content
        if not content:
            raise RuntimeError("The LLM returned an empty response.")
        return content.strip()
    except Exception as exc:
        raise RuntimeError(f"LLM request failed: {exc}") from exc
