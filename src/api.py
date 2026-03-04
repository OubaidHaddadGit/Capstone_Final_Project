from fastapi import FastAPI
from pydantic import BaseModel
from src.model import load_model, predict

app = FastAPI()

# Schéma pour les données reçues
class PredictRequest(BaseModel):
    country: str
    feature1: float
    feature2: float

# Charger le modèle global (à adapter si tu as plusieurs modèles)
model = load_model()

@app.post("/predict")
def get_prediction(request: PredictRequest):
    """
    Endpoint POST pour obtenir une prédiction.
    """
    X = [[request.feature1, request.feature2]]  # transformer en format attendu
    y_pred = predict(model, X)
    return {"prediction": y_pred.tolist(), "country": request.country}
