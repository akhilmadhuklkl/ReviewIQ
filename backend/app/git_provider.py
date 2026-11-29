from dataclasses import dataclass
from typing import Protocol


@dataclass(frozen=True)
class ProviderCapabilities:
    pull_requests: bool
    diffs: bool
    repository_context: bool
    comment_publishing: bool


class GitProvider(Protocol):
    name: str
    capabilities: ProviderCapabilities

    async def list_repositories(self, access_token: str, page: int = 1, per_page: int = 30) -> list[dict]: ...

    async def list_pull_requests(self, access_token: str, owner: str, repo: str, page: int = 1, per_page: int = 30) -> list[dict]: ...

    async def get_pull_request_files(self, access_token: str, owner: str, repo: str, number: int) -> list[dict]: ...


PROVIDER_CAPABILITIES = {
    "github": ProviderCapabilities(True, True, True, True),
    "gitlab": ProviderCapabilities(True, True, True, False),
    "bitbucket": ProviderCapabilities(True, True, True, False),
}


def provider_capabilities(provider: str) -> ProviderCapabilities:
    return PROVIDER_CAPABILITIES.get(provider.lower(), ProviderCapabilities(False, False, False, False))
