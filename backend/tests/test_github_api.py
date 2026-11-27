from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_repository_access_requires_authentication() -> None:
    response = client.get("/api/v1/github/repositories")
    assert response.status_code == 401


def test_pull_request_diff_requires_authentication() -> None:
    response = client.get("/api/v1/github/repositories/acme/demo/pull-requests/7/diff")
    assert response.status_code == 401


def test_pull_request_diff_assembles_file_patches(monkeypatch) -> None:
    async def fake_files(*args, **kwargs):
        return [
            {"filename": "src/app.py", "patch": "@@ -1 +1 @@\n-old\n+new"},
            {"filename": "README.md"},
        ]

    monkeypatch.setattr("app.github_api.get_pull_request_files", fake_files)
    response = client.get(
        "/api/v1/github/repositories/acme/demo/pull-requests/7/diff",
        cookies={"reviewiq_github_token": "test-token"},
    )

    assert response.status_code == 200
    assert response.json() == {
        "repository": "acme/demo",
        "pull_request_number": 7,
        "files": 2,
        "diff": "diff --git a/src/app.py b/src/app.py\n@@ -1 +1 @@\n-old\n+new",
    }

