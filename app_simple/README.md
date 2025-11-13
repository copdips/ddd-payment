# Clean Architecture Simple Example

This is a minimal but complete example of a Clean Architecture style FastAPI app.

Layers:

- domain: core business entity `Greeting`
- use_cases: `GetGreetingUseCase`
- infrastructure: in-memory repository
- interfaces: FastAPI route

## Quick start

```bash
uv sync
cd app_simple
uv run uvicorn app_simple.interfaces.api.main:app --reload --port 8001
```
