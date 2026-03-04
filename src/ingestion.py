import pandas as pd
import logging

# Config logging
logging.basicConfig(
    filename="ingestion.log",
    level=logging.INFO,
    format="%(asctime)s %(levelname)s:%(message)s"
)

def load_data(file_path="data/train_data.csv"):
    """
    Charge le dataset CSV.
    """
    try:
        df = pd.read_csv(file_path, dtype={"customer_id": str, "stream_id": str}, low_memory=False)
        logging.info(f"Données chargées depuis {file_path}")
        return df
    except FileNotFoundError:
        logging.error(f"Le fichier {file_path} n'existe pas.")
        return None
    except Exception as e:
        logging.error(f"Erreur lors de l'ingestion : {e}")
        return None

def preprocess_data(df):
    """
    Prétraite le DataFrame : sélection des colonnes features et target.
    Retourne X et y.
    """
    if df is None:
        logging.error("Aucune donnée à prétraiter")
        return None, None

    # Exemple : colonnes features et target
    feature_cols = ["feature1", "feature2"]
    target_col = "target"

    # Vérifie que les colonnes existent
    for col in feature_cols + [target_col]:
        if col not in df.columns:
            logging.error(f"La colonne {col} est manquante dans le dataset")
            return None, None

    X = df[feature_cols]
    y = df[target_col]
    logging.info(f"Données prétraitées : {X.shape[0]} lignes, {X.shape[1]} features")
    return X, y

if __name__ == "__main__":
    df = load_data()
    if df is not None:
        print("Aperçu des 5 premières lignes :")
        print(df.head())
        X, y = preprocess_data(df)
        if X is not None and y is not None:
            print("\nFeatures (X) :")
            print(X.head())
            print("\nTarget (y) :")
            print(y.head())