"""Semantic retrieval for user questions."""

from app.embeddings import generate_embedding
from app.vector_store import get_collection


def retrieve(question: str, top_k: int = 3, collection_name: str | None = None) -> list[dict]:
    """Embed a question and retrieve the closest document chunks."""
    if not question or not question.strip():
        raise ValueError("Question cannot be empty")
    if top_k < 1:
        raise ValueError("top_k must be at least 1")

    question_embedding = generate_embedding(question)
    collection = get_collection(collection_name)

    if collection.count() == 0:
        return []

    results = collection.query(
        query_embeddings=[question_embedding],
        n_results=min(top_k, collection.count()),
        include=["documents", "metadatas", "distances"],
    )

    documents = results.get("documents", [[]])[0]
    metadatas = results.get("metadatas", [[]])[0]
    distances = results.get("distances", [[]])[0]

    retrieved = []
    for document, metadata, distance in zip(documents, metadatas, distances):
        retrieved.append({
            "text": document,
            "page_number": int(metadata.get("page_number", 0)),
            "source": metadata.get("source", ""),
            "chunk_index": int(metadata.get("chunk_index", 0)),
            "similarity": max(0.0, 1.0 - float(distance)),
        })
    return retrieved
