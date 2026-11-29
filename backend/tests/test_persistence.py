from app.models import Finding, FindingVerification, ReviewMetric


def test_persistence_models_are_registered_with_expected_tables() -> None:
    assert Finding.__tablename__ == "findings"
    assert FindingVerification.__tablename__ == "finding_verifications"
    assert ReviewMetric.__tablename__ == "review_metrics"


def test_review_metric_has_required_columns() -> None:
    columns = set(ReviewMetric.__table__.columns.keys())
    assert {"review_id", "correlation_id", "latency_ms", "input_tokens", "output_tokens", "estimated_cost_usd", "finding_count", "failure"} <= columns
