"""Tests for the health-check endpoint."""

from fastapi.testclient import TestClient

from barshield.app import create_app


def test_health_check_returns_ok_status() -> None:
    """Health endpoint should return an OK status payload."""

    app = create_app()
    client = TestClient(app)

    response = client.get("/health/")

    assert response.status_code == 200
    assert response.json() == {
        "status": "ok",
        "message": "Bar Shield backend is healthy",
    }
