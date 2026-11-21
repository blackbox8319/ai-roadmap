"""
chunking.py - Split text into overlapping chunks with page metadata.

Why chunking?
    1. Embedding models have token limits (~512 tokens for all-MiniLM-L6-v2).
    2. Smaller chunks improve semantic search quality.
    3. Smaller chunks reduce LLM context bloat.
    4. Page metadata must survive chunking so we can cite sources later.

Strategy: Character-based sliding window.
- chunk_size: 300 characters (safe for 512-token limit)
- overlap:    50 characters (prevents context loss at boundaries)
"""


def chunk_text(text: str, chunk_size: int = 300, overlap: int = 50) -> list[str]:
    """
    Split a single text string into overlapping chunks.

    Args:
        text: The raw text to chunk.
        chunk_size: Maximum characters per chunk.
        overlap: Number of characters to overlap between adjacent chunks.

    Returns:
        A list of text chunk strings.

    Example:
        >>> chunk_text("ABCDEFGHIJKLMNOPQRSTUVWXYZ", chunk_size=10, overlap=3)
        ['ABCDEFGHIJ', 'HIJKLMNOPQ', 'OPQRSTUVWX', 'UVWXYZ']
    """
    if chunk_size <= 0:
        raise ValueError("chunk_size must be greater than zero")
    if overlap < 0:
        raise ValueError("overlap cannot be negative")
    if overlap >= chunk_size:
        raise ValueError("overlap must be smaller than chunk_size")
    if not text or not text.strip():
        return []

    chunks: list[str] = []
    start = 0

    while start < len(text):
        # Take a slice of up to chunk_size characters
        end = start + chunk_size
        chunk = text[start:end]

        chunks.append(chunk)

        # Move forward by chunk_size - overlap
        start += chunk_size - overlap

    return chunks


def chunk_pages(pages: list[dict], chunk_size: int = 300, overlap: int = 50) -> list[dict]:
    """
    Split all pages into chunks, preserving page metadata.

    Args:
        pages: List of page dicts from pdf_loader:
               [{"page_number": int, "text": str}, ...]
        chunk_size: Maximum characters per chunk.
        overlap: Number of characters to overlap between adjacent chunks.

    Returns:
        A list of chunk dicts:
        [
            {"text": str, "page_number": int, "chunk_index": int},
            ...
        ]

    Example:
        >>> pages = [{"page_number": 1, "text": "Hello world. This is a test."}]
        >>> chunks = chunk_pages(pages, chunk_size=10, overlap=2)
        >>> chunks[0]["page_number"]
        1
    """
    all_chunks: list[dict] = []
    global_index = 0

    for page in pages:
        page_number = page["page_number"]
        text = page.get("text", "")

        # Skip empty pages
        if not text or not text.strip():
            continue

        # Split this page's text into chunks
        text_chunks = chunk_text(text, chunk_size=chunk_size, overlap=overlap)

        for chunk_text_str in text_chunks:
            all_chunks.append({
                "text": chunk_text_str,
                "page_number": page_number,
                "chunk_index": global_index,
            })
            global_index += 1

    return all_chunks


if __name__ == "__main__":
    # Manual smoke test
    sample_pages = [
        {"page_number": 1, "text": "Retrieval-Augmented Generation combines retrieval with generation. The system searches documents first, then answers from them."},
        {"page_number": 2, "text": ""},  # intentionally blank page
        {"page_number": 3, "text": "ChromaDB stores embeddings. Embeddings are numeric vectors that capture meaning in documents."},
    ]

    chunks = chunk_pages(sample_pages, chunk_size=60, overlap=10)

    print(f"Generated {len(chunks)} chunk(s)")
    print("=" * 60)
    for c in chunks:
        preview = c["text"][:50].replace("\n", " ")
        print(f"  Chunk {c['chunk_index']} (Page {c['page_number']}): {preview}...")