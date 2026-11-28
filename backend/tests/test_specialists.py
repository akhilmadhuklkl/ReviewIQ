from app.specialists import coverage_agent, quality_agent, run_specialists, security_agent


def test_security_agent_detects_hardcoded_secret() -> None:
    findings = security_agent("+API_KEY = 'secret-value'")
    assert findings[0].severity == "high"


def test_quality_agent_detects_broad_exception() -> None:
    findings = quality_agent("+except Exception:\n+    pass")
    assert findings[0].category == "quality"


def test_test_agent_flags_code_without_tests() -> None:
    findings = coverage_agent("+def calculate_total(value):\n+    return value * 2")
    assert findings[0].category == "testing"


def test_specialists_can_be_aggregated() -> None:
    findings = run_specialists("+password = 'unsafe'\n+TODO: validate input")
    assert {finding.category for finding in findings} == {"security", "quality", "testing"}
