"""API tests using fastapi.TestClient (requires web + dev extras)."""

import pytest
from fastapi.testclient import TestClient

from hello_github.api.app import create_app

client = TestClient(create_app())


def test_health() -> None:
    resp = client.get("/api/health")
    assert resp.status_code == 200
    data = resp.json()
    assert data["status"] == "ok"
    assert "version" in data


def test_greet_get_default() -> None:
    resp = client.get("/api/greet")
    assert resp.status_code == 200
    assert resp.json()["message"] == "Hello, World!"


def test_greet_get_custom() -> None:
    resp = client.get("/api/greet", params={"name": "Alice"})
    assert resp.status_code == 200
    assert resp.json() == {"message": "Hello, Alice!", "name": "Alice"}


def test_greet_get_empty_name() -> None:
    resp = client.get("/api/greet", params={"name": "   "})
    assert resp.status_code == 400


def test_greet_post() -> None:
    resp = client.post("/api/greet", json={"name": "Bob"})
    assert resp.status_code == 200
    assert resp.json() == {"message": "Hello, Bob!", "name": "Bob"}


def test_greet_post_rejects_empty() -> None:
    resp = client.post("/api/greet", json={"name": ""})
    assert resp.status_code == 422  # Pydantic min_length validation


def test_index_page() -> None:
    resp = client.get("/")
    assert resp.status_code == 200
    assert "Hello GitHub" in resp.text


def test_openapi_docs() -> None:
    resp = client.get("/docs")
    assert resp.status_code == 200
