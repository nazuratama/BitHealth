from typing import Dict, List, Any
from langgraph.graph import StateGraph, END

from app.services.embedding import EmbeddingService
from app.stores.base import DocumentStore

class RagWorkflow:
    # Retrieve -> Answer graph
    def __init__(self, embedder: EmbeddingService, store: DocumentStore, search_limit: int = 2):
        self.embedder = embedder
        self.store = store
        self.search_limit = search_limit
        self.chain = self._build_graph()

    def _build_graph(self):
        workflow = StateGraph(dict)
        workflow.add_node("retrieve", self._retrieve)
        workflow.add_node("answer", self._answer)
        workflow.set_entry_point("retrieve")
        workflow.add_edge("retrieve", "answer")
        workflow.add_edge("answer", END)
        return workflow.compile()

    def _retrieve(self, state: Dict[str, Any]):
        query = state["question"]
        qvec = self.embedder.embed(query)
        results = self.store.search(query=query, query_vector=qvec, limit=self.search_limit)
        state["context"] = results
        return state

    def _answer(self, state: Dict[str, Any]):
        ctx: List[str] = state.get("context", [])
        if ctx:
            state["answer"] = f"I found this: '{ctx[0][:100]}...'"
        else:
            state["answer"] = "Sorry, I don't know."
        return state

    def invoke(self, question: str) -> Dict[str, Any]:
        return self.chain.invoke({"question": question})
