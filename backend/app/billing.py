from dataclasses import dataclass
from enum import StrEnum


class Plan(StrEnum):
    FREE = "free"
    TEAM = "team"
    ENTERPRISE = "enterprise"


@dataclass(frozen=True)
class PlanEntitlement:
    plan: Plan
    monthly_reviews: int
    monthly_tokens: int
    monthly_cost_usd: float
    team_members: int


ENTITLEMENTS = {
    Plan.FREE: PlanEntitlement(Plan.FREE, 25, 250_000, 5.0, 1),
    Plan.TEAM: PlanEntitlement(Plan.TEAM, 1_000, 10_000_000, 250.0, 25),
    Plan.ENTERPRISE: PlanEntitlement(Plan.ENTERPRISE, 100_000, 1_000_000_000, 10_000.0, 10_000),
}


@dataclass(frozen=True)
class UsageMeter:
    reviews: int = 0
    tokens: int = 0
    cost_usd: float = 0.0

    def add(self, *, reviews: int = 0, tokens: int = 0, cost_usd: float = 0.0) -> "UsageMeter":
        if min(reviews, tokens, cost_usd) < 0:
            raise ValueError("usage increments cannot be negative")
        return UsageMeter(self.reviews + reviews, self.tokens + tokens, round(self.cost_usd + cost_usd, 8))


@dataclass(frozen=True)
class UsageDecision:
    allowed: bool
    exceeded: tuple[str, ...]


def check_entitlement(plan: Plan, usage: UsageMeter) -> UsageDecision:
    entitlement = ENTITLEMENTS[plan]
    exceeded = tuple(name for name, value, limit in (("reviews", usage.reviews, entitlement.monthly_reviews), ("tokens", usage.tokens, entitlement.monthly_tokens), ("cost_usd", usage.cost_usd, entitlement.monthly_cost_usd)) if value > limit)
    return UsageDecision(not exceeded, exceeded)


def invoice_summary(plan: Plan, usage: UsageMeter) -> dict[str, object]:
    decision = check_entitlement(plan, usage)
    return {"plan": plan.value, "usage": usage.__dict__, "within_entitlement": decision.allowed, "exceeded": list(decision.exceeded)}
