from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
import json
from .ml_model import predictor
from .db import SessionLocal, Prediction
import json

def home(request):
    """
    Vue pour la page d'accueil
    """
    context = {
        'title': 'Prédicteur de Prix Immobilier',
        'description': 'Application basée sur le machine learning pour prédire les prix des maisons en Californie',
        'authors': [
            'Hassanatou DIALLO',
            'Ivan Noël TCHOMTE MBUKAM', 
            'Mohamed Amine MILADI'
        ]
    }
    return render(request, 'predictor/home.html', context)

def predict_form(request):
    """
    Vue pour afficher le formulaire de prédiction
    """
    context = {
        'title': 'Prédire le Prix d\'une Maison',
        'ocean_proximity_choices': [
            '<1H OCEAN',
            'INLAND', 
            'ISLAND',
            'NEAR BAY',
            'NEAR OCEAN'
        ]
    }
    return render(request, 'predictor/predict_form.html', context)

@csrf_exempt
@require_http_methods(["POST"])
def predict_price(request):
    """
    Vue API pour effectuer la prédiction
    """
    try:
        # Récupération des données du formulaire
        if request.content_type == 'application/json':
            data = json.loads(request.body)
        else:
            data = request.POST.dict()
        
        print(f"Données reçues: {data}")  # Debug
        
        # Extraction des caractéristiques avec conversion
        house_features = {
            'longitude': float(data.get('longitude', 0)),
            'latitude': float(data.get('latitude', 0)),
            'housing_median_age': float(data.get('housing_median_age', 0)),
            'total_rooms': float(data.get('total_rooms', 0)),
            'total_bedrooms': float(data.get('total_bedrooms', 0)),
            'population': float(data.get('population', 0)),
            'households': float(data.get('households', 0)),
            'median_income': float(data.get('median_income', 0)),
            'ocean_proximity': data.get('ocean_proximity', 'INLAND')
        }
        
        print(f"Caractéristiques converties: {house_features}")  # Debug
        
        # Validation basique
        numeric_fields = ['longitude', 'latitude', 'housing_median_age', 'total_rooms', 
                         'total_bedrooms', 'population', 'households', 'median_income']
        
        for field in numeric_fields:
            value = house_features[field]
            if value <= 0 and field not in ['longitude', 'latitude']:  # Longitude/latitude peuvent être négatives
                return JsonResponse({
                    'success': False,
                    'error': f'Le champ {field} doit être supérieur à zéro'
                })
        
        # Validation spéciale pour longitude/latitude
        if house_features['longitude'] > 0 or house_features['longitude'] < -180:
            return JsonResponse({
                'success': False,
                'error': 'La longitude doit être négative en Californie (entre -180 et 0)'
            })
            
        if house_features['latitude'] < 0 or house_features['latitude'] > 90:
            return JsonResponse({
                'success': False,
                'error': 'La latitude doit être positive (entre 0 et 90)'
            })
        
        # Prédiction
        print("Appel du modèle de prédiction...")  # Debug
        predicted_price = predictor.predict_price(house_features)
        print(f"Prix prédit: {predicted_price}")  # Debug
        
        if predicted_price is not None:
            return JsonResponse({
                'success': True,
                'predicted_price': round(predicted_price, 2),
                'formatted_price': f"${predicted_price:,.0f}",
                'house_features': house_features
            })
        else:
            return JsonResponse({
                'success': False,
                'error': 'Erreur lors de la prédiction - modèle non disponible'
            })
            
    except ValueError as e:
        print(f"Erreur ValueError: {e}")  # Debug
        return JsonResponse({
            'success': False,
            'error': f'Valeurs invalides: {str(e)}'
        })
    except Exception as e:
        print(f"Erreur Exception: {e}")  # Debug
        return JsonResponse({
            'success': False,
            'error': f'Erreur serveur: {str(e)}'
        })

def about(request):
    """
    Vue pour la page À propos
    """
    context = {
        'title': 'À Propos du Projet',
        'project_info': {
            'date': '25 Septembre 2025',
            'dataset': 'California Housing Dataset (1990)',
            'model_score': '81.9%',
            'model_type': 'Random Forest Regressor',
            'objective': 'Développer une application web de prédiction des prix immobiliers'
        },
        'web_version': {
            'framework': 'Django',
            'description': 'Application web complète développée en équipe',
            'team_members': [
                'Hassanatou DIALLO',
                'Ivan Noël TCHOMTE MBUKAM',
                'Mohamed Amine MILADI'
            ],
            'features': [
                'Interface web intuitive',
                'Prédictions en temps réel', 
                'Formulaire de saisie moderne',
                'Modèle de Machine Learning optimisé'
            ]
        }
    }
    return render(request, 'predictor/about.html', context)

