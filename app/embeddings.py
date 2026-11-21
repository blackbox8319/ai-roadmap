"""
embeddings.py - Generate embeddings for text using Sentence Transformers.

Why embeddings?
    1. Convert text into numerical vectors that capture semantic meaning.
    2. Same model must embed BOTH document chunks and user questions
       so they live in the same vector space (enables cosine similarity).
    3. all-MiniLM-L6-v2 produces 384-dimensional vectors.

Model: sentence-transformers/all-MiniLM-L6-v2
- Output dimensions: 384
- Size: ~80 MB
- Runs on CPU (good for learning)
"""

from sentence_transformers import SentenceTransformer

# Global model instance - loaded once, reused across calls
_model = None


def load_model(model_name: str = "all-MiniLM-L6-v2") -> SentenceTransformer:
    """
    Load the SentenceTransformer model. Uses a global cache so the model
    is only loaded once per process.

    Args:
        model_name: Name of the SentenceTransformer model to load.

    Returns:
        A SentenceTransformer model instance.

    Note:
        First call downloads the model from Hugging Face (~80 MB).
        Subsequent calls use the local cache.
    """
    global _model
    if _model is None:
        _model = SentenceTransformer(model_name)
    return _model


def generate_embedding(text: str, model_name: str = "all-MiniLM-L6-v2") -> list[float]:
    """
    Generate an embedding for a single text string.

    Args:
        text: The text to embed.
        model_name: Name of the SentenceTransformer model.

    Returns:
        A list of 384 floats representing the text vector.

    Example:
        >>> vec = generate_embedding("Hello world")
        >>> len(vec)
        384
    """
    model = load_model(model_name)
    embedding = model.encode(text)
    return embedding.tolist()


def generate_embeddings(texts: list[str], model_name: str = "all-MiniLM-L6-v2") -> list[list[float]]:
    """
    Generate embeddings for a list of text strings (batch processing).

    Args:
        texts: List of text strings to embed.
        model_name: Name of the SentenceTransformer model.

    Returns:
        A list of embedding vectors (each is a list of 384 floats),
        aligned with the input texts.

    Example:
        >>> vecs = generate_embeddings(["Hello", "World"])
        >>> len(vecs)
        2
        >>> len(vecs[0])
        384
    """
    if not texts:
        return []

    model = load_model(model_name)
    embeddings = model.encode(texts)
    return embeddings.tolist()


if __name__ == "__main__":
    # Manual smoke test
    print("Loading embedding model...")
    model = load_model()
    print(f"Model loaded: {model}")

    # Single embedding
    single = generate_embedding("Employees receive 20 paid leave days per year.")
    print(f"\nSingle embedding dimensions: {len(single)}")
    print(f"First 5 values: {single[:5]}")

    # Batch embeddings
    batch_texts = [
        "Employees receive 20 paid leave days per year.",
        "ChromaDB stores embeddings as vectors.",
        "The sky is blue.",
    ]
    batch = generate_embeddings(batch_texts)
    print(f"\nBatch embeddings count: {len(batch)}")
    print(f"Each vector dimensions: {len(batch[0])}")

    # Determinism check: same text should produce same vector
    vec1 = generate_embedding("Hello world")
    vec2 = generate_embedding("Hello world")
    print(f"\nDeterminism check (same text -> same vector): {vec1 == vec2}")

    # Similarity check: similar texts should have similar vectors
    import numpy as np
    v1 = np.array(generate_embedding("machine learning"))
    v2 = np.array(generate_embedding("AI and ML"))
    v3 = np.array(generate_embedding("cooking recipes"))

    sim_similar = float(np.dot(v1, v2) / (np.linalg.norm(v1) * np.linalg.norm(v2)))
    sim_different = float(np.dot(v1, v3) / (np.linalg.norm(v1) * np.linalg.norm(v3)))
    print(f"\nCosine similarity (similar texts): {sim_similar:.3f}")
    print(f"Cosine similarity (different texts): {sim_different:.3f}")
    print(f"Expected: similar > different")