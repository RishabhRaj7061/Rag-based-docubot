# Contributing

Thanks for improving DocuBot, the RAG-based PDF Q&A chatbot.

## Setup

```bash
pip install -r requirements.txt
cp .env.example .env  # add your own API keys
```

Run the backend with `uvicorn backend.main:app --reload` and the frontend with `streamlit run frontend/streamlit_app.py` (see README for details).

## Guidelines

- One focused change per pull request.
- Add tests in `tests/` for retrieval, chunking, or API changes; tests must not need real API keys or uploaded PDFs.
- Run `python -m pytest tests/ -v` before submitting.
- Never commit API keys, uploaded documents, or FAISS index files.
