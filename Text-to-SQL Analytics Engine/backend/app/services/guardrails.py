from ..config import settings

class Guardrails:
    def __init__(self, limit: int = None):
        self.limit = limit or settings.guardrails.limit

    def enforce_limit(self, n: int) -> int:
        return min(n, self.limit)
