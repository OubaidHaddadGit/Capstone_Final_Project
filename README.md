# Capstone Project – Data Analysis & Prediction API

## 1. Description
Ce projet Capstone réalise un pipeline complet de **prétraitement des données, modélisation, évaluation et déploiement d’une API de prédiction**. Il inclut également des visualisations exploratoires et la comparaison de plusieurs modèles de machine learning.  

L’objectif est de créer un service prédictif fonctionnel, conteneurisé avec **Docker**, accessible via une API FastAPI.  

---

## 2. Structure du projet
Capstone_Final_Project/
├─ data/
│   ├─ train_data.csv        # Données d’entraînement
│   └─ ...                   # Autres fichiers de données
├─ src/
│   ├─ api.py                # API FastAPI
│   ├─ model.py              # Chargement et traitement du modèle
│   ├─ train_multiple.py     # Entraînement et comparaison des modèles
│   ├─ EDA_visualization.py  # Visualisations exploratoires (EDA)
│   ├─ compare_models_visualization.py  # Comparaison des modèles
│   └─ tests/                # Tests unitaires pour API, modèle, journalisation
├─ requirements.txt          # Dépendances Python
├─ Dockerfile                # Dockerisation complète du projet
└─ README.md                 # Documentation du projet

---

## 3. Installation et lancement

### 3.1. Prérequis
- Python ≥ 3.12  
- Docker Desktop installé  
- WSL2 activé si Windows  

### 3.2. Lancer en local (sans Docker)
1. Crée un environnement virtuel et active-le :
```
python -m venv venv
source venv/bin/activate       # Linux / Mac
venv\Scripts\activate          # Windows
```
2. Installe les dépendances :
```
pip install -r requirements.txt
```
3. Lancer l’API :
```
uvicorn src.api:app --reload --host 0.0.0.0 --port 8000
```
4. Accéder à l’API via : [http://localhost:8000/docs](http://localhost:8000/docs)  

### 3.3. Lancer avec Docker
1. Construire l’image Docker :
```
docker build -t capstone_project .
```
2. Lancer le conteneur :
```
docker run -it --rm -p 8000:8000 capstone_project
```
3. Accéder à l’API via : [http://localhost:8000/docs](http://localhost:8000/docs)  

> ⚠️ Assurez-vous qu’aucun autre service n’utilise le port 8000.  

---

## 4. Utilisation des scripts

### 4.1. Analyse exploratoire (EDA)
```
python src/EDA_visualization.py
```
- Génère des visualisations : distribution des pays, prix moyens par pays, nombre de streams, etc.

### 4.2. Entraînement et comparaison des modèles
```
python src/train_multiple.py
python src/compare_models_visualization.py
```
- Compare plusieurs modèles ML (RandomForest, LinearRegression…)  
- Affiche graphiquement les métriques RMSE et R²  

### 4.3. API FastAPI
- Fichier `api.py` expose des endpoints pour prédire des valeurs selon un pays ou globalement.  
- Documentation interactive : `/docs`  

---

## 5. Tests unitaires
Tests inclus dans `src/tests/` :
- Tests API (`test_api.py`)  
- Tests modèle (`test_model.py`)  
- Tests journalisation (`test_logging.py`)  

Exécution :
```
pytest src/tests/
```

---

## 6. Dockerisation complète
- L’image Docker contient **tout le projet** : code, données, modèles et tests.  
- L’API peut être démarrée directement depuis Docker.  

---

## 7. Points clés
- **Modèles comparés** : RandomForest, LinearRegression  
- **Visualisations** : distribution des pays, prix moyens, flux par pays  
- **Conteneurisation** : Docker Desktop, port 8000 exposé  
- **API** : FastAPI, documentation interactive Swagger  
- **Tests** : isolés pour API, modèle et journalisation  

---
