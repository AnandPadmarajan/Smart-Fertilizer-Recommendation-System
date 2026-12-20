from fastapi.testclient import TestClient

from api.app import app

client = TestClient(app)


# ----------------------------------
# TEST 1: Health Check
# ----------------------------------

def test_health():

    response = client.get("/health")

    assert response.status_code == 200

    assert response.json() == {
        "status": "ok"
    }


# ----------------------------------
# TEST 2: Fertilizer Recommendation
# ----------------------------------

def test_recommendation():

    payload = {
        "crop": "wheat",
        "soil_N": 50,
        "soil_P": 2.0,
        "soil_K": 5.0,
        "soil_Mg": 3.0,
        "rain_mm": 25
    }

    response = client.post(
        "/recommend",
        json=payload
    )

    assert response.status_code == 200

    data = response.json()

    assert "soil_classes" in data

    assert "nutrient_deficit" in data

    assert "fertilizer_plan" in data

    assert "weather_message" in data

    assert "P" in data["soil_classes"]
    assert "K" in data["soil_classes"]
    assert "Mg" in data["soil_classes"]

    assert "Urea_kg" in data["fertilizer_plan"]
    assert "DAP_kg" in data["fertilizer_plan"]
    assert "MOP_kg" in data["fertilizer_plan"]


# ----------------------------------
# TEST 3: Missing Input Validation
# ----------------------------------

def test_missing_input():

    payload = {
        "crop": "wheat",
        "soil_N": 50
    }

    response = client.post(
        "/recommend",
        json=payload
    )

    assert response.status_code == 422