# Troubleshooting

## The backend does not start

- Confirm the virtual environment is active and dependencies are installed.
- Check that no other process is using the backend port.
- Verify required environment variables such as the model API key are set, without committing them.

## Answers ignore the uploaded document

- Re-upload the PDF so it is extracted, chunked, and indexed again.
- Try wording close to the document text.
- Scanned PDFs need OCR before extraction can work.

## Irrelevant retrieval

- Reduce chunk size so each chunk covers one topic.
- Increase overlap if answers lose context at boundaries.
- Strip repeated headers and footers during extraction.

## Slow responses

- Index large PDFs once and reuse the FAISS index.
- Reduce the number of retrieved passages.
- Check latency to the model provider.
