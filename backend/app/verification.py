from dataclasses import dataclass

from .specialists import SpecialistFinding


@dataclass(frozen=True)
class VerificationResult:
    finding: SpecialistFinding
    verified: bool
    confidence: float
    reason: str


def verify_finding(finding: SpecialistFinding) -> VerificationResult:
    evidence = finding.evidence.strip()
    complete = bool(evidence and finding.description.strip() and finding.recommendation.strip())
    requires_verification = finding.severity.lower() in {"high", "critical"}
    if requires_verification and not complete:
        return VerificationResult(finding, False, 0.0, "High-severity findings must include evidence, a description, and a recommendation.")
    if requires_verification:
        return VerificationResult(finding, True, 0.9, "High-severity finding has the required evidence and remediation context.")
    return VerificationResult(finding, complete, 0.75 if complete else 0.0, "Finding contains the available verification context." if complete else "Finding is missing verification context.")


def verify_findings(findings: list[SpecialistFinding]) -> list[VerificationResult]:
    return [verify_finding(finding) for finding in findings]
