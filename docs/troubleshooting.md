# Troubleshooting

## Answers say the document has no information

The relevant passage may not have been retrieved. Try rephrasing the question with words that appear in the PDF, or increase top-k.

## Uploaded PDF produces no text

Scanned PDFs contain images, not selectable text. Run OCR first or use a text-based PDF.

## Slow first answer

Embedding the document and building the FAISS index happens before the first question can be answered, so large PDFs take longer to prepare.

## Backend connection errors

Check that the FastAPI server is running and that the frontend points at the correct host and port.
