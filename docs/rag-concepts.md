# RAG Concepts Used in This Project

- **Chunking** splits a long document into smaller passages so retrieval can return only the relevant parts.
- **Overlap** repeats a little text between neighbouring chunks so sentences cut at a boundary keep their context.
- **Embeddings** turn text into vectors; passages with similar meaning end up close together.
- **Vector search** (FAISS here) finds the chunks whose embeddings are nearest to the question embedding.
- **Grounding** means asking the LLM to answer from the retrieved passages instead of its own memory, which reduces made-up details.
- **Top-k** controls how many chunks are retrieved: too few can miss the answer, too many adds noise and cost.
