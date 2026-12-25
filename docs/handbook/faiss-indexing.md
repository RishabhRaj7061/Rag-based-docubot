# FAISS indexing

- Store chunk text and metadata alongside the FAISS index.
- Rebuild the index when documents or embedding models change.
- Persist the index to avoid re-embedding on every restart.
- Keep index files out of git if they contain private document data.
