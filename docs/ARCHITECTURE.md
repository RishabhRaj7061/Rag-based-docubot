# Architecture

DocuBot answers questions about uploaded PDF documents using retrieval-augmented generation (RAG).

## Components

- **Streamlit frontend** — uploads PDFs, accepts questions, and renders answers with their sources.
- **FastAPI backend** — exposes the document-processing and question-answering endpoints.
- **LangChain** — splits extracted text into chunks and orchestrates retrieval and answer generation.
- **FAISS** — stores chunk embeddings and returns the passages most similar to a question.

## Request flow

1. A PDF is uploaded through the Streamlit interface.
2. The backend extracts its text and splits it into overlapping chunks.
3. Chunks are embedded and indexed in FAISS.
4. A question is embedded and matched against the index.
5. The retrieved passages are passed to the language model as context.
6. The answer is returned together with the source passages so it can be checked.

## Design notes

- Keeping retrieval and generation separate makes each stage testable in isolation.
- Returning source passages keeps answers verifiable instead of opaque.
- Chunk size and overlap trade answer precision against context completeness; both should be tuned against real documents.
