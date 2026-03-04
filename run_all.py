from src.utils import load_data
from src.model import train_model
import subprocess

# Charger données
df = load_data("data/train_data.csv")

# Entraîner modèle
train_model(df)

# Lancer tous les tests unitaires
subprocess.run(["pytest", "tests/"])