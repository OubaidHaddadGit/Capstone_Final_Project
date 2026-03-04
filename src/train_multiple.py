# src/train_multiple.py

import logging
from src.ingestion import load_data       # Charger les données
from src.model import train_multiple_models  # Fonction qui gère prétraitement et entraînement

# Config logging
logging.basicConfig(
    filename="train_multiple.log",
    level=logging.INFO,
    format="%(asctime)s %(levelname)s:%(message)s"
)

def main():
    try:
        # 1. Charger les données
        df = load_data()
        logging.info("Données chargées avec succès.")
        print("Données chargées avec succès.")

        # 2. Entraîner et comparer plusieurs modèles (prétraitement inclus)
        results = train_multiple_models(df)
        logging.info("Entraînement terminé. Résultats : %s", results)
        print("Entraînement terminé. Résultats :", results)

    except Exception as e:
        logging.error("Erreur lors de l'entraînement multiple : %s", e)
        print("Erreur lors de l'entraînement multiple :", e)

if __name__ == "__main__":
    main()