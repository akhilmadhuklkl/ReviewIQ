from fastapi.testclient import TestClient

from app.main import app
from app import review_api


client = TestClient(app)


def test_review_request_accepts_frontend_repository_field(monkeypatch) -> None:
    class FakeTask:
        id = "test-task"

    monkeypatch.setattr("app.review_api.run_review.apply_async", lambda *args, **kwargs: FakeTask())
    response = client.post("/api/v1/reviews", json={"repository": "acme/demo", "pull_request_number": 7, "diff": "diff"})
    assert response.status_code == 202
    assert response.json()["repository"] == "acme/demo"


def test_start_review_queues_task(monkeypatch) -> None:
    class FakeTask:
        id = "test-task"

    monkeypatch.setattr(review_api.run_review, "apply_async", lambda *args, **kwargs: FakeTask())
    response = client.post("/api/v1/reviews", json={"repository": "owner/repo", "pull_request_number": 1})
    assert response.status_code == 202
    assert response.json()["task_id"] == "test-task"

