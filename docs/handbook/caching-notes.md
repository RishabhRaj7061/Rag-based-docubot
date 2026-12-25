# Caching

- Cache embeddings keyed by document hash and model name.
- Cache answers only within a session for privacy.
- Invalidate the index cache when documents change.
- Measure cache hit rate before adding complexity.