def test_view(request):
    """Vue de test pour la prédiction"""
    return render(request, 'predictor/test.html')

def model_comparison(request):
    """Vue pour la comparaison des modèles"""
    try:
        # Chargement des modèles et des résultats de comparaison
        if not predictor.is_trained:
            predictor.load_model()
        
        comparison_data = predictor.get_model_comparison()
        
        context = {
            'title': 'Comparaison des Modèles',
            'comparison_data': comparison_data,
            'has_comparison': comparison_data is not None
        }
        
        return render(request, 'predictor/model_comparison.html', context)
    
    except Exception as e:
        context = {
            'title': 'Comparaison des Modèles',
            'comparison_data': None,
            'has_comparison': False,
            'error': str(e)
        }
        return render(request, 'predictor/model_comparison.html', context)

@csrf_exempt
@require_http_methods(["POST"])
def predict_with_comparison(request):
    """
    Vue API pour effectuer la prédiction avec tous les modèles
    """
    try:
        # Récupération des données du formulaire
        if request.content_type == 'application/json':
            data = json.loads(request.body)
        else:
            data = request.POST.dict()
        
        print(f"Données reçues pour comparaison: {data}")  # Debug
        
        # Extraction des caractéristiques avec conversion
        house_features = {
            'longitude': float(data.get('longitude', 0)),
            'latitude': float(data.get('latitude', 0)),
            'housing_median_age': float(data.get('housing_median_age', 0)),
            'total_rooms': float(data.get('total_rooms', 0)),
            'total_bedrooms': float(data.get('total_bedrooms', 0)),
            'population': float(data.get('population', 0)),
            'households': float(data.get('households', 0)),
            'median_income': float(data.get('median_income', 0)),
            'ocean_proximity': data.get('ocean_proximity', 'INLAND')
        }
        
        # Validation basique
        numeric_fields = ['longitude', 'latitude', 'housing_median_age', 'total_rooms', 
                         'total_bedrooms', 'population', 'households', 'median_income']
        
        for field in numeric_fields:
            value = house_features[field]
            if value <= 0 and field not in ['longitude', 'latitude']:
                return JsonResponse({
                    'success': False,
                    'error': f'Le champ {field} doit être supérieur à zéro'
                })
        
        # Prédictions avec tous les modèles
        print("Prédictions avec tous les modèles...")  # Debug
        all_predictions = predictor.predict_with_all_models(house_features)
        print(f"Prédictions: {all_predictions}")  # Debug
        
        if all_predictions:
            return JsonResponse({
                'success': True,
                'predictions': all_predictions,
                'house_features': house_features,
                'comparison_data': predictor.get_model_comparison()
            })
        else:
            return JsonResponse({
                'success': False,
                'error': 'Erreur lors des prédictions - modèles non disponibles'
            })
            
    except ValueError as e:
        print(f"Erreur ValueError: {e}")  # Debug
        return JsonResponse({
            'success': False,
            'error': f'Valeurs invalides: {str(e)}'
        })
    except Exception as e:
        print(f"Erreur Exception: {e}")  # Debug
        return JsonResponse({
            'success': False,
            'error': f'Erreur serveur: {str(e)}'
        })
    
@require_http_methods(["GET"])
def list_predictions_view(request):
    from django.http import JsonResponse
    from .db import SessionLocal, Prediction
    import json

    session = SessionLocal()
    try:
        rows = session.query(Prediction).order_by(Prediction.id.desc()).limit(200).all()
        data = []
        for r in rows:
            try:
                inp = json.loads(r.input_data)
            except Exception:
                inp = r.input_data
            data.append({
                "id": r.id,
                "model_name": r.model_name,
                "predicted_price": r.predicted_price,
                "input_data": inp,
                "created_at": r.created_at.isoformat() if r.created_at else None
            })
        return JsonResponse({"predictions": data})
    finally:
        session.close()
