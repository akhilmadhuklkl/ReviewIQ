from dataclasses import dataclass
from typing import Protocol


@dataclass(frozen=True)
class AIProviderSpec:
    name: str
    models: tuple[str, ...]
    cost_per_million_tokens: float
    enabled: bool = True


class AIProvider(Protocol):
    name: str

    async def generate(self, prompt: str, model: str, max_output_tokens: int) -> str: ...


@dataclass(frozen=True)
class AIRoute:
    provider: str
    model: str
    estimated_cost_usd: float


def choose_route(specs: list[AIProviderSpec], *, preferred_provider: str | None = None, estimated_tokens: int = 0, max_cost_usd: float | None = None) -> AIRoute:
    candidates = [spec for spec in specs if spec.enabled and spec.models and (not preferred_provider or spec.name == preferred_provider)]
    if not candidates and preferred_provider:
        candidates = [spec for spec in specs if spec.enabled and spec.models]
    if not candidates:
        raise ValueError("No enabled AI provider route is available")
    candidates.sort(key=lambda spec: spec.cost_per_million_tokens)
    spec = candidates[0]
    cost = estimated_tokens / 1_000_000 * spec.cost_per_million_tokens
    if max_cost_usd is not None and cost > max_cost_usd:
        raise ValueError("AI route exceeds the configured cost budget")
    return AIRoute(spec.name, spec.models[0], round(cost, 8))
