from unittest.mock import patch

import pytest

from app.chunking import chunk_text
from app.llm import UNKNOWN_ANSWER, build_prompt
from app.rag_pipeline import RagPipeline


def test_chunk_validation_rejects_overlap_at_or_above_size():
    with pytest.raises(ValueError):
        chunk_text("text", chunk_size=10, overlap=10)


def test_prompt_contains_context_question_and_unknown_fallback():
    messages = build_prompt(
        "How many days?",
        [{"text": "Employees receive 20 days.", "page_number": 4}],
    )
    assert "[Chunk 1 | Page 4]: Employees receive 20 days." in messages[1]["content"]
    assert "How many days?" in messages[1]["content"]
    assert UNKNOWN_ANSWER in messages[0]["content"]


def test_retriever_returns_empty_when_no_indexed_context(monkeypatch):
    class EmptyCollection:
        def count(self):
            return 0

    monkeypatch.setattr("app.retriever.generate_embedding", lambda _: [0.0] * 384)
    monkeypatch.setattr("app.retriever.get_collection", lambda _: EmptyCollection())

    from app.retriever import retrieve

    assert retrieve("question") == []


def test_pipeline_ask_handles_missing_context(monkeypatch):
    monkeypatch.setattr("app.rag_pipeline.retrieve", lambda *_args, **_kwargs: [])
    pipeline = RagPipeline()
    result = pipeline.ask("Is this documented?")
    assert result == {"answer": UNKNOWN_ANSWER, "sources": []}


def test_pipeline_ingest_end_to_end(monkeypatch):
    pages = [{"page_number": 1, "text": "A short policy."}]
    chunks = [{"text": "A short policy.", "page_number": 1, "chunk_index": 0}]

    monkeypatch.setattr("app.rag_pipeline.reset_collection", lambda: object())
    monkeypatch.setattr("app.rag_pipeline.extract_text_from_pdf", lambda _: pages)
    monkeypatch.setattr("app.rag_pipeline.chunk_pages", lambda *_args, **_kwargs: chunks)
    monkeypatch.setattr("app.rag_pipeline.add_chunks", lambda *_args, **_kwargs: 1)

    result = RagPipeline().ingest_pdf("data/policy.pdf")
    assert result == {"source": "policy.pdf", "page_count": 1, "chunk_count": 1}
