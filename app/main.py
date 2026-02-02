import sys

from contextlib import asynccontextmanager
from fastapi import FastAPI

from app.core.config import Settings
from app.api.routes import router
from app.services.embedding import FakeEmbeddingService
from app.stores.memory_store import InMemoryDocumentStore
from app.stores.qdrant_store import QdrantDocumentStore
from app.rag.workflow import RagWorkflow

def build_store(settings: Settings):
    # Qdrant or memory
    try:
        store = QdrantDocumentStore(
            url=settings.qdrant_url,
            collection_name=settings.collection_name,
            vector_size=settings.vector_size,
        )
        return store, True
    except Exception as e:
        print("Qdrant init failed:", repr(e), file=sys.stderr)
        return InMemoryDocumentStore(), False


@asynccontextmanager
async def lifespan(app: FastAPI):
    settings = Settings()
    embedder = FakeEmbeddingService(dim=settings.vector_size)
    store, using_qdrant = build_store(settings)
    rag_workflow = RagWorkflow(embedder=embedder, store=store, search_limit=settings.search_limit)

    # Explicit dependencies
    app.state.settings = settings
    app.state.embedder = embedder
    app.state.store = store
    app.state.using_qdrant = using_qdrant
    app.state.rag_workflow = rag_workflow

    yield

def create_app() -> FastAPI:
    app = FastAPI(title="Learning RAG Demo (Refactored)", lifespan=lifespan)
    app.include_router(router)
    return app

app = create_app()
