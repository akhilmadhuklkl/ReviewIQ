from fastapi.testclient import TestClient

from app.main import app


def test_demo_review_returns_credential_free_sample_result() -> None:
    response = TestClient(app).post("/api/v1/demo/review")
    assert response.status_code == 200
    assert response.json()["status"] == "SUCCESS"
    assert response.json()["result"]["findings"][0]["severity"] == "high"
