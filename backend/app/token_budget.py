from dataclasses import dataclass


@dataclass(frozen=True)
class TokenBudgetResult:
    text: str
    estimated_tokens: int
    truncated: bool


def estimate_tokens(text: str) -> int:
    return max(0, len(text) // 4)


def enforce_input_budget(text: str, max_tokens: int) -> TokenBudgetResult:
    if max_tokens < 1:
        raise ValueError("max_tokens must be positive")
    if estimate_tokens(text) <= max_tokens:
        return TokenBudgetResult(text, estimate_tokens(text), False)
    clipped = text[: max_tokens * 4]
    marker = "\n[diff truncated]"
    clipped = clipped[: max(0, max_tokens * 4 - len(marker))] + marker
    return TokenBudgetResult(clipped, estimate_tokens(clipped), True)
