"""
End-to-end test: Phase 2 (pdf_loader) + Phase 3 (chunking)
"""

import sys
from pathlib import Path

# Add project root to path so we can import from app/
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from app.pdf_loader import extract_text_from_pdf
from app.chunking import chunk_pages


def main():
    pages = extract_text_from_pdf("data/sample.pdf")
    print(f"PDF pages: {len(pages)}")
    for p in pages:
        print(f"  Page {p['page_number']}: {len(p['text'])} chars")

    chunks = chunk_pages(pages, chunk_size=200, overlap=50)
    print(f"\nTotal chunks: {len(chunks)}")
    print("\nFirst 3 chunks:")
    for c in chunks[:3]:
        print(f"  Chunk {c['chunk_index']} | Page {c['page_number']} | {c['text'][:60]}...")

    print("\nLast chunk:")
    c = chunks[-1]
    print(f"  Chunk {c['chunk_index']} | Page {c['page_number']} | {c['text'][:60]}...")


if __name__ == "__main__":
    main()