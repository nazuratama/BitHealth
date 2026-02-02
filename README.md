# Learning RAG Demo (Refactored)

This repo contains a small FastAPI + LangGraph + (optional) Qdrant demo that has been refactored for better code structure (separation of concerns, explicit dependencies, testability). For short refactor notes see [notes.md](notes.md).

## Requirements

- Python dependencies (`requirements.txt`)
- Docker for Qdrant

> Note: Qdrant runs on `http://127.0.0.1:6333` (IPv4). If you previously used `localhost`, prefer `127.0.0.1` for consistency.

## Makefile commands

### Setup & run

- **Install dependencies**

  ```bash
  make install
  ```

- **Run the API server**

  ```bash
  make run
  ```

- **Open Swagger URL (printed)**
  ```bash
  make swagger
  ```

### API quick checks (in another terminal)

- **Status**

  ```bash
  make status
  ```

- **Add a sample document**

  ```bash
  make add
  ```

- **Ask a sample question**
  ```bash
  make ask
  ```

### Qdrant (optional)

- **Run Qdrant container**

  ```bash
  make qdrant
  ```

  Keep it running in its terminal.

- **Stop Qdrant container**
  ```bash
  make qdrant-stop
  ```

> Important: the app selects Qdrant vs in-memory at startup.  
> After starting Qdrant, **restart the FastAPI server** (`Ctrl+C`, then `make run`) and re-check:

```bash
make status
```

You should see `qdrant_ready: true`.

### Cleanup

- **Delete venv + Python caches**
  ```bash
  make delete
  ```

## Endpoints

- `GET /status`
- `POST /add` body: `{"text":"..."}`
- `POST /ask` body: `{"question":"..."}`

Swagger UI: `http://127.0.0.1:8000/docs`
