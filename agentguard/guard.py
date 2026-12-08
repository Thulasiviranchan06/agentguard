from agentguard.budget import Budget
from agentguard.policy import Policy
from agentguard.tracer import Tracer


class Guard:
    def __init__(self, policy: Policy, budget: Budget):
        self.policy = policy
        self.budget = budget
        self.tracer = Tracer()

    def run(self, action: str, input_text: str, cost: float, func):
        if not self.policy.is_action_allowed(action):
            raise PermissionError(f"Action '{action}' is blocked by policy")

        self.budget.add_cost(cost)
        output = func(input_text)
        self.tracer.record(action, input_text, str(output), cost)
        return output