# AgentGuard

Guardrails, spending limits, and action logs for AI agents.

AI agents can take actions on their own, like sending emails or spending money. AgentGuard sits between the agent and those actions so you can:

- **Limit spending** with a per-run budget that stops the agent when it's reached
- **Block risky actions** using a YAML policy file
- **Record every call** with its input, output, and cost

## Quick example

```python
from agentguard.guard import Guard
from agentguard.policy import Policy
from agentguard.budget import Budget

guard = Guard(Policy(blocked_actions=["delete_file"]), Budget(1.0))
result = guard.run("search", "hi", 0.1, lambda x: "hello " + x)
print(result)  # hello hi
```

## Project structure

```
agentguard/   core modules: budget, policy, tracer, guard
policies/     YAML rule files
tests/        automated tests
```

## Run the tests

```bash
pip install pytest pyyaml
python -m pytest
```

## Status

Early version. The core guardrails, budget, and logging are implemented and tested. A dashboard and a demo agent are planned.
