# Clean Architecture Backend

This project is a Clean Architecture + DDD style FastAPI backend for a simple payment execution flow.

## Layers

- domain: entities and domain services (no framework deps)
- use_cases: application services coordinating domain logic
- infrastructure: DB, connectors, repository implementations
- interfaces: FastAPI HTTP API

## Quick start

```bash
uv sync
cd app_full
cp .env.example .env
uv run python -m app_full.infrastructure.persistence.database_init
uv run uvicorn app_full.interfaces.api.main:app --reload --port 8002
```

Then:

```bash
curl -X POST http://127.0.0.1:8000/payments/execute \
  -H "Content-Type: application/json" \
  -d '{
    "payment_id": "pay_123",
    "source_account_id": "acc_001",
    "source_bank_code": "BNP",
    "destination_iban": "FR761234567890",
    "amount": 100.50,
    "currency": "EUR"
  }'
```
