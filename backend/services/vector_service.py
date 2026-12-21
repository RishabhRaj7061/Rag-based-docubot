"""Lightweight TF-IDF indexing.

Replaces sentence-transformers + FAISS, which exceeded the memory limit
of free hosting (512 MB) and crashed the backend on every upload.
TF-IDF runs in pure Python with a tiny memory footprint and needs no
model download, while still giving relevant chunk retrieval for RAG.
"""

import json
import math
import re
from collections import Counter
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]
INDEX_DIR = BASE_DIR / "data" / "indexes"
INDEX_DIR.mkdir(parents=True, exist_ok=True)

TOKEN_RE = re.compile(r"[a-z0-9]+")


def tokenize(text: str) -> list[str]:
    return TOKEN_RE.findall(text.lower())


def save_document_vectors(document_id: str, chunks: list[dict]) -> dict:
    if not chunks:
        raise ValueError("No text chunks available to index.")

    records = []
    for chunk in chunks:
        text = chunk.get("text", "").strip()
        if not text:
            continue
        records.append({
            "text": text,
            "filename": chunk.get("filename", "Unknown document"),
            "page_number": chunk.get(
                "page_number", chunk.get("page", 1)
            ),
        })

    if not records:
        raise ValueError("No valid text chunks found.")

    # Document frequency for IDF.
    doc_freq: Counter = Counter()
    tokenized = []
    for record in records:
        tokens = tokenize(record["text"])
        tokenized.append(tokens)
        doc_freq.update(set(tokens))

    total = len(records)
    idf = {
        term: math.log((1 + total) / (1 + freq)) + 1.0
        for term, freq in doc_freq.items()
    }

    vectors = []
    for tokens in tokenized:
        counts = Counter(tokens)
        vector = {
            term: (1 + math.log(count)) * idf[term]
            for term, count in counts.items()
        }
        norm = math.sqrt(sum(value * value for value in vector.values()))
        if norm:
            vector = {term: value / norm for term, value in vector.items()}
        vectors.append(vector)

    index_path = INDEX_DIR / document_id
    index_path.mkdir(parents=True, exist_ok=True)
    (index_path / "index.json").write_text(
        json.dumps({"records": records, "idf": idf, "vectors": vectors}),
        encoding="utf-8",
    )

    return {
        "vectors_created": len(records),
        "embedding_dimensions": len(idf),
    }
