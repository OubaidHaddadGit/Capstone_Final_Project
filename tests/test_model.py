import warnings
import pandas as pd
import tempfile
import logging
import os
from src.model import train_model, predict

# Ignorer le warning R² pour petits datasets
warnings.filterwarnings("ignore", category=UserWarning)

def test_train_predict_isolated():
    df = pd.DataFrame({
        "price": [10, 20, 30, 15, 25, 18, 22],
        "times_viewed": [1, 2, 3, 2, 3, 1, 2],
        "total_price": [12, 25, 35, 18, 28, 15, 24]
    })

    # Créer un dossier temporaire
    with tempfile.TemporaryDirectory() as tmp_dir:
        tmp_model_path = os.path.join(tmp_dir, "model.joblib")

        # Changer temporairement MODEL_PATH
        from src import model as model_module
        original_path = model_module.MODEL_PATH
        model_module.MODEL_PATH = tmp_model_path

        # Désactiver le logger pour les tests
        logger = logging.getLogger()
        logger.disabled = True

        # Entraîner et tester
        model = train_model(df)
        X = df[['price', 'times_viewed']]
        y_pred = predict(model, X)

        assert len(y_pred) == len(df)
        assert all(isinstance(p, float) for p in y_pred)

        # Restaurer le path original
        model_module.MODEL_PATH = original_path
        logger.disabled = False