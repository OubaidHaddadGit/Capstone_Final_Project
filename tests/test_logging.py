# tests/test_logging.py
import pytest
import pandas as pd
import logging
import tempfile
import warnings
from sklearn.exceptions import UndefinedMetricWarning
from src.model import train_model

@pytest.mark.filterwarnings("ignore::sklearn.exceptions.UndefinedMetricWarning")
def test_logging_isolated():
    """
    Test de l'entraînement du modèle avec logging isolé,
    en ignorant le warning UndefinedMetricWarning de scikit-learn.
    """
    # Création d'un dataset minimal
    df = pd.DataFrame({
        "price": [10, 20, 30],
        "times_viewed": [1, 2, 3],
        "total_price": [12, 25, 35]
    })

    # Créer un dossier temporaire pour le log
    with tempfile.TemporaryDirectory() as tmp_dir:
        log_file = f"{tmp_dir}/model.log"

        # Configurer le logger pour qu'il écrive dans le fichier temporaire
        logger = logging.getLogger()
        original_handlers = logger.handlers
        logger.handlers = []
        logging.basicConfig(filename=log_file, level=logging.INFO, force=True)

        # Entraîner le modèle
        model = train_model(df)

        # Vérifier que le modèle est bien entraîné et retourne un objet
        assert model is not None

        # Restaurer les handlers originaux
        logger.handlers = original_handlers