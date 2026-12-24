# Embeddings Guide

Embeddings turn text into vectors that capture semantic similarity.

- Use the same embedding model for documents and questions.
- Rebuild the index when the model changes.
- Normalise vectors if your similarity metric expects it.
- Keep chunk metadata for source attribution.
- Compare models on your own documents before switching.
