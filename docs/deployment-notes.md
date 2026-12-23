# Deployment Notes

The app has two parts that must both be running:

- **Backend:** FastAPI service that handles uploads, indexing, and questions.
- **Frontend:** Streamlit UI that sends requests to the backend.

## Checklist

- Set API keys through environment variables, never in code.
- Pin dependency versions so the embedding model and FAISS behave the same across machines.
- Add a file-size limit for uploads to avoid very long indexing times.
- Log question latency and retrieval results when debugging answer quality.
- Remember uploaded documents may be private; do not store them longer than needed.
