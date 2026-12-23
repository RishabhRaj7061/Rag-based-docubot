# Minimal demo of overlapping text chunking, the first step of the RAG pipeline.


def chunk_text(text, chunk_size=120, overlap=30):
    if overlap >= chunk_size:
        raise ValueError('overlap must be smaller than chunk_size')
    chunks = []
    start = 0
    while start < len(text):
        chunks.append(text[start:start + chunk_size])
        start += chunk_size - overlap
    return chunks


if __name__ == '__main__':
    sample = 'Retrieval augmented generation grounds answers in documents. ' * 6
    for i, chunk in enumerate(chunk_text(sample)):
        print(i, repr(chunk[:60]))
