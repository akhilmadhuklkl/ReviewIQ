from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_repository_access_requires_authentication() -> None:
    response = client.get("/api/v1/github/repositories")
    assert response.status_code == 401

