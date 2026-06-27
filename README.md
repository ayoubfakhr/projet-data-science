# Telco Customer Churn Prediction

Projet de Data Science pour la prédiction du désabonnement client (churn) dans le secteur des télécommunications.

## Structure du projet

```
├── API/                    # API Django REST
│   └── project/
│       ├── churn_api/      # Application API
│       └── manage.py
├── data/
│   ├── raw/                # Données brutes
│   └── processed/          # Données nettoyées
├── models/                 # Modèles entraînés (.pkl)
├── notebooks/              # Notebooks Jupyter
├── reports/figures/        # Visualisations
└── requirements.txt        # Dépendances
```

## Installation

```bash
pip install -r requirements.txt
```

## Utilisation

### Entraîner le modèle

Ouvrir et exécuter `notebooks/pipeline.ipynb`

### Lancer l'API

```bash
cd API/project
python manage.py runserver
```

### Endpoints

| Méthode | URL | Description |
|---------|-----|-------------|
| POST | `/api/predict/` | Prédiction de churn |
| GET | `/api/health/` | Vérification santé API |
| GET | `/api/info/` | Informations du modèle |

### Exemple de requête POST `/api/predict/`

```json
{
  "gender": 1,
  "SeniorCitizen": 0,
  "Partner": 1,
  "Dependents": 0,
  "tenure": 12,
  "MonthlyCharges": 50.0,
  "TotalCharges": 600.0,
  "InternetService_Fiber_optic": 1,
  "InternetService_No": 0,
  "Contract_One_year": 0,
  "Contract_Two_year": 0
}
```

## Modèle

- **Algorithme** : Régression Logistique
- **Accuracy** : 80.69%
- **F1-Score** : 0.597
- **Features** : 11 variables (genre, statut senior, partenaire, dépendants, tenure, charges mensuelles/total, type d'internet, type de contrat)
