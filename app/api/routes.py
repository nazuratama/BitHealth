import time
from fastapi import APIRouter, Depends, HTTPException, Request

from app.api.schemas import QuestionRequest, DocumentRequest
from app.rag.workflow import RagWorkflow

router = APIRouter()

def get_workflow(request: Request) -> RagWorkflow:
    return request.app.state.rag_workflow

@router.post("/ask")
def ask_question(req: QuestionRequest, workflow: RagWorkflow = Depends(get_workflow)):
    start = time.time()
    try:
        result = workflow.invoke(req.question)
        return {
            "question": req.question,
            "answer": result["answer"],
            "context_used": result.get("context", []),
            "latency_sec": round(time.time() - start, 3),
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/add")
def add_document(req: DocumentRequest, request: Request):
    try:
        embedder = request.app.state.embedder
        store = request.app.state.store

        vec = embedder.embed(req.text)

        # Store-specific insert
        if hasattr(store, "add_with_vector"):
            doc_id = store.add_with_vector(req.text, vec)
        else:
            doc_id = store.add(req.text)

        return {"id": doc_id, "status": "added"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/status")
def status(request: Request):
    store = request.app.state.store
    using_qdrant = request.app.state.using_qdrant

    return {
        "qdrant_ready": using_qdrant,
        "in_memory_docs_count": store.count() if not using_qdrant else 0,
        "graph_ready": request.app.state.rag_workflow is not None,
    }
