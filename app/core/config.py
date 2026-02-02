from pydantic import BaseModel

class Settings(BaseModel):
    qdrant_url: str = "http://127.0.0.1:6333"
    collection_name: str = "demo_collection"
    vector_size: int = 128
    search_limit: int = 2

