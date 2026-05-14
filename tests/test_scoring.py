from evalharness.report import regressions
from evalharness.runner import pass_rate, run
from evalharness.scoring import score


def test_scorers():
    assert score({"scorer": "exact", "expected": "hi"}, " hi ")
    assert score({"scorer": "contains", "expected": "Paris"}, "It is Paris.")
    assert score({"scorer": "regex", "expected": "(?i)^yes"}, "Yes, it is")
    assert score({"scorer": "json_valid"}, '{"a": 1}')
    assert not score({"scorer": "json_valid"}, "not json")


def test_json_valid_unwraps_fence():
    assert score({"scorer": "json_valid"}, '```json\n{"a":1}\n```')


def test_run_and_pass_rate():
    cases = [
        {"id": "1", "prompt": "What is the capital of France?", "scorer": "contains", "expected": "Paris"},
    ]
    results = run(cases, "echo")
    assert pass_rate(results) == 1.0


def test_regressions_detected():
    base = [{"id": "a", "passed": True}, {"id": "b", "passed": True}]
    now = [{"id": "a", "passed": True}, {"id": "b", "passed": False}]
    assert regressions(base, now) == ["b"]
