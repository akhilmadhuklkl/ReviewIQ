import pytest

from app.token_budget import enforce_input_budget, estimate_tokens


def test_input_budget_preserves_short_diff() -> None:
    result = enforce_input_budget("abcd", 10)
    assert result.text == "abcd"
    assert result.truncated is False
    assert result.estimated_tokens == estimate_tokens("abcd")


def test_input_budget_truncates_large_diff_with_marker() -> None:
    result = enforce_input_budget("x" * 100, 5)
    assert result.truncated is True
    assert "diff truncated" in result.text
    assert result.estimated_tokens <= 5


def test_input_budget_rejects_invalid_budget() -> None:
    with pytest.raises(ValueError):
        enforce_input_budget("diff", 0)
