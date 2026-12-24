# Security Policy

## Secrets and documents

- Keep API keys in a local `.env` file only; never commit them.
- Uploaded PDFs may contain sensitive information. Do not commit sample documents with real personal or company data.
- FAISS indexes and upload folders are local artifacts and must stay out of git.

## Reporting a vulnerability

Contact the repository owner privately through GitHub instead of opening a public issue. Include a description, reproduction steps using a harmless sample PDF, and the impact.

## Supported versions

Only the latest commit on `main` is supported.
