from app.launch_operations import Incident, IncidentSeverity, close_incident, escalation_target


def test_incident_escalation_targets_follow_severity() -> None:
    assert "lead" in escalation_target(IncidentSeverity.P1)
    assert "support" in escalation_target(IncidentSeverity.P3)


def test_incident_can_be_closed_with_audit_identity() -> None:
    incident = Incident("INC-1", IncidentSeverity.P2, "Worker unavailable", "on-call")
    assert close_incident(incident).status == "closed"
