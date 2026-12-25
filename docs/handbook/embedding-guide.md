# Embedding guide

- Embed chunks and questions with the same model so vectors are comparable.
- Re-index all chunks when changing the embedding model.
- Normalise vectors if using inner-product similarity as cosine similarity.
- Cache embeddings for unchanged documents to save time and cost.
