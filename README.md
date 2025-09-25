# PredictHouse - Prédicteur de Prix Immobilier

[![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=flat&logo=python&logoColor=white)](https://python.org)
[![Django](https://img.shields.io/badge/Django-5.2.6-092E20?style=flat&logo=django&logoColor=white)](https://djangoproject.com)
[![scikit-learn](https://img.shields.io/badge/scikit--learn-latest-F7931E?style=flat&logo=scikit-learn&logoColor=white)](https://scikit-learn.org)
[![Bootstrap](https://img.shields.io/badge/Bootstrap-5.3-7952B3?style=flat&logo=bootstrap&logoColor=white)](https://getbootstrap.com)

Application web Django moderne pour la **prédiction des prix immobiliers** utilisant des algorithmes de machine learning avancés. Développée dans le cadre d'un projet de groupe à l'IPSSI.

## Équipe de Développement

Ce projet a été développé en collaboration par l'équipe suivante :

- **Hassanatou DIALLO**
- **Ivan Noël TCHOMTE MBUKAM**  
- **Mohamed Amine MILADI**

*Projet de groupe IPSSI - Septembre 2025*

## Fonctionnalités

### Intelligence Artificielle
- **3 modèles ML** : Random Forest, Linear Regression, Gradient Boosting
- **Comparaison en temps réel** des performances des modèles
- **Métriques détaillées** : R² Score, MAE, RMSE
- **Prédictions précises** basées sur le dataset California Housing

### Interface Utilisateur
- **Design moderne** avec palette de couleurs Claude.ai
- **Interface responsive** optimisée pour mobile et desktop
- **Navigation intuitive** avec icônes Font Awesome
- **Formulaires interactifs** avec validation en temps réel

### Fonctionnalités Avancées
- **Exemples pré-définis** pour tester rapidement
- **Comparaison visuelle** des modèles
- **Formatage automatique** des prix en dollars
- **Interface éducative** pour comprendre les algorithmes

## Performances des Modèles

| Modèle | R² Score | MAE | RMSE | Évaluation |
|--------|----------|-----|------|------------|
| **Random Forest** | **81.9%** | $32,561 | $49,696 | Excellent |
| **Gradient Boosting** | **76.9%** | $38,781 | $56,199 | Bon |
| **Linear Regression** | **66.9%** | $48,661 | $67,306 | Correct |

## Installation

### Prérequis
- Python 3.11+
- pip
- git

### Étapes d'installation

1. **Cloner le repository**
```bash
git clone https://github.com/votre-username/predicthouse.git
cd predicthouse
```

2. **Créer un environnement virtuel**
```bash
python -m venv .venv

# Sur Windows
.venv\Scripts\activate

# Sur macOS/Linux
source .venv/bin/activate
```

3. **Installer les dépendances**
```bash
pip install -r requirements.txt
```

4. **Configurer la base de données**
```bash
python manage.py migrate
```

5. **Entraîner les modèles ML**
```bash
python train_model.py
```

6. **Lancer le serveur**
```bash
python manage.py runserver
```

7. **Accéder à l'application**
Ouvrez votre navigateur et allez sur `http://127.0.0.1:8000`

## Pages Disponibles

- **Accueil** (`/`) - Présentation et statistiques du dataset
- **Prédiction** (`/predict/`) - Formulaire de prédiction de prix
- **Comparaison** (`/compare/`) - Comparaison des modèles ML
- **À propos** (`/about/`) - Informations sur l'équipe et le projet

## Technologies Utilisées

### Backend
- **Django 5.2.6** - Framework web Python
- **scikit-learn** - Machine Learning
- **pandas & numpy** - Manipulation de données
- **joblib** - Sérialisation des modèles

### Frontend
- **HTML5 & CSS3** - Structure et style
- **Bootstrap 5.3** - Framework CSS responsive
- **JavaScript ES6+** - Interactivité
- **Font Awesome** - Icônes

### Machine Learning
- **Random Forest Regressor** - Modèle principal
- **Linear Regression** - Modèle de référence  
- **Gradient Boosting Regressor** - Modèle avancé

## Dataset

Utilisation du **California Housing Dataset** (1990) :
- **20,433 observations** de districts en Californie
- **8 caractéristiques** par district
- **Cible** : Valeur médiane des maisons

### Variables d'entrée
- **Localisation** : Longitude, Latitude
- **Démographie** : Population, Ménages, Revenu médian
- **Logement** : Âge médian, Total pièces, Total chambres
- **Géographie** : Proximité de l'océan

## Exemples de Prédiction

### Maison Côtière
- **Localisation** : San Francisco Bay Area
- **Revenu médian** : $8.0/10k
- **Proximité** : NEAR BAY
- **Prix prédit** : ~$450,000

### Maison Intérieure
- **Localisation** : Central Valley
- **Revenu médian** : $5.0/10k
- **Proximité** : INLAND
- **Prix prédit** : ~$180,000

### Maison de Luxe
- **Localisation** : Silicon Valley
- **Revenu médian** : $10.0/10k
- **Proximité** : <1H OCEAN
- **Prix prédit** : ~$650,000

## Structure du Projet

```
predicthouse/
├── house_price_predictor/     # Configuration Django
├── predictor/                 # Application principale
│   ├── templates/            # Templates HTML
│   ├── static/               # Fichiers statiques
│   ├── templatetags/         # Filtres Django personnalisés
│   ├── views.py              # Logique des vues
│   ├── ml_model.py           # Modèles ML
│   └── urls.py               # Configuration URLs
├── train_model.py             # Script d'entraînement
├── requirements.txt          # Dépendances Python
└── README.md                 # Documentation
```

## API Endpoints

- `GET /` - Page d'accueil
- `GET /predict/` - Formulaire de prédiction
- `POST /predict/api/` - API de prédiction (JSON)
- `GET /compare/` - Page de comparaison des modèles
- `POST /compare/api/` - API de comparaison (JSON)
- `GET /about/` - Page à propos

### Exemple d'utilisation de l'API

```javascript
const data = {
    longitude: -122.23,
    latitude: 37.88,
    housing_median_age: 25,
    total_rooms: 2000,
    total_bedrooms: 400,
    population: 3000,
    households: 500,
    median_income: 8.0,
    ocean_proximity: 'NEAR BAY'
};

fetch('/predict/api/', {
    method: 'POST',
    headers: {
        'Content-Type': 'application/json',
        'X-CSRFToken': getCookie('csrftoken')
    },
    body: JSON.stringify(data)
})
.then(response => response.json())
.then(result => console.log(result.formatted_price));
```

## Déploiement

### Variables d'environnement
Créer un fichier `.env` :
```env
SECRET_KEY=your-secret-key-here
DEBUG=False
ALLOWED_HOSTS=your-domain.com
```

### Déploiement Heroku
```bash
# Installation des dépendances de production
pip install gunicorn
echo "web: gunicorn house_price_predictor.wsgi" > Procfile

# Déploiement
git add .
git commit -m "Prepare for deployment"
heroku create your-app-name
git push heroku main
```

## Tests et Validation

Le modèle a été validé avec :
- **Cross-validation** sur le dataset original
- **Tests de cohérence** des prédictions
- **Validation des ranges** de prix
- **Tests d'intégration** de l'API

## Améliorations Possibles

1. **Nouvelles fonctionnalités**
   - Historique des prédictions
   - Export des résultats en PDF
   - Graphiques de visualisation
   - API REST complète

2. **Optimisations techniques**
   - Cache Redis pour les prédictions
   - Base de données pour stocker les résultats
   - Tests automatisés unitaires
   - Docker containerisation

3. **Améliorations du modèle**
   - Utilisation de modèles plus récents (XGBoost, LightGBM)
   - Hyperparameter tuning automatique
   - Ensemble de modèles
   - Données plus récentes

## Licence

Ce projet est sous licence MIT. Voir le fichier [LICENSE](LICENSE) pour plus de détails.

## Contribution

Les contributions sont les bienvenues ! Pour contribuer :

1. Forkez le projet
2. Créez une branche (`git checkout -b feature/nouvelle-fonctionnalite`)
3. Committez vos changements (`git commit -m 'Ajout nouvelle fonctionnalité'`)
4. Pushez sur la branche (`git push origin feature/nouvelle-fonctionnalite`)
5. Ouvrez une Pull Request

## Contact

Pour toute question ou suggestion :
- **Email** : mohamed-amine.miladi@ipssi.com
- **LinkedIn** : [Mohamed Amine Miladi](https://linkedin.com/in/mohamed-amine-miladi)
- **GitHub** : [@mohamed-amine-miladi](https://github.com/mohamed-amine-miladi)

---

<div align="center">

**Développé avec passion dans le cadre de la formation Data Science à l'IPSSI**

[![IPSSI](https://img.shields.io/badge/IPSSI-École_Supérieure-FF6B35?style=for-the-badge)](https://www.ipssi.com)

</div>