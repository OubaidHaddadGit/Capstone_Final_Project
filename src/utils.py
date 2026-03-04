import pandas as pd

def load_data(path):
    """
    Charge le CSV des données.
    """
    df = pd.read_csv(path, low_memory=False)
    return df

def preprocess(df):
    """
    Prépare les features pour l'entraînement.
    """
    # garder seulement les lignes où total_price n'est pas NaN
    df = df.dropna(subset=['total_price'])
    
    # features simples
    X = df[['price', 'times_viewed']]
    y = df['total_price']
    
    # remplacer les NaN dans les features par 0
    X = X.fillna(0)
    
    return X, y