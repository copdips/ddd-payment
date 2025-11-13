.PHONY: dev run init-db

dev:
	uv run fastapi dev app/interfaces/api/main.py

run:
	uv run uvicorn app.interfaces.api.main:app --host 0.0.0.0 --port 8000

init-db:
	uv run python -m app.infrastructure.persistence.database_init
