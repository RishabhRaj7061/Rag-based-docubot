# Performance

- Index documents once and reuse the FAISS index.
- Cache embeddings for repeated questions.
- Limit retrieved passages to what the answer needs.
- Measure indexing and query latency separately.
