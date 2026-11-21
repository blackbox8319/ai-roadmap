"""End-to-end orchestration for PDF ingestion and question answering."""

from app.chunking import chunk_pages
from app.llm import UNKNOWN_ANSWER, generate_answer
from app.pdf_loader import extract_text_from_pdf
from app.retriever import retrieve
from app.vector_store import add_chunks, reset_collection


class RagPipeline:
    def __init__(self, chunk_size: int = 300, overlap: int = 50, top_k: int = 3):
        self.chunk_size = chunk_size
        self.overlap = overlap
        self.top_k = top_k
        self.source_name: str | None = None

    def ingest_pdf(self, pdf_path: str) -> dict:
        reset_collection()
        pages = extract_text_from_pdf(pdf_path)
        chunks = chunk_pages(
            pages,
            chunk_size=self.chunk_size,
            overlap=self.overlap,
        )
        if not chunks:
            raise ValueError("The PDF contains no extractable text.")

        source_name = pdf_path.replace("\\", "/").rsplit("/", 1)[-1]
        count = add_chunks(chunks, source_name=source_name)
        self.source_name = source_name
        return {
            "source": source_name,
            "page_count": len(pages),
            "chunk_count": count,
        }

    def ask(self, question: str) -> dict:
        if not question or not question.strip():
            raise ValueError("Question cannot be empty")

        chunks = retrieve(question, top_k=self.top_k)
        if not chunks:
            return {
                "answer": UNKNOWN_ANSWER,
                "sources": [],
            }

        answer = generate_answer(question, chunks)
        sources = [
            {
                "page_number": chunk["page_number"],
                "source": chunk["source"],
                "similarity": round(chunk["similarity"], 3),
            }
            for chunk in chunks
        ]
        return {"answer": answer, "sources": sources}
