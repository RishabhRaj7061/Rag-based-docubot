# Security notes

Uploaded PDFs may contain sensitive text, so treat documents, extracted chunks, and the FAISS index as private data.

- Never commit API keys or uploaded documents to the repository.
- Load secrets from environment variables and rotate them if exposed.
- Validate file type and size before parsing an upload.
- Delete temporary files and indexes when a session ends.
- Show source passages only to the user who uploaded the document.
