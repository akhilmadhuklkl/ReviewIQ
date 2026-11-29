from dataclasses import dataclass
from enum import StrEnum


class IncidentSeverity(StrEnum):
    P1 = "p1"
    P2 = "p2"
    P3 = "p3"


@dataclass(frozen=True)
class Incident:
    incident_id: str
    severity: IncidentSeverity
    summary: str
    owner: str
    status: str = "open"


@dataclass(frozen=True)
class SupportTicket:
    ticket_id: str
    repository: str
    summary: str
    severity: IncidentSeverity
    status: str = "new"


ESCALATION_TARGETS = {
    IncidentSeverity.P1: "on-call lead + engineering owner",
    IncidentSeverity.P2: "on-call engineer",
    IncidentSeverity.P3: "support queue",
}


def escalation_target(severity: IncidentSeverity) -> str:
    return ESCALATION_TARGETS[severity]


def close_incident(incident: Incident) -> Incident:
    return Incident(incident.incident_id, incident.severity, incident.summary, incident.owner, "closed")
