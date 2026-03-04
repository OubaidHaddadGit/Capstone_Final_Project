# src/EDA_visualization.py
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def load_data(file_path="data/train_data.csv"):
    """Charge le dataset et affiche un aperçu."""
    try:
        df = pd.read_csv(file_path, low_memory=False)
        print("Données chargées avec succès.")
        print("Aperçu des 5 premières lignes :")
        print(df.head())
        return df
    except FileNotFoundError:
        print(f"Le fichier {file_path} n'existe pas.")
        return None

def plot_country_distribution(df):
    """Nombre d'observations par pays"""
    country_counts = df['country'].value_counts()
    plt.figure(figsize=(12, 6))
    sns.barplot(
        x=country_counts.index,
        y=country_counts.values,
        palette=sns.color_palette('viridis', len(country_counts))
    )
    plt.ylabel("Nombre d'observations")
    plt.xlabel("Pays")
    plt.title("Distribution des observations par pays")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

def plot_avg_price_per_country(df):
    """Prix moyen par pays"""
    avg_price_country = df.groupby('country')['price'].mean().sort_values(ascending=False)
    plt.figure(figsize=(12, 6))
    sns.barplot(
        x=avg_price_country.index,
        y=avg_price_country.values,
        palette=sns.color_palette('magma', len(avg_price_country))
    )
    plt.ylabel("Prix moyen")
    plt.xlabel("Pays")
    plt.title("Prix moyen par pays")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

def plot_streams_per_country(df):
    """Nombre total de streams par pays"""
    streams_per_country = df.groupby('country')['stream_id'].count().sort_values(ascending=False)
    plt.figure(figsize=(12, 6))
    sns.barplot(
        x=streams_per_country.index,
        y=streams_per_country.values,
        palette=sns.color_palette('cividis', len(streams_per_country))
    )
    plt.ylabel("Nombre de streams")
    plt.xlabel("Pays")
    plt.title("Total des streams par pays")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    df = load_data()
    if df is not None:
        plot_country_distribution(df)
        plot_avg_price_per_country(df)
        plot_streams_per_country(df)
        print("Visualisations terminées.")