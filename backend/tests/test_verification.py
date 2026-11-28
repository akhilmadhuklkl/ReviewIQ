from app.specialists import SpecialistFinding
from app.verification import verify_finding, verify_findings


def test_verifier_accepts_complete_high_severity_finding() -> None:
    finding = SpecialistFinding("security", "high", "Secret", "Credential may be exposed.", "API_KEY assignment", "Rotate and externalize the secret.")
    result = verify_finding(finding)
    assert result.verified is True
    assert result.confidence == 0.9


def test_verifier_rejects_incomplete_high_severity_finding() -> None:
    finding = SpecialistFinding("security", "critical", "Secret", "", "", "")
    result = verify_finding(finding)
    assert result.verified is False
    assert result.confidence == 0.0


def test_verifier_handles_multiple_findings() -> None:
    findings = [SpecialistFinding("quality", "low", "TODO", "Marker found.", "TODO", "Resolve it.")]
    results = verify_findings(findings)
    assert len(results) == 1
    assert results[0].verified is True
