from app_simple.domain.greeting import Greeting


class GetGreetingUseCase:
    def __init__(self, repo):
        self._repo = repo

    def run(self) -> Greeting:
        return self._repo.get_greeting()
