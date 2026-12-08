import pytest
from agentguard.budget import Budget, BudgetExceeded
from agentguard.guard import Guard
from agentguard.policy import Policy


def make_guard(limit=1.0):
    return Guard(Policy(blocked_actions=["delete_file"]), Budget(limit))


def test_allowed_action_runs():
    g = make_guard()
    assert g.run("search", "hi", 0.1, lambda x: "hello " + x) == "hello hi"


def test_blocked_action_is_refused():
    g = make_guard()
    with pytest.raises(PermissionError):
        g.run("delete_file", "report.pdf", 0.1, lambda x: "deleted")


def test_blocked_action_does_not_spend_budget():
    g = make_guard()
    with pytest.raises(PermissionError):
        g.run("delete_file", "report.pdf", 0.5, lambda x: "deleted")
    assert g.budget.remaining == pytest.approx(1.0)


def test_over_budget_call_is_stopped():
    g = make_guard(limit=0.2)
    with pytest.raises(BudgetExceeded):
        g.run("search", "hi", 0.5, lambda x: "hello")


def test_successful_call_is_recorded():
    g = make_guard()
    g.run("search", "hi", 0.1, lambda x: "hello")
    assert g.tracer.count() == 1