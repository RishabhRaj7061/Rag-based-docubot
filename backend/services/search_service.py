"""TF-IDF cosine-similarity search over indexed document chunks.

Matches the lightweight index written by vector_service; no heavy
embedding model is loaded, so search stays within free-hosting memory.
"""

import json
import math
from collections import Counter
from pathlib import Path

from backend.services.vector_service import tokenize

BASE_DIR = Path(__file__).resolve().parents[2]
INDEX_DIR = BASE_DIR / "data" / "indexes"


def search_documents(
    document_id: str,
    query: str,
    k: int = 3,
) -> list[dict]:
    index_file = INDEX_DIR / document_id / "index.json"
    if not index_file.is_file():
        raise FileNotFoundError(
            f"Index files are missing for document {document_id}"
        )

    data = json.loads(index_file.read_text(encoding="utf-8"))
    records = data["records"]
    idf = data["idf"]
    vectors = data["vectors"]

    if not records:
        return []

    query_counts = Counter(
        token for token in tokenize(query) if token in idf
    )
    if not query_counts:
        # No overlapping terms: return the first chunks as context.
        return [
            {
                "text": record["text"],
                "filename": record.get("filename"),
                "page_number": record.get("page_number", "Unknown"),
                "score": 0.0,
            }
            for record in records[:k]
        ]

    query_vector = {
        term: (1 + math.log(count)) * idf[term]
        for term, count in query_counts.items()
    }
    norm = math.sqrt(sum(value * value for value in query_vector.values()))
    if norm:
        query_vector = {
            term: value / norm for term, value in query_vector.items()
        }

    scored = []
    for record, vector in zip(records, vectors):
        score = sum(
            query_vector[term] * vector.get(term, 0.0)
            for term in query_vector
        )
        scored.append((score, record))

    scored.sort(key=lambda item: item[0], reverse=True)

    return [
        {
            "text": record["text"],
            "filename": record.get("filename"),
            "page_number": record.get("page_number", "Unknown"),
            "score": float(score),
        }
        for score, record in scored[:k]
    ]
