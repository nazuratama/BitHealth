# Makefile for simple install and test

.PHONY: help venv install run swagger status add ask qdrant qdrant-stop delete

PYTHON ?= python3
PORT   ?= 8000
HOST   ?= 0.0.0.0
VENV   ?= .venv
PIP    := $(VENV)/bin/pip
PY     := $(VENV)/bin/python
QDRANT_IMAGE ?= docker.io/qdrant/qdrant:latest

help:
	@echo "Targets:"
	@echo "  make install      - create venv + install deps"
	@echo "  make run          - run uvicorn"
	@echo "  make swagger      - print Swagger URL"
	@echo "  make status       - call GET /status"
	@echo "  make add          - call POST /add (sample doc)"
	@echo "  make ask          - call POST /ask (sample question)"
	@echo "  make qdrant       - run Qdrant container"
	@echo "  make qdrant-stop  - stop Qdrant container"
	@echo "  make delete       - remove .venv and __pycache__"

venv:
	@test -d $(VENV) || $(PYTHON) -m venv $(VENV)

install: venv
	@$(PIP) install -U pip
	@$(PIP) install -r requirements.txt
	@echo "Installed."

run:
	@$(PY) -m uvicorn main:app --reload --host $(HOST) --port $(PORT)

swagger:
	@echo "http://127.0.0.1:$(PORT)/docs"

status:
	@curl -s http://127.0.0.1:$(PORT)/status ; echo

add:
	@curl -s -X POST http://127.0.0.1:$(PORT)/add \
		-H "Content-Type: application/json" \
		-d '{"text":"Dokumen contoh tentang FastAPI dan RAG."}' ; echo

ask:
	@curl -s -X POST http://127.0.0.1:$(PORT)/ask \
		-H "Content-Type: application/json" \
		-d '{"question":"FastAPI"}' ; echo

qdrant:
	@command -v docker >/dev/null 2>&1 && docker run --rm -p 6333:6333 -p 6334:6334 --name qdrant $(QDRANT_IMAGE) || \
	(command -v podman >/dev/null 2>&1 && podman run --rm -p 6333:6333 -p 6334:6334 --name qdrant $(QDRANT_IMAGE)) || \
	(echo "Need docker or podman"; exit 1)

qdrant-stop:
	@command -v docker >/dev/null 2>&1 && docker stop qdrant || true
	@command -v podman >/dev/null 2>&1 && podman stop qdrant || true

delete:
	@echo "Removing .venv and caches..."
	@rm -rf .venv
	@find . -type d -name "__pycache__" -prune -exec rm -rf {} +
	@find . -type f -name "*.pyc" -delete
	@find . -type f -name "*.pyo" -delete
	@echo "Done."