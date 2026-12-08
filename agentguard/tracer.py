import time


class Tracer:
    def __init__(self):
        self.events = []

    def record(self, action: str, input_text: str, output_text: str, cost: float) -> None:
        self.events.append({
            "time": time.time(),
            "action": action,
            "input": input_text,
            "output": output_text,
            "cost": cost,
        })

    def total_cost(self) -> float:
        return sum(e["cost"] for e in self.events)

    def count(self) -> int:
        return len(self.events)