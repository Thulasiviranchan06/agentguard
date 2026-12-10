from agentguard.budget import Budget, BudgetExceeded
from agentguard.guard import Guard
from agentguard.policy import Policy


def fake_search(query):
    return f"Results for '{query}'"


def fake_delete(filename):
    return f"Deleted {filename}"


guard = Guard(
    Policy.from_file("policies/default.yaml"),
    Budget(0.30),
)

print("1. Allowed action:")
print("  ", guard.run("search", "AI safety", 0.10, fake_search))

print("\n2. Blocked action:")
try:
    guard.run("delete_file", "report.pdf", 0.10, fake_delete)
except PermissionError as e:
    print("   Blocked:", e)

print("\n3. Spending until the budget stops the agent:")
for i in range(5):
    try:
        guard.run("search", f"topic {i}", 0.10, fake_search)
        print(f"   Call {i + 1} ok, remaining: {guard.budget.remaining:.2f}")
    except BudgetExceeded as e:
        print(f"   Call {i + 1} stopped: {e}")
        break

print("\n4. Recorded events:", guard.tracer.count())
print("   Total cost logged:", round(guard.tracer.total_cost(), 2))