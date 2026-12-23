# Architecture

DocuBot answers questions about an uploaded PDF using retrieval-augmented generation.

## Ingestion

1. The PDF is uploaded through the Streamlit frontend.
2. Text is extracted and split into overlapping chunks.
3. Each chunk is embedded and stored in a FAISS index.

## Question answering

1. The question is embedded with the same model used for chunks.
2. FAISS returns the most similar chunks.
3. Those chunks are placed in the prompt as context for the LLM.
4. The answer is returned through the FastAPI backend to the frontend.

Keeping retrieval separate from generation makes it possible to debug bad answers by first checking whether the right chunks were retrieved.
