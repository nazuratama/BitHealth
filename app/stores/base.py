from typing import List, Protocol

class DocumentStore(Protocol):
    def add(self, text: str) -> int:
        ...

    def search(self, query: str, query_vector: List[float], limit: int) -> List[str]:
        ...

    def count(self) -> int:
        ...
