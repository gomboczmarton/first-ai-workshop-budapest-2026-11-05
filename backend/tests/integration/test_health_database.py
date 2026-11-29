"""Integration test against a real PostgreSQL.

Testcontainers starts one in Docker. TEST_DATABASE_URL points it at an existing
PostgreSQL instead (for example in CI).
"""

import os
from collections.abc import Iterator

import pytest
from fastapi.testclient import TestClient


@pytest.fixture(scope="module")
def database_url() -> Iterator[str]:
    if url := os.environ.get("TEST_DATABASE_URL"):
        yield url
        return
    from testcontainers.postgres import PostgresContainer

    with PostgresContainer("postgres:17", driver="psycopg") as postgres:
        yield postgres.get_connection_url()


def test_health_reports_the_database_up(database_url: str, monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setenv("DATABASE_URL", database_url)
    from app.main import create_app

    with TestClient(create_app()) as client:  # runs the migrations on start
        response = client.get("/api/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok", "database": "up"}
