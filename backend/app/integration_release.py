from dataclasses import dataclass

from .git_provider import provider_capabilities


@dataclass(frozen=True)
class IntegrationRelease:
    decision: str
    supported_providers: tuple[str, ...]
    blockers: tuple[str, ...]
    follow_ups: tuple[str, ...]


def assess_integration_release() -> IntegrationRelease:
    blockers: list[str] = []
    if not provider_capabilities("github").pull_requests:
        blockers.append("GitHub pull-request capability is unavailable")
    return IntegrationRelease(
        decision="go" if not blockers else "no-go",
        supported_providers=("github",),
        blockers=tuple(blockers),
        follow_ups=("Implement provider-specific GitLab and Bitbucket authentication.", "Connect authenticated email and Slack delivery.", "Fetch authoritative diffs for webhook-triggered review tasks."),
    )
