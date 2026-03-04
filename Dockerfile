# Dockerfile pour le projet Capstone complet

# 1️⃣ Image de base
FROM python:3.12-slim

# 2️⃣ Définir le répertoire de travail
WORKDIR /app

# 3️⃣ Copier et installer les dépendances
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 4️⃣ Copier tout le projet
COPY src/ src/
COPY tests/ tests/
COPY model.joblib .

# 5️⃣ Exposer le port de l'API
EXPOSE 8000

# 6️⃣ Commande par défaut pour lancer l'API
CMD ["uvicorn", "src.api:app", "--host", "0.0.0.0", "--port", "8000"]

# 7️⃣ Optionnel : lancer les tests au démarrage (décommenter si nécessaire)
# CMD ["pytest", "tests/"]