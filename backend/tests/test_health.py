from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_health() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_readiness_reports_dependency_state(monkeypatch) -> None:
    class FakeConnection:
        def __enter__(self): return self
        def __exit__(self, *args): return None
        def execute(self, statement): return None

    class FakeEngine:
        def connect(self): return FakeConnection()

    class FakeRedis:
        def ping(self): return True

    monkeypatch.setattr("app.main.engine", FakeEngine())
    monkeypatch.setattr("app.main.Redis.from_url", lambda *args, **kwargs: FakeRedis())
    response = client.get("/ready")
    assert response.status_code == 200
    assert response.json() == {"status": "ready", "checks": {"database": "ok", "redis": "ok"}}

