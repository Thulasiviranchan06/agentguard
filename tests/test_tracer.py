import pytest
from agentguard.tracer import Tracer


def test_record_adds_event():
    t = Tracer()
    t.record("search", "hi", "hello", 0.02)
    assert t.count() == 1


def test_total_cost_sums_all_events():
    t = Tracer()
    t.record("search", "a", "b", 0.02)
    t.record("summarize", "c", "d", 0.03)
    assert t.total_cost() == pytest.approx(0.05)


def test_event_stores_details():
    t = Tracer()
    t.record("search", "hi", "hello", 0.02)
    event = t.events[0]
    assert event["action"] == "search"
    assert event["input"] == "hi"
    assert event["output"] == "hello"
    assert event["cost"] == 0.02


def test_empty_tracer_has_zero_cost():
    t = Tracer()
    assert t.count() == 0
    assert t.total_cost() == 0