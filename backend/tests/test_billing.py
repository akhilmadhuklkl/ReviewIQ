import pytest

from app.billing import Plan, UsageMeter, check_entitlement, invoice_summary


def test_usage_meter_and_plan_entitlement() -> None:
    usage = UsageMeter().add(reviews=2, tokens=100, cost_usd=0.1)
    assert check_entitlement(Plan.FREE, usage).allowed is True
    assert invoice_summary(Plan.FREE, usage)["plan"] == "free"


def test_entitlement_reports_overages() -> None:
    usage = UsageMeter(reviews=26, tokens=250_001, cost_usd=5.01)
    decision = check_entitlement(Plan.FREE, usage)
    assert decision.allowed is False
    assert decision.exceeded == ("reviews", "tokens", "cost_usd")


def test_usage_cannot_decrease() -> None:
    with pytest.raises(ValueError):
        UsageMeter().add(reviews=-1)
