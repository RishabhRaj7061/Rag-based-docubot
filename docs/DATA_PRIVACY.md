# Data Privacy

## What data DocuBot handles

Uploaded PDFs, extracted text chunks, embeddings in the FAISS index, and your questions. Treat documents as sensitive by default.

## Where data goes

- Document chunks and questions are sent to the configured LLM/embedding provider to generate answers.
- Uploads and indexes are stored locally and must never be committed to git.
- API keys live only in your local `.env` file.

## Good practice

- Do not upload documents you are not comfortable sending to the configured provider.
- Delete upload/index folders when finished with a document.
- Use harmless sample PDFs in issues and pull requests.
