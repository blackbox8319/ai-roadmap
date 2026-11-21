"""
make_sample_pdf.py - Creates data/sample.pdf for testing the PDF loader.

Run once (or re-run any time):
    python tests/make_sample_pdf.py

The PDF has 3 pages; page 2 is intentionally blank so we can verify
that the loader handles empty pages correctly.
"""

from pathlib import Path

import pymupdf

OUT = Path(__file__).resolve().parent.parent / "data" / "sample.pdf"

PAGES = [
    "Page 1 title\n\n"
    "Retrieval-Augmented Generation combines retrieval with generation.\n"
    "The system searches documents first, then answers from them.",
    "",  # intentionally blank page
    "Page 3 title\n\n"
    "ChromaDB stores embeddings.\n"
    "Embeddings are numeric vectors that capture meaning.",
]


def main() -> None:
    doc = pymupdf.open()
    for content in PAGES:
        page = doc.new_page(width=595, height=842)  # A4 size
        if content:
            page.insert_text((72, 72), content, fontsize=14)
    doc.save(str(OUT))
    doc.close()
    print(f"Created {OUT} with {len(PAGES)} page(s)")


if __name__ == "__main__":
    main()