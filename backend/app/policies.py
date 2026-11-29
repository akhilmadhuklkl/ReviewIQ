from dataclasses import dataclass
from enum import StrEnum
import re


class Severity(StrEnum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


SEVERITY_RANK = {Severity.LOW: 1, Severity.MEDIUM: 2, Severity.HIGH: 3, Severity.CRITICAL: 4}


@dataclass(frozen=True)
class CodingRule:
    rule_id: str
    name: str
    pattern: str
    severity: Severity
    message: str

    def validate(self) -> None:
        if not self.rule_id.strip() or not self.name.strip() or not self.message.strip():
            raise ValueError("rule_id, name, and message are required")
        try:
            re.compile(self.pattern)
        except re.error as exc:
            raise ValueError(f"invalid coding rule pattern: {exc}") from exc


@dataclass(frozen=True)
class ReviewPolicy:
    organization_id: str
    minimum_reported_severity: Severity = Severity.LOW
    block_on_severity: Severity = Severity.CRITICAL
    rules: tuple[CodingRule, ...] = ()

    def validate(self) -> None:
        if not self.organization_id.strip():
            raise ValueError("organization_id is required")
        if SEVERITY_RANK[self.block_on_severity] < SEVERITY_RANK[self.minimum_reported_severity]:
            raise ValueError("block_on_severity cannot be below minimum_reported_severity")
        for rule in self.rules:
            rule.validate()


def evaluate_coding_rules(diff: str, policy: ReviewPolicy) -> list[dict[str, str]]:
    policy.validate()
    findings: list[dict[str, str]] = []
    for rule in policy.rules:
        if SEVERITY_RANK[rule.severity] < SEVERITY_RANK[policy.minimum_reported_severity]:
            continue
        if re.search(rule.pattern, diff, flags=re.MULTILINE):
            findings.append({"rule_id": rule.rule_id, "name": rule.name, "severity": rule.severity.value, "message": rule.message})
    return findings
