"""
Module de Machine Learning pour la prédiction des prix immobiliers
Projet de groupe : Hassanatou DIALLO, Ivan Noël TCHOMTE MBUKAM, Mohamed Amine MILADI
"""

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import GradientBoostingRegressor
from sklearn.metrics import mean_absolute_error, r2_score, mean_squared_error
import joblib
import os
from .db import init_db, save_prediction

class HousePricePredictor:
    def __init__(self):
        self.models = {}
        self.is_trained = False
        self.feature_columns = None
        self.model_path = os.path.join(os.path.dirname(__file__), 'trained_models.pkl')
        self.best_model = None
        self.model_comparison = None
        
    def load_and_prepare_data(self):
        try:
            # Charger les données
            data_path = os.path.join(os.path.dirname(__file__), 'housing.csv')
            data = pd.read_csv(data_path)
            
            # Supprimer les valeurs manquantes
            data.dropna(inplace=True)
            
            return data
        except Exception as e:
            print(f"Erreur lors du chargement des données: {e}")
            return None
    
    def preprocess_data(self, data):
        
        # Copie pour éviter de modifier les données originales
        processed_data = data.copy()
        
        # Transformation logarithmique (identique au projet original)
        processed_data['total_rooms'] = np.log(processed_data['total_rooms'] + 1)
        processed_data['total_bedrooms'] = np.log(processed_data['total_bedrooms'] + 1)
        processed_data['population'] = np.log(processed_data['population'] + 1)
        processed_data['households'] = np.log(processed_data['households'] + 1)
        
        # Encodage one-hot de ocean_proximity
        ocean_dummies = pd.get_dummies(processed_data['ocean_proximity'], prefix='ocean')
        processed_data = processed_data.join(ocean_dummies).drop(['ocean_proximity'], axis=1)
        
        # Création des nouvelles caractéristiques (feature engineering)
        processed_data['bedroom_ratio'] = processed_data['total_bedrooms'] / processed_data['total_rooms']
        processed_data['household_rooms'] = processed_data['total_rooms'] / processed_data['households']
        
        return processed_data
    # 
    def train_model(self, compare_models=True):
        """
        Entraîne et compare plusieurs modèles de machine learning
        """
        data = self.load_and_prepare_data()
        if data is None:
            return False
            
        # Preprocessing
        processed_data = self.preprocess_data(data)
        
        # Séparation X et y
        X = processed_data.drop(['median_house_value'], axis=1)
        y = processed_data['median_house_value']
        
        # Sauvegarde des colonnes pour les prédictions futures
        self.feature_columns = X.columns.tolist()
        
        # Division train/test (80/20)
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
        
        if compare_models:
            # Définition des modèles à comparer
            models_to_test = {
                'Random Forest': RandomForestRegressor(random_state=42, n_estimators=100),
                'Linear Regression': LinearRegression(),
                'Gradient Boosting': GradientBoostingRegressor(random_state=42, n_estimators=100)
            }
            
            # Comparaison des modèles
            comparison_results = {}
            
            print(" Comparaison des modèles en cours...")
            print("=" * 60)
            
            for model_name, model in models_to_test.items():
                print(f"Entraînement de {model_name}...")
                
                # Entraînement
                model.fit(X_train, y_train)
                
                # Prédictions
                y_pred = model.predict(X_test)
                
                # Métriques
                r2 = r2_score(y_test, y_pred)
                mae = mean_absolute_error(y_test, y_pred)
                rmse = np.sqrt(mean_squared_error(y_test, y_pred))
                
                # Stockage des résultats
                comparison_results[model_name] = {
                    'model': model,
                    'r2_score': r2,
                    'mae': mae,
                    'rmse': rmse,
                    'predictions': y_pred
                }
                
                # Affichage des résultats
                print(f"  R² Score: {r2:.4f}")
                print(f"  MAE: ${mae:,.0f}")
                print(f"  RMSE: ${rmse:,.0f}")
                print("-" * 40)
            
            # Stockage de la comparaison
            self.model_comparison = comparison_results
            self.models = {name: result['model'] for name, result in comparison_results.items()}
            
            # Sélection du meilleur modèle (basé sur R²)
            best_model_name = max(comparison_results.keys(), key=lambda x: comparison_results[x]['r2_score'])
            self.best_model = comparison_results[best_model_name]['model']
            
            print(f"🏆 Meilleur modèle: {best_model_name}")
            print(f"   Score R²: {comparison_results[best_model_name]['r2_score']:.4f}")
            print("=" * 60)
            
        else:
            # Entraînement simple avec Random Forest
            self.best_model = RandomForestRegressor(random_state=42, n_estimators=100)
            self.best_model.fit(X_train, y_train)
            self.models = {'Random Forest': self.best_model}
        
        self.is_trained = True
        
        # Sauvegarde des modèles
        self.save_model()
        
        return True
    
    def save_model(self):
        """Sauvegarde les modèles entraînés"""
        if self.is_trained:
            model_data = {
                'models': self.models,
                'best_model': self.best_model,
                'feature_columns': self.feature_columns,
                'model_comparison': self.model_comparison,
                'is_trained': self.is_trained
            }
            joblib.dump(model_data, self.model_path)
            print(f"Modèles sauvegardés: {self.model_path}")
    
    def load_model(self):
        """Charge les modèles pré-entraînés"""
        try:
            if os.path.exists(self.model_path):
                model_data = joblib.load(self.model_path)
                self.models = model_data.get('models', {})
                self.best_model = model_data.get('best_model')
                self.feature_columns = model_data.get('feature_columns')
                self.model_comparison = model_data.get('model_comparison')
                self.is_trained = model_data.get('is_trained', False)
                print("Modèles chargés avec succès")
                return True
        except Exception as e:
            print(f"Erreur lors du chargement des modèles: {e}")
        return False
    
    def predict_price(self, house_features, model_name=None):
        """
        Prédit le prix d'une maison
        
        Args:
            house_features (dict): Dictionnaire avec les caractéristiques de la maison
            model_name (str): Nom du modèle à utiliser (optionnel, utilise le meilleur par défaut)
        
        Returns:
            float: Prix prédit en dollars
        """
        if not self.is_trained:
            if not self.load_model():
                return None
        
        try:
            # Utiliser le modèle spécifié ou le meilleur modèle
            model_to_use = self.best_model
            if model_name and model_name in self.models:
                model_to_use = self.models[model_name]
            
            # Créer un DataFrame avec les caractéristiques
            input_data = pd.DataFrame([house_features])
            
            # Appliquer le même preprocessing
            processed_input = self.preprocess_single_prediction(input_data)
            
            # Prédiction
            prediction = model_to_use.predict(processed_input)[0]
            #return max(0, prediction)  # Éviter les prix négatifs
            #prediction = model_to_use.predict(processed_input)[0]
            price = max(0, prediction)  # Éviter les prix négatifs

            # Sauvegarder la prédiction dans la base de données
            try:
                save_prediction(house_features, model_name or "best_model", price)
            except Exception as e:
                print(f"Erreur lors de la sauvegarde de la prédiction: {e}")
            return price
        
          
        except Exception as e:
            print(f"Erreur lors de la prédiction: {e}")
            return None
    
    def get_model_comparison(self):
        """
        Retourne les résultats de la comparaison des modèles
        """
        if not self.model_comparison:
            return None
            
        comparison_data = {}
        for model_name, results in self.model_comparison.items():
            comparison_data[model_name] = {
                'r2_score': results['r2_score'],
                'mae': results['mae'],
                'rmse': results['rmse'],
                'r2_percentage': round(results['r2_score'] * 100, 1)
            }
        
        return comparison_data
    
    def predict_with_all_models(self, house_features):
        """
        Fait des prédictions avec tous les modèles entraînés
        
        Returns:
            dict: Prédictions de tous les modèles
        """
        if not self.is_trained:
            if not self.load_model():
                return None
        
        predictions = {}
        
        for model_name in self.models:
            prediction = self.predict_price(house_features, model_name)
            if prediction is not None:
                predictions[model_name] = {
                    'price': prediction,
                    'formatted_price': f"${prediction:,.0f}"
                }
        
        return predictions
    
    def preprocess_single_prediction(self, input_data):
        """
        Preprocess pour une prédiction unique
        """
        # Transformation logarithmique
        input_data['total_rooms'] = np.log(input_data['total_rooms'] + 1)
        input_data['total_bedrooms'] = np.log(input_data['total_bedrooms'] + 1)
        input_data['population'] = np.log(input_data['population'] + 1)
        input_data['households'] = np.log(input_data['households'] + 1)
        
        # Encodage one-hot pour ocean_proximity
        ocean_categories = ['<1H OCEAN', 'INLAND', 'ISLAND', 'NEAR BAY', 'NEAR OCEAN']
        for category in ocean_categories:
            column_name = f'ocean_{category}'
            input_data[column_name] = (input_data['ocean_proximity'] == category).astype(int)
        
        # Supprimer la colonne ocean_proximity originale
        input_data = input_data.drop(['ocean_proximity'], axis=1)
        
        # Créer les nouvelles caractéristiques
        input_data['bedroom_ratio'] = input_data['total_bedrooms'] / input_data['total_rooms']
        input_data['household_rooms'] = input_data['total_rooms'] / input_data['households']
        
        # S'assurer que toutes les colonnes nécessaires sont présentes
        for col in self.feature_columns:
            if col not in input_data.columns:
                input_data[col] = 0
        
        # Réorganiser les colonnes dans le bon ordre
        input_data = input_data[self.feature_columns]
        
        return input_data

# Instance globale pour être utilisée dans Django
predictor = HousePricePredictor()
# Ensure DB and tables exist
try:
    init_db()
except Exception:
    pass
