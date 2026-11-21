"""
pdf_loader.py - Extract text from PDF files, page by page.

Uses PyMuPDF (imported as `pymupdf`; older code calls it `fitz`).

Why page-by-page?
    So every piece of text keeps its source page number. That lets the UI
    later show citations like "Answer from page 12".
"""

from pathlib import Path

import pymupdf  # PyMuPDF: the library that understands the PDF format


def extract_text_from_pdf(pdf_path: str) -> list[dict]:
    """
    Open a PDF and extract the text of every page.

    Args:
        pdf_path: Path to the PDF file.

    Returns:
        A list with one dict per page:
            {
                "page_number": 1,        # 1-based, as printed on the page
                "text": "..."            # extracted text, "" for blank pages
            }

    Raises:
        FileNotFoundError: If the path does not exist.
        ValueError: If the file is not a .pdf.
        RuntimeError: If PyMuPDF cannot read/parse the file.
    """
    path = Path(pdf_path)

    # 1. Validate input BEFORE touching the PDF library
    if not path.exists():
        raise FileNotFoundError(f"PDF not found: {pdf_path}")
    if path.suffix.lower() != ".pdf":
        raise ValueError(f"Not a PDF file (expected .pdf): {pdf_path}")

    pages: list[dict] = []

    # 2. `with` guarantees the file handle is closed even if an error occurs
    try:
        with pymupdf.open(str(path)) as doc:
            # 3. enumerate() gives us index (0-based) + page object
            for index, page in enumerate(doc):
                raw_text = page.get_text()

                # 4. Normalize: drop blank lines, strip each line.
                #    This makes chunking (Phase 3) much more predictable.
                text = "\n".join(
                    line.strip() for line in raw_text.splitlines() if line.strip()
                )

                # 5. Keep EVERY page, even blank ones, so page numbers stay honest
                pages.append({
                    "page_number": index + 1,  # humans count pages from 1
                    "text": text,
                })
    except Exception as exc:
        # `from exc` keeps the original error visible for debugging
        raise RuntimeError(f"Failed to extract text from {pdf_path}: {exc}") from exc

    return pages


def load_pdf(pdf_path: str) -> str:
    """
    Convenience helper: return the whole document as one string,
    pages joined by newlines, blank pages skipped.
    Use extract_text_from_pdf() when you need page numbers.
    """
    pages = extract_text_from_pdf(pdf_path)
    return "\n".join(page["text"] for page in pages if page["text"])


if __name__ == "__main__":
    # Manual smoke test: python app/pdf_loader.py <path-to-pdf>
    import sys

    if len(sys.argv) < 2:
        print("Usage: python app/pdf_loader.py <path-to-pdf>")
        sys.exit(1)

    target = sys.argv[1]
    extracted = extract_text_from_pdf(target)
    print(f"Extracted {len(extracted)} page(s) from {target}")
    for p in extracted:
        # Show a 120-char preview; mark blank pages explicitly
        preview = p["text"][:120].replace("\n", " ") if p["text"] else "<EMPTY PAGE>"
        print(f"  Page {p['page_number']}: {preview}")