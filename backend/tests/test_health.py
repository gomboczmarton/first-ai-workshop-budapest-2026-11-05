from fastapi.testclient import TestClient

from app.main import create_app, database_check


def client_with_database(up: bool) -> TestClient:
    app = create_app(run_migrations=False)
    app.dependency_overrides[database_check] = lambda: lambda: up
    return TestClient(app)


def test_health_is_ok_when_the_database_answers():
    response = client_with_database(up=True).get("/api/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok", "database": "up"}


def test_health_is_503_when_the_database_is_down():
    response = client_with_database(up=False).get("/api/health")

    assert response.status_code == 503
    assert response.json()["database"] == "down"
