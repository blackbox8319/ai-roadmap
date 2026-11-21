"""
End-to-end test: Phase 2 (pdf_loader) + Phase 3 (chunking) + Phase 4 (embeddings)
"""

import sys
from pathlib import Path

# Add project root to path so we can import from app/
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from app.pdf_loader import extract_text_from_pdf
from app.chunking import chunk_pages
from app.embeddings import generate_embedding, generate_embeddings


def main():
    # Phase 2: Extract pages from PDF
    pages = extract_text_from_pdf("data/sample.pdf")
    print(f"Phase 2 - PDF pages extracted: {len(pages)}")
    for p in pages:
        print(f"  Page {p['page_number']}: {len(p['text'])} chars")

    # Phase 3: Chunk pages
    chunks = chunk_pages(pages, chunk_size=200, overlap=50)
    print(f"\nPhase 3 - Chunks generated: {len(chunks)}")
    for c in chunks[:3]:
        print(f"  Chunk {c['chunk_index']} | Page {c['page_number']} | {c['text'][:50]}...")

    # Phase 4: Generate embeddings for chunks
    chunk_texts = [c["text"] for c in chunks]
    embeddings = generate_embeddings(chunk_texts)
    print(f"\nPhase 4 - Embeddings generated: {len(embeddings)}")
    print(f"  Each vector dimensions: {len(embeddings[0])}")

    # Verify alignment: chunks[i] matches embeddings[i]
    print(f"\nAlignment check: {len(chunks)} chunks == {len(embeddings)} embeddings")
    print(f"  Chunk 0 text: {chunks[0]['text'][:60]}...")
    print(f"  Embedding 0 first 5 values: {embeddings[0][:5]}")

    # Embed a user question (same model -> same vector space)
    question = "How many paid leave days do employees get?"
    question_embedding = generate_embedding(question)
    print(f"\nQuestion embedding dimensions: {len(question_embedding)}")
    print(f"  Question: '{question}'")

    # Show that question and chunks are comparable (same space)
    import numpy as np
    q_vec = np.array(question_embedding)
    best_sim = -1
    best_chunk = None
    for i, emb in enumerate(embeddings):
        chunk_vec = np.array(emb)
        sim = float(np.dot(q_vec, chunk_vec) / (np.linalg.norm(q_vec) * np.linalg.norm(chunk_vec)))
        if sim > best_sim:
            best_sim = sim
            best_chunk = chunks[i]
    print(f"\nMost similar chunk to question (similarity={best_sim:.3f}):")
    print(f"  Page {best_chunk['page_number']}: {best_chunk['text'][:80]}...")


if __name__ == "__main__":
    main()