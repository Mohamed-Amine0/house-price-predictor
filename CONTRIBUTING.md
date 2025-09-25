# Guide de Contribution - PredictHouse

Merci de votre intérêt pour contribuer à PredictHouse ! Ce guide vous explique comment participer au développement du projet.

## Types de Contributions

- **Correction de bugs**
- **Nouvelles fonctionnalités**
- **Amélioration de la documentation**
- **Améliorations UI/UX**
- **Tests et validation**
- **Optimisations de performance**

## Démarrage Rapide

1. **Fork le repository**
   - Cliquez sur "Fork" en haut de la page GitHub

2. **Cloner votre fork**
   ```bash
   git clone https://github.com/votre-username/predicthouse.git
   cd predicthouse
   ```

3. **Configurer l'environnement de développement**
   ```bash
   python -m venv .venv
   .venv\Scripts\activate  # Windows
   # ou
   source .venv/bin/activate  # Linux/Mac
   
   pip install -r requirements.txt
   ```

4. **Entraîner les modèles**
   ```bash
   python train_model.py
   ```

5. **Lancer le serveur de développement**
   ```bash
   python manage.py runserver
   ```

## Workflow de Contribution

### 1. Créer une branche
```bash
git checkout -b feature/nom-de-votre-fonctionnalite
# ou
git checkout -b bugfix/description-du-bug
```

### 2. Faire vos modifications
- Respecter le style de code existant
- Ajouter des tests si nécessaire
- Mettre à jour la documentation

### 3. Valider vos changements
```bash
# Tester l'application
python manage.py test

# Vérifier que l'entraînement fonctionne
python train_model.py

# Vérifier que le serveur démarre
python manage.py runserver
```

### 4. Commit et Push
```bash
git add .
git commit -m "feat: description claire de votre contribution"
git push origin feature/nom-de-votre-fonctionnalite
```

### 5. Créer une Pull Request
- Allez sur GitHub
- Cliquez sur "New Pull Request"
- Décrivez vos changements
- Liez les issues concernées

## Conventions de Code

### Style Python
- Suivre PEP 8
- Utiliser des noms de variables explicites
- Commenter le code complexe
- Limiter les lignes à 88 caractères (Black formatter)

### Structure Django
- Respecter l'architecture MVT
- Séparer la logique métier dans les models/services
- Garder les vues légères
- Utiliser les templates Django correctement

### Frontend
- HTML5 sémantique
- Classes Bootstrap cohérentes
- JavaScript ES6+ moderne
- Responsive design

## Tests

### Ajouter des tests
```python
# predictor/tests.py
from django.test import TestCase, Client
from django.urls import reverse

class PredictionTestCase(TestCase):
    def setUp(self):
        self.client = Client()
    
    def test_home_page(self):
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)
    
    def test_prediction_api(self):
        data = {
            'longitude': -122.23,
            'latitude': 37.88,
            # ... autres champs
        }
        response = self.client.post(
            reverse('predict_api'),
            data,
            content_type='application/json'
        )
        self.assertEqual(response.status_code, 200)
```

### Lancer les tests
```bash
python manage.py test
```

## Améliorations ML Bienvenues

### Nouveaux modèles
- XGBoost, LightGBM
- Réseaux de neurones (TensorFlow/PyTorch)
- Modèles d'ensemble

### Feature Engineering
- Nouvelles variables dérivées
- Normalisation avancée
- Sélection de features

### Validation
- Cross-validation avancée
- Métriques supplémentaires
- Tests de robustesse

## Améliorations UI/UX

### Design
- Animations CSS
- Composants interactifs
- Mode sombre
- Accessibilité (A11Y)

### Fonctionnalités
- Historique des prédictions
- Export PDF/Excel
- Graphiques interactifs
- Géolocalisation

## Documentation

### README
- Capturer d'écran
- Vidéos de démonstration
- FAQ
- Exemples d'utilisation

### Code
- Docstrings Python
- Commentaires JavaScript
- Documentation API
- Diagrammes d'architecture

## Rapport de Bugs

Utilisez le template suivant :

```markdown
## Description du Bug
Description claire et concise du problème.

## Reproduction
Étapes pour reproduire le bug :
1. Aller à '...'
2. Cliquer sur '...'
3. Voir l'erreur

## Environnement
- OS: [Windows/Mac/Linux]
- Navigateur: [Chrome/Firefox/Safari]
- Version Python: [3.11]
- Version Django: [5.2.6]

## Captures d'écran
Si applicable, ajouter des captures d'écran.
```

## Demande de Fonctionnalité

Template pour les nouvelles fonctionnalités :

```markdown
## Fonctionnalité Demandée
Description claire de la fonctionnalité souhaitée.

## Motivation
Expliquer pourquoi cette fonctionnalité serait utile.

## Solution Proposée
Décrire comment vous imaginez la fonctionnalité.

## Alternatives
Autres solutions considérées.
```

## Code Review

### Critères de validation
- Code fonctionnel et testé
- Documentation mise à jour
- Style cohérent
- Performance acceptable
- Sécurité respectée

### Process de review
1. Évaluation automatique (CI/CD)
2. Review par un mainteneur
3. Tests supplémentaires si nécessaire
4. Merge après validation

## Reconnaissance

Les contributeurs seront :
- Mentionnés dans le README
- Ajoutés aux crédits de l'application
- Invités comme collaborateurs réguliers

## Contact

- **Issues GitHub** : Pour les bugs et fonctionnalités
- **Discussions** : Pour les questions générales
- **Email** : mohamed-amine.miladi@ipssi.com

## Code de Conduite

### Notre Engagement
Nous nous engageons à créer un environnement bienveillant et inclusif.

### Comportements Encouragés
- Respect et politesse
- Feedback constructif
- Collaboration ouverte
- Apprentissage mutuel

### Comportements Inacceptables
- Langage offensant
- Harcèlement
- Spam ou trolling
- Violation de la confidentialité

---

**Merci de contribuer à PredictHouse et à l'écosystème open source !**