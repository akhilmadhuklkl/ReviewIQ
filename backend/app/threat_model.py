from dataclasses import dataclass
from enum import StrEnum


class ThreatSeverity(StrEnum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


@dataclass(frozen=True)
class Threat:
    threat_id: str
    asset: str
    trust_boundary: str
    abuse_case: str
    severity: ThreatSeverity
    controls: tuple[str, ...]
    residual_risk: str


THREATS = (
    Threat("TM-001", "GitHub access token", "Browser ↔ API", "Steal or replay an OAuth token", ThreatSeverity.HIGH, ("HttpOnly cookie", "short expiry", "least-privilege GitHub app"), "Token theft remains possible if the browser or host is compromised."),
    Threat("TM-002", "OAuth authorization state", "Browser ↔ GitHub", "CSRF login callback with attacker-controlled state", ThreatSeverity.HIGH, ("signed state", "state cookie comparison", "single-use callback cleanup"), "Cookie transport must be Secure in production."),
    Threat("TM-003", "Private repository source", "GitHub ↔ ReviewIQ", "Unauthorized repository or diff access", ThreatSeverity.CRITICAL, ("token-required routes", "repository authorization checks", "retention limits"), "Tenant authorization must be enforced for every persisted lookup."),
    Threat("TM-004", "Repository instructions", "Repository ↔ LLM", "Prompt injection changes review behavior or exfiltrates context", ThreatSeverity.HIGH, ("bounded context", "system instruction", "verification gate", "redaction"), "Model behavior is probabilistic; findings require verification."),
    Threat("TM-005", "Review comments", "ReviewIQ ↔ GitHub", "Publish misleading or malicious automated comments", ThreatSeverity.HIGH, ("approval gate", "finding verification", "least-privilege write permission"), "Human approval remains required for production publishing."),
)


def threat_model_ready(threats: tuple[Threat, ...] = THREATS) -> bool:
    return bool(threats) and all(threat.controls and threat.residual_risk for threat in threats)
