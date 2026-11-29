from types import SimpleNamespace

from app.cost_controls import CostQuota, evaluate_cost_controls
from app.telemetry import summarize_metrics


def test_cost_controls_allow_usage_below_all_quotas() -> None:
    summary = summarize_metrics([SimpleNamespace(failure=False, input_tokens=10, output_tokens=5, estimated_cost_usd=0.01, latency_ms=1, finding_count=0)])
    status = evaluate_cost_controls(summary, CostQuota(max_reviews=2, max_tokens=20, max_cost_usd=0.02))
    assert status.allowed is True
    assert status.alerts == ()


def test_cost_controls_report_each_reached_quota() -> None:
    summary = summarize_metrics([SimpleNamespace(failure=False, input_tokens=10, output_tokens=5, estimated_cost_usd=0.01, latency_ms=1, finding_count=0)])
    status = evaluate_cost_controls(summary, CostQuota(max_reviews=1, max_tokens=15, max_cost_usd=0.01))
    assert status.allowed is False
    assert status.alerts == ("review quota reached", "token quota reached", "spend quota reached")
