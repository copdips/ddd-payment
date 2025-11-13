from app_simple.domain.greeting import Greeting


class InMemoryGreetingRepository:
    def get_greeting(self) -> Greeting:
        return Greeting(message="Hello from clean architecture simple example")
