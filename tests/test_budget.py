import pytest
from agentguard.budget import Budget, BudgetExceeded


def test_remaining_after_one_cost():
    b = Budget(1.0)
    b.add_cost(0.4)
    assert b.remaining == pytest.approx(0.6)


def test_exceeding_limit_raises():
    b = Budget(1.0)
    b.add_cost(0.9)
    with pytest.raises(BudgetExceeded):
        b.add_cost(0.2)


def test_exact_limit_is_allowed():
    b = Budget(1.0)
    b.add_cost(1.0)
    assert b.remaining == pytest.approx(0.0)


def test_negative_cost_rejected():
    b = Budget(1.0)
    with pytest.raises(ValueError):
        b.add_cost(-0.5)


def test_zero_limit_rejected():
    with pytest.raises(ValueError):
        Budget(0)

def test_repeated_small_costs_do_not_trigger_false_overspend():
    b = Budget(0.3)
    b.add_cost(0.1)
    b.add_cost(0.1)
    b.add_cost(0.1)
    assert b.remaining == pytest.approx(0.0)