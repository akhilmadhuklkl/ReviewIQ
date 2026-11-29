from app.git_provider import provider_capabilities
from app.integrations.github_provider import GitHubProvider


def test_provider_capability_map_is_explicit() -> None:
    assert provider_capabilities("github").comment_publishing is True
    assert provider_capabilities("gitlab").comment_publishing is False
    assert provider_capabilities("unknown").pull_requests is False


def test_github_provider_exposes_neutral_contract() -> None:
    provider = GitHubProvider()
    assert provider.name == "github"
    assert provider.capabilities.diffs is True
    assert callable(provider.list_repositories)
