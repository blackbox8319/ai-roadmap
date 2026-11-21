# 20 — Execution Guide

## Running Components (as implemented)

### LLM Demo
```powershell
python app\main.py
```

### Embedding Demo
```powershell
python app\embedding_demo.py
```

### PDF Loader
```powershell
python app\pdf_loader.py data\sample.pdf
```

### Sample PDF Generation
```powershell
python tests\make_sample_pdf.py
```

## Full RAG App

```powershell
streamlit run ui\streamlit_app.py
```