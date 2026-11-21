"""Streamlit interface for the Basic RAG application."""

import shutil
import sys
from pathlib import Path

import streamlit as st


PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from app.rag_pipeline import RagPipeline


MAX_UPLOAD_BYTES = 10 * 1024 * 1024
UPLOAD_DIR = PROJECT_ROOT / "data" / "uploads"


st.set_page_config(page_title="Basic RAG", page_icon="📚", layout="wide")
st.title("Basic RAG — Document Question Answering")

if "pipeline" not in st.session_state:
    st.session_state.pipeline = RagPipeline()
if "ingested_file" not in st.session_state:
    st.session_state.ingested_file = None

uploaded_file = st.file_uploader("Upload a PDF", type=["pdf"])

if uploaded_file is not None:
    if uploaded_file.size > MAX_UPLOAD_BYTES:
        st.error("The PDF exceeds the 10 MB upload limit.")
    else:
        UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
        uploaded_path = UPLOAD_DIR / uploaded_file.name
        with uploaded_path.open("wb") as file:
            shutil.copyfileobj(uploaded_file, file)

        if st.session_state.ingested_file != uploaded_file.name:
            with st.spinner("Extracting, chunking, embedding, and indexing the PDF..."):
                try:
                    result = st.session_state.pipeline.ingest_pdf(str(uploaded_path))
                    st.session_state.ingested_file = uploaded_file.name
                    st.success(
                        f"Indexed {result['source']}: "
                        f"{result['page_count']} pages, {result['chunk_count']} chunks"
                    )
                except Exception as exc:
                    st.error(str(exc))

question = st.text_input("Ask a question about the uploaded document")
ask = st.button("Ask", disabled=st.session_state.ingested_file is None)

if ask:
    with st.spinner("Searching and generating the answer..."):
        try:
            result = st.session_state.pipeline.ask(question)
            st.subheader("Answer")
            st.write(result["answer"])

            if result["sources"]:
                st.subheader("Sources")
                for source in result["sources"]:
                    st.write(
                        f"- {source['source']} — Page {source['page_number']} "
                        f"(similarity {source['similarity']:.3f})"
                    )
        except Exception as exc:
            st.error(str(exc))
