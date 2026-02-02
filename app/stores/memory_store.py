from typing import List
from .base import DocumentStore

class InMemoryDocumentStore(DocumentStore):
    def __init__(self):
        self._docs: List[str] = []

    def add(self, text: str) -> int:
        doc_id = len(self._docs)
        self._docs.append(text)
        return doc_id

    def search(self, query: str, query_vector: List[float], limit: int) -> List[str]:
        # Substring match fallback
        results = [d for d in self._docs if query.lower() in d.lower()]
        if not results and self._docs:
            results = [self._docs[0]]
        return results[:limit]

    def count(self) -> int:
        return len(self._docs)
