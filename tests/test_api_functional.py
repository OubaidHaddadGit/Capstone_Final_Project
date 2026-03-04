# tests/test_api_functional.py
import warnings

# Ignorer les warnings httpx de dépréciation
warnings.filterwarnings(
    "ignore",
    category=DeprecationWarning,
    message=".*The 'app' shortcut is now deprecated.*"
)

# Ignorer les warnings sklearn pour les noms de colonnes invalides
warnings.filterwarnings(
    "ignore",
    category=UserWarning,
    message=".*X does not have valid feature names.*"
)

import pytest
from fastapi.testclient import TestClient
from src.api import app

client = TestClient(app)

def test_prediction_single_country():
    data = {"country": "Tunisia", "feature1": 10.0, "feature2": 100.0}
    response = client.post("/predict", json=data)
    assert response.status_code == 200
    json_data = response.json()
    assert "prediction" in json_data
    assert isinstance(json_data["prediction"], list)
    assert len(json_data["prediction"]) > 0

def test_prediction_all_countries():
    data = {"country": "all", "feature1": 10.0, "feature2": 100.0}
    response = client.post("/predict", json=data)
    assert response.status_code == 200
    json_data = response.json()
    assert "prediction" in json_data
    assert isinstance(json_data["prediction"], list)
    assert len(json_data["prediction"]) > 0