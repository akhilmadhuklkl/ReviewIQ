from dataclasses import dataclass
import re


@dataclass(frozen=True)
class SpecialistFinding:
    category: str
    severity: str
    title: str
    description: str
    evidence: str
    recommendation: str


def security_agent(diff: str) -> list[SpecialistFinding]:
    findings: list[SpecialistFinding] = []
    if re.search(r"(?:api[_-]?key|secret|password|token)\s*=\s*['\"][^'\"]+", diff, re.IGNORECASE):
        findings.append(SpecialistFinding("security", "high", "Potential hardcoded secret", "The diff appears to add a credential-like value directly in source code.", "credential-like assignment", "Move the value to a secret manager or environment variable and rotate it if exposed."))
    if re.search(r"verify=False|http://", diff, re.IGNORECASE):
        findings.append(SpecialistFinding("security", "medium", "Insecure transport or verification", "The diff may disable certificate verification or use unencrypted HTTP.", "verify=False or http://", "Use HTTPS and keep certificate verification enabled."))
    return findings


def quality_agent(diff: str) -> list[SpecialistFinding]:
    findings: list[SpecialistFinding] = []
    if "TODO" in diff or "FIXME" in diff:
        findings.append(SpecialistFinding("quality", "low", "Unresolved implementation marker", "The change includes a TODO or FIXME marker that may represent unfinished work.", "TODO/FIXME marker", "Resolve the marker or create a tracked follow-up issue."))
    if re.search(r"except\s*:\s*$|except\s+Exception\s*:", diff, re.MULTILINE):
        findings.append(SpecialistFinding("quality", "medium", "Broad exception handling", "The diff catches errors too broadly, which can hide programming failures.", "broad exception handler", "Catch the expected exception types and preserve useful context in logs."))
    return findings


def coverage_agent(diff: str) -> list[SpecialistFinding]:
    changed_code = any(line.startswith("+") and not line.startswith("+++") for line in diff.splitlines())
    has_test_change = bool(re.search(r"(?:test_|_test\.|tests?/)", diff, re.IGNORECASE))
    if changed_code and not has_test_change:
        return [SpecialistFinding("testing", "medium", "No test change detected", "The diff changes implementation code without an accompanying test change.", "implementation lines without test paths", "Add or update focused tests for the changed behavior.")]
    return []


def run_specialists(diff: str) -> list[SpecialistFinding]:
    return [finding for agent in (security_agent, quality_agent, coverage_agent) for finding in agent(diff)]
