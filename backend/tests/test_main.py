import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

os.environ["DATABASE_URL"] = "sqlite:///./test.db"

import pytest
from fastapi.testclient import TestClient

from main import app

client = TestClient(app)
# Ensure startup event (table creation + seed data) runs before tests execute.
with TestClient(app) as _startup_client:
    pass


def test_health_check():
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_root():
    response = client.get("/")
    assert response.status_code == 200


def test_search_flights():
    response = client.get("/api/flights")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_search_hotels():
    response = client.get("/api/hotels")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_register_and_login():
    email = "pytestuser@example.com"
    register_resp = client.post("/api/auth/register", json={
        "email": email,
        "full_name": "Pytest User",
        "password": "testpass123",
    })
    assert register_resp.status_code in (201, 400)  # 400 if already exists from a previous run

    login_resp = client.post("/api/auth/login", json={
        "email": email,
        "password": "testpass123",
    })
    assert login_resp.status_code == 200
    assert "access_token" in login_resp.json()
    return login_resp.json()["access_token"]


def test_book_flight_requires_auth():
    response = client.post("/api/bookings/flights", json={"flight_id": 1, "passengers": 1})
    assert response.status_code == 401


def test_full_booking_flow():
    email = "flowuser@example.com"
    client.post("/api/auth/register", json={
        "email": email, "full_name": "Flow User", "password": "testpass123",
    })
    login_resp = client.post("/api/auth/login", json={"email": email, "password": "testpass123"})
    token = login_resp.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    flights = client.get("/api/flights").json()
    assert len(flights) > 0
    flight_id = flights[0]["id"]

    booking_resp = client.post(
        "/api/bookings/flights",
        json={"flight_id": flight_id, "passengers": 1},
        headers=headers,
    )
    assert booking_resp.status_code == 201
    booking_id = booking_resp.json()["id"]

    my_bookings_resp = client.get("/api/bookings/me", headers=headers)
    assert my_bookings_resp.status_code == 200
    assert len(my_bookings_resp.json()) >= 1

    cancel_resp = client.post(f"/api/bookings/{booking_id}/cancel", headers=headers)
    assert cancel_resp.status_code == 200
    assert cancel_resp.json()["status"] == "cancelled"


@pytest.fixture(autouse=True, scope="session")
def cleanup():
    yield
    if os.path.exists("test.db"):
        os.remove("test.db")
