"""Persistent vector storage backed by ChromaDB."""

import os
from pathlib import Path
from typing import Iterable

import chromadb
from chromadb.api.models.Collection import Collection
from chromadb.errors import NotFoundError

from app.embeddings import generate_embeddings


DEFAULT_DB_PATH = "./chroma_db"
DEFAULT_COLLECTION_NAME = "rag_documents"


def get_collection(
    collection_name: str | None = None,
    db_path: str | None = None,
) -> Collection:
    """Return a persistent Chroma collection using cosine similarity."""
    name = collection_name or os.getenv("CHROMA_COLLECTION_NAME", DEFAULT_COLLECTION_NAME)
    path = db_path or os.getenv("CHROMA_DB_PATH", DEFAULT_DB_PATH)
    Path(path).mkdir(parents=True, exist_ok=True)

    client = chromadb.PersistentClient(path=path)
    return client.get_or_create_collection(
        name=name,
        metadata={"hnsw:space": "cosine"},
    )


def reset_collection(
    collection_name: str | None = None,
    db_path: str | None = None,
) -> Collection:
    """Delete and recreate a collection so a newly uploaded PDF has isolated context."""
    name = collection_name or os.getenv("CHROMA_COLLECTION_NAME", DEFAULT_COLLECTION_NAME)
    path = db_path or os.getenv("CHROMA_DB_PATH", DEFAULT_DB_PATH)
    Path(path).mkdir(parents=True, exist_ok=True)

    client = chromadb.PersistentClient(path=path)
    try:
        client.delete_collection(name=name)
    except NotFoundError:
        pass
    return client.create_collection(
        name=name,
        metadata={"hnsw:space": "cosine"},
    )


def add_chunks(
    chunks: Iterable[dict],
    source_name: str,
    collection_name: str | None = None,
    db_path: str | None = None,
) -> int:
    """Embed and persist chunks. Returns the number of chunks stored."""
    chunk_list = [chunk for chunk in chunks if str(chunk.get("text", "")).strip()]
    if not chunk_list:
        raise ValueError("No text chunks available to store")

    embeddings = generate_embeddings([chunk["text"] for chunk in chunk_list])
    collection = get_collection(collection_name, db_path)

    ids = [
        f"{source_name}:{chunk['chunk_index']}"
        for chunk in chunk_list
    ]
    metadatas = [
        {
            "source": source_name,
            "page_number": int(chunk["page_number"]),
            "chunk_index": int(chunk["chunk_index"]),
        }
        for chunk in chunk_list
    ]

    collection.upsert(
        ids=ids,
        embeddings=embeddings,
        documents=[chunk["text"] for chunk in chunk_list],
        metadatas=metadatas,
    )
    return len(chunk_list)
