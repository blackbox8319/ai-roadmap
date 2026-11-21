# 01 — Project Overview

## Objective
Build a Basic Document Question Answering RAG (Retrieval-Augmented Generation) application for learning purposes.

## Problem Statement
Large language models (LLMs) are knowledgeable but have two limitations:
1. They do not know about private or recent documents (PDFs).
2. They hallucinate when they lack grounding context.

RAG solves this by **retrieving** relevant document chunks before **generating** an answer.

## Scope
- Upload PDF documents (10–50 pages)
- Extract text page-by-page
- Chunk text with metadata
- Embed chunks into vectors
- Store vectors in ChromaDB
- Answer user questions using retrieved context + LLM
- Display answers with page references in a web UI

## Out of Scope (initial version)
- Scanned/image PDFs (OCR)
- Conversation memory
- Multi-tenant / auth
- Advanced frameworks (LangChain, LlamaIndex)

## Expected Final Functionality
A user uploads a PDF, asks a natural-language question, and receives a grounded answer with the source page reference.