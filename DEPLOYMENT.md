# Guide de Déploiement - PredictHouse

Ce guide vous accompagne dans le déploiement de l'application PredictHouse sur différentes plateformes.

## Déploiement Heroku

### Prérequis
- Compte Heroku gratuit
- Heroku CLI installé
- Git installé

### Étapes de déploiement

1. **Préparer l'application**
```bash
# Ajouter gunicorn au requirements.txt (déjà fait)
# Créer Procfile (déjà fait)
# Configurer ALLOWED_HOSTS dans settings.py
```

2. **Initialiser Git**
```bash
git init
git add .
git commit -m "Initial commit"
```

3. **Créer l'application Heroku**
```bash
heroku create predicthouse-app
# ou
heroku create votre-nom-app-unique
```

4. **Configurer les variables d'environnement**
```bash
heroku config:set SECRET_KEY="votre-clé-secrète-ici"
heroku config:set DEBUG=False
heroku config:set ALLOWED_HOSTS="votre-app.herokuapp.com"
```

5. **Déployer**
```bash
git push heroku main
```

6. **Entraîner les modèles sur Heroku**
```bash
heroku run python train_model.py
```

7. **Ouvrir l'application**
```bash
heroku open
```

## Déploiement Docker

### Créer Dockerfile
```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Entraîner les modèles
RUN python train_model.py

EXPOSE 8000

CMD ["gunicorn", "house_price_predictor.wsgi:application", "--bind", "0.0.0.0:8000"]
```

### Commandes Docker
```bash
# Construire l'image
docker build -t predicthouse .

# Lancer le conteneur
docker run -p 8000:8000 predicthouse
```

## Déploiement sur VPS (Digital Ocean, AWS EC2, etc.)

### 1. Préparer le serveur
```bash
# Installer Python 3.11
sudo apt update
sudo apt install python3.11 python3.11-venv python3-pip nginx

# Cloner le repository
git clone https://github.com/votre-username/predicthouse.git
cd predicthouse
```

### 2. Configurer l'environnement
```bash
# Créer l'environnement virtuel
python3.11 -m venv venv
source venv/bin/activate

# Installer les dépendances
pip install -r requirements.txt
pip install gunicorn

# Entraîner les modèles
python train_model.py
```

### 3. Configurer Gunicorn
Créer `/etc/systemd/system/predicthouse.service` :
```ini
[Unit]
Description=PredictHouse Django App
After=network.target

[Service]
User=ubuntu
Group=www-data
WorkingDirectory=/home/ubuntu/predicthouse
Environment="PATH=/home/ubuntu/predicthouse/venv/bin"
ExecStart=/home/ubuntu/predicthouse/venv/bin/gunicorn --workers 3 --bind unix:/home/ubuntu/predicthouse/predicthouse.sock house_price_predictor.wsgi:application

[Install]
WantedBy=multi-user.target
```

### 4. Configurer Nginx
```nginx
server {
    listen 80;
    server_name votre-domaine.com;

    location = /favicon.ico { access_log off; log_not_found off; }
    location /static/ {
        root /home/ubuntu/predicthouse;
    }

    location / {
        include proxy_params;
        proxy_pass http://unix:/home/ubuntu/predicthouse/predicthouse.sock;
    }
}
```

## Variables d'Environnement

Créer un fichier `.env` pour la production :

```env
# Django Configuration
SECRET_KEY=your-very-secret-key-here
DEBUG=False
ALLOWED_HOSTS=your-domain.com,www.your-domain.com

# Database (si vous utilisez PostgreSQL)
DATABASE_URL=postgres://user:password@host:port/database

# ML Model Configuration
MODEL_CACHE_TIMEOUT=3600
```

## Configuration de Sécurité

### settings.py pour production

```python
import os
from pathlib import Path
import dj_database_url

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent

# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = os.environ.get('SECRET_KEY', 'dev-key-change-in-production')

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = os.environ.get('DEBUG', 'False').lower() == 'true'

ALLOWED_HOSTS = os.environ.get('ALLOWED_HOSTS', 'localhost,127.0.0.1').split(',')

# Database
if os.environ.get('DATABASE_URL'):
    DATABASES = {
        'default': dj_database_url.config(
            default=os.environ.get('DATABASE_URL')
        )
    }
else:
    DATABASES = {
        'default': {
            'ENGINE': 'django.db.backends.sqlite3',
            'NAME': BASE_DIR / 'db.sqlite3',
        }
    }

# Static files (CSS, JavaScript, Images)
STATIC_URL = '/static/'
STATIC_ROOT = BASE_DIR / 'staticfiles'

# Security headers for production
if not DEBUG:
    SECURE_SSL_REDIRECT = True
    SESSION_COOKIE_SECURE = True
    CSRF_COOKIE_SECURE = True
    SECURE_BROWSER_XSS_FILTER = True
    SECURE_CONTENT_TYPE_NOSNIFF = True
```

## Monitoring et Logs

### Logs Heroku
```bash
heroku logs --tail
```

### Logs VPS
```bash
# Gunicorn logs
sudo journalctl -u predicthouse.service -f

# Nginx logs
sudo tail -f /var/log/nginx/access.log
sudo tail -f /var/log/nginx/error.log
```

## Dépannage Courant

### Erreur : ModuleNotFoundError
- Vérifier que toutes les dépendances sont dans `requirements.txt`
- S'assurer que l'environnement virtuel est activé

### Erreur : DisallowedHost
- Ajouter votre domaine à `ALLOWED_HOSTS`
- Vérifier la variable d'environnement `ALLOWED_HOSTS`

### Modèles ML non trouvés
- Exécuter `python train_model.py` après le déploiement
- Vérifier que le fichier `trained_models.pkl` existe

### Erreur 500
- Activer DEBUG temporairement pour voir l'erreur détaillée
- Vérifier les logs de l'application

## Optimisations de Performance

1. **Cache Redis** (optionnel)
```python
CACHES = {
    'default': {
        'BACKEND': 'django_redis.cache.RedisCache',
        'LOCATION': os.environ.get('REDIS_URL', 'redis://127.0.0.1:6379/1'),
    }
}
```

2. **Compression statique**
```bash
pip install django-compressor
```

3. **CDN pour les assets**
- Utiliser AWS CloudFront ou Cloudflare
- Configurer `STATIC_URL` pour pointer vers le CDN

---

**Bon déploiement avec PredictHouse !**