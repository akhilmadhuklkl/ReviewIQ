from ..git_provider import ProviderCapabilities
from . import github


class GitHubProvider:
    name = "github"
    capabilities = ProviderCapabilities(True, True, True, True)

    async def list_repositories(self, access_token: str, page: int = 1, per_page: int = 30) -> list[dict]:
        return await github.list_repositories(access_token, page, per_page)

    async def list_pull_requests(self, access_token: str, owner: str, repo: str, page: int = 1, per_page: int = 30) -> list[dict]:
        return await github.list_pull_requests(access_token, owner, repo, page, per_page)

    async def get_pull_request_files(self, access_token: str, owner: str, repo: str, number: int) -> list[dict]:
        return await github.get_pull_request_files(access_token, owner, repo, number)
