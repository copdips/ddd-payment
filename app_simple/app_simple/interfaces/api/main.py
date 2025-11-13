from fastapi import FastAPI

from app_simple.infrastructure.greeting_repo import InMemoryGreetingRepository
from app_simple.use_cases.get_greeting import GetGreetingUseCase

app = FastAPI(title="Clean Architecture Simple")

repo = InMemoryGreetingRepository()
use_case = GetGreetingUseCase(repo)


@app.get("/greeting")
def get_greeting():
    greeting = use_case.run()
    return {"message": greeting.message}
