class BudgetExceeded(Exception):
    """Raised when an agent tries to spend beyond its limit."""


class Budget:
    def __init__(self, limit: float):
        if limit <= 0:
            raise ValueError("limit must be greater than 0")
        self.limit = limit
        self.spent = 0.0

    def add_cost(self, cost: float) -> None:
        if cost < 0:
            raise ValueError("cost cannot be negative")
        if self.spent + cost > self.limit:
            raise BudgetExceeded(
                f"Budget exceeded: limit {self.limit}, "
                f"would spend {self.spent + cost:.4f}"
            )
        self.spent += cost

    @property
    def remaining(self) -> float:
        return self.limit - self.spent