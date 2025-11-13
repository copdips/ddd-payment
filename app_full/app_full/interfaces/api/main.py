from fastapi import FastAPI

from app_full.interfaces.api.routes import payment


def create_app() -> FastAPI:
    app = FastAPI(title="Clean Architecture Backend")
    app.include_router(payment.router)
    return app


app = create_app()
