### Design decisions

I separated the project into API (routes + schemas), services (embedding), stores (Qdrant vs in-memory), and a dedicated RagWorkflow for LangGraph. Initialization is centralized in the FastAPI lifespan hook, and dependencies are passed explicitly via app.state + Depends.

### Trade-off

Qdrant requires vectors during insert, so the Qdrant store exposes add_with_vector() while the memory store keeps add(text). This keeps the external HTTP API unchanged but introduces a small backend-specific method.

### Maintainability improvements

The refactor removes global state, improves separation of concerns, and makes the core units easy to test in isolation by injecting fake or mocked dependencies.
