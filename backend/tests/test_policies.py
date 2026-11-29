import pytest

from app.policies import CodingRule, ReviewPolicy, Severity, evaluate_coding_rules


def test_policy_evaluates_custom_rules_and_thresholds() -> None:
    policy = ReviewPolicy("org-1", minimum_reported_severity=Severity.MEDIUM, rules=(CodingRule("no-print", "No print", r"print\(", Severity.LOW, "Use logging."), CodingRule("no-eval", "No eval", r"eval\(", Severity.HIGH, "Use a safe parser.")))
    findings = evaluate_coding_rules("print('x')\neval(input())", policy)
    assert [item["rule_id"] for item in findings] == ["no-eval"]


def test_policy_rejects_invalid_rule_and_threshold_order() -> None:
    with pytest.raises(ValueError):
        ReviewPolicy("org-1", minimum_reported_severity=Severity.HIGH, block_on_severity=Severity.LOW).validate()
    with pytest.raises(ValueError):
        CodingRule("bad", "bad", "[", Severity.LOW, "bad").validate()
