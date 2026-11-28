import pytest
from fastapi.testclient import TestClient
from app.main import app


@pytest.fixture
def client():
    with TestClient(app) as test_client:
        yield test_client


def test_health(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {
        "status": "ok",
        "model_loaded": True,
    }


def test_prediction(client):
    payload = {
        "students_on_campus": 850,
        "menu_price_rs": 60,
        "temp_c": 28.5,
        "exam_days_left": 10,
        "special_dishes": "no",
        "queue_minutes_yesterday": 20,
        "day_type": "weekday",
        "block": "A-Block",
    }

    response = client.post("/predict", json=payload)

    assert response.status_code == 200
    prediction = response.json()["predicted_plates_sold"]
    assert isinstance(prediction, int)
    assert prediction >= 0


def test_invalid_menu_price(client):
    payload = {
        "students_on_campus": 850,
        "menu_price_rs": 250,
        "temp_c": 28.5,
        "exam_days_left": 10,
        "special_dishes": "no",
        "queue_minutes_yesterday": 20,
        "day_type": "weekday",
        "block": "A-Block",
    }

    response = client.post("/predict", json=payload)

    assert response.status_code == 422
