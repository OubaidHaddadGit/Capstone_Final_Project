# src/model.py

import joblib
import logging
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression
from src.utils import preprocess  # import absolu
from src.performance import evaluate_model  # import absolu

MODEL_PATH = "model.joblib"

# Configuration du logging
logging.basicConfig(
    filename="model.log",
    level=logging.INFO,
    format="%(asctime)s %(levelname)s:%(message)s"
)

def train_model(df):
    """
    Entraîne un RandomForestRegressor et sauvegarde le modèle.
    """
    X, y = preprocess(df)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.25, random_state=42
    )
    
    model = RandomForestRegressor(n_estimators=20, random_state=42)
    model.fit(X_train, y_train)
    
    y_pred = model.predict(X_test)
    evaluate_model(y_test, y_pred, "RandomForest")
    
    joblib.dump(model, MODEL_PATH)
    logging.info(f"Model saved to {MODEL_PATH}")
    return model

def load_model():
    """
    Charge le modèle depuis le fichier joblib.
    """
    return joblib.load(MODEL_PATH)

def predict(model, X):
    """
    Fait des prédictions sur X et log l'opération.
    """
    y_pred = model.predict(X)
    logging.info(f"Prediction made for {len(X)} samples")
    return y_pred

def train_multiple_models(df):
    """
    Compare RandomForest et LinearRegression.
    Retourne un dictionnaire avec les résultats d'évaluation.
    """
    X, y = preprocess(df)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.25, random_state=42
    )

    models = {
        "RandomForest": RandomForestRegressor(n_estimators=20, random_state=42),
        "LinearRegression": LinearRegression()
    }

    results = {}
    for name, model in models.items():
        model.fit(X_train, y_train)
        y_pred = model.predict(X_test)
        results[name] = evaluate_model(y_test, y_pred, name)

    return results