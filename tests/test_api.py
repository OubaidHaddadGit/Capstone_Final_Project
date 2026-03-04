# tests/test_api.py
import pytest
import warnings
from fastapi.testclient import TestClient
from src.api import app  # Fichier api.py

# Ignorer les warnings spécifiques sklearn et httpx
warnings.filterwarnings("ignore", category=UserWarning)          # warnings sklearn
warnings.filterwarnings("ignore", category=DeprecationWarning)   # warnings httpx

client = TestClient(app)

def test_predict_api_single_country():
    """
    Test POST /predict pour un pays spécifique, isolé
    """
    data = {
        "country": "Tunisia",
        "feature1": 10.0,
        "feature2": 100.0
    }
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", UserWarning)  # Ignore warnings sklearn
        response = client.post("/predict", json=data)
    assert response.status_code == 200
    json_data = response.json()
    assert "prediction" in json_data
    assert isinstance(json_data["prediction"], list)

def test_predict_api_all_countries():
    """
    Test POST /predict pour tous les pays combinés, isolé
    """
    data = {
        "country": "all",
        "feature1": 10.0,
        "feature2": 100.0
    }
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", UserWarning)  # Ignore warnings sklearn
        response = client.post("/predict", json=data)
    assert response.status_code == 200
    json_data = response.json()
    assert "prediction" in json_data
    assert isinstance(json_data["prediction"], list)