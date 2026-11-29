import pytest

from app.ai_provider import AIProviderSpec, choose_route


def test_ai_route_prefers_requested_provider_when_enabled() -> None:
    route = choose_route([AIProviderSpec("gemini", ("flash",), 0.5), AIProviderSpec("local", ("model",), 0.0)], preferred_provider="gemini", estimated_tokens=1000)
    assert (route.provider, route.model) == ("gemini", "flash")


def test_ai_route_falls_back_to_lowest_cost_and_enforces_budget() -> None:
    route = choose_route([AIProviderSpec("expensive", ("x",), 10), AIProviderSpec("cheap", ("y",), 1)], estimated_tokens=1000)
    assert route.provider == "cheap"
    with pytest.raises(ValueError):
        choose_route([AIProviderSpec("expensive", ("x",), 10)], estimated_tokens=1_000_000, max_cost_usd=1)
