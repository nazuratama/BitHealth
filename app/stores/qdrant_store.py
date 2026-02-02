from typing import List
from threading import Lock

from qdrant_client import QdrantClient
from qdrant_client.models import PointStruct, VectorParams, Distance

from .base import DocumentStore

class QdrantDocumentStore(DocumentStore):
    # Qdrant-backed store
    def __init__(self, url: str, collection_name: str, vector_size: int):
        self.client = QdrantClient(url)
        self.collection_name = collection_name
        self.vector_size = vector_size

        self._id_lock = Lock()
        self._next_id = 0

        # Recreate demo collection
        self.client.recreate_collection(
            collection_name=self.collection_name,
            vectors_config=VectorParams(size=self.vector_size, distance=Distance.COSINE),
        )

    def _new_id(self) -> int:
        with self._id_lock:
            doc_id = self._next_id
            self._next_id += 1
        return doc_id

    def add(self, text: str) -> int:
        # Vector required here
        raise NotImplementedError("Use add_with_vector")

    def add_with_vector(self, text: str, vector: List[float]) -> int:
        doc_id = self._new_id()
        self.client.upsert(
            collection_name=self.collection_name,
            points=[PointStruct(id=doc_id, vector=vector, payload={"text": text})],
        )
        return doc_id

    def search(self, query: str, query_vector: List[float], limit: int) -> List[str]:
        hits = self.client.search(
            collection_name=self.collection_name,
            query_vector=query_vector,
            limit=limit,
        )
        return [h.payload["text"] for h in hits]

    def count(self) -> int:
        # Keep demo parity
        return 0
