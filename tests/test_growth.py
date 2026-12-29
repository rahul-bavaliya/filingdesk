from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_growth_returns_change_and_percent():
    response = client.get("/growth?old=100&new=125")

    assert response.status_code == 200
    assert response.json() == {"change": 25, "percent": 25}


def test_growth_from_zero_is_rejected():
    response = client.get("/growth?old=0&new=125")

    assert response.status_code == 400