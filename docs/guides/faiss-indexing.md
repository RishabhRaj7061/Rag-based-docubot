# FAISS Indexing

FAISS provides fast similarity search over document vectors.

- Flat indexes are exact and fine for small collections.
- Approximate indexes trade a little recall for speed at scale.
- Persist the index together with its metadata.
- Version indexes so stale results are easy to spot.
- Measure query latency as the collection grows.
