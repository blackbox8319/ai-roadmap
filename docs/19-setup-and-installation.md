# 19 — Setup and Installation

## Prerequisites

- Python 3.14
- Virtual environment (`.venv`)
- Git (for repo)

## Steps

1. Clone / open project at `D:\Ai-eng\ai-roadmap`.
2. Activate venv:
   ```powershell
   cd D:\Ai-eng\ai-roadmap
   .\.venv\Scripts\Activate.ps1
   ```
3. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```
4. Create `.env` with API keys.
   Start from `.env.example` and set `OPENROUTER_API_KEY`.
5. Generate sample PDF:
   ```powershell
   python tests\make_sample_pdf.py
   ```

## Current Status

Setup complete. Phase 1 deliverables in place.