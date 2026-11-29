from dataclasses import dataclass


@dataclass(frozen=True)
class GoLiveEvidence:
    staging_signed_off: bool
    monitoring_configured: bool
    support_ready: bool
    rollback_verified: bool


@dataclass(frozen=True)
class GoLiveDecision:
    decision: str
    blockers: tuple[str, ...]
    launch_gates: tuple[str, ...]


def make_go_live_decision(evidence: GoLiveEvidence) -> GoLiveDecision:
    blockers = []
    if not evidence.staging_signed_off:
        blockers.append("staging acceptance sign-off is missing")
    if not evidence.monitoring_configured:
        blockers.append("production monitoring and alert delivery are not configured")
    if not evidence.support_ready:
        blockers.append("on-call and support queue ownership is not confirmed")
    if not evidence.rollback_verified:
        blockers.append("production rollback verification is missing")
    gates = (
        "Attach staging acceptance evidence for representative repositories.",
        "Confirm health/readiness, queue, provider, cost, and error-rate alerts.",
        "Name the on-call owner and support escalation path.",
        "Verify the previous release can be redeployed and data recovery is understood.",
    )
    return GoLiveDecision("go" if not blockers else "no-go", tuple(blockers), gates)
