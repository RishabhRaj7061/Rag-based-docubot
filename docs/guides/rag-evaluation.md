# RAG Evaluation

Evaluate retrieval and generation separately.

- Build a small set of questions with expected answers.
- Check whether the right chunks are retrieved first.
- Score answer faithfulness to the retrieved context.
- Track failures by type: retrieval, reasoning, or formatting.
- Re-run the set after every pipeline change.
