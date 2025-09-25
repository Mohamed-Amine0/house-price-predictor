"""
Script pour entraîner les modèles de machine learning avec comparaison
"""

from predictor.ml_model import predictor

def train_models():
    """Entraîne et compare différents modèles"""
    print("🚀 Démarrage de l'entraînement des modèles...")
    print("📊 Chargement et preprocessing des données...")
    
    # Entraîne tous les modèles pour la comparaison
    success = predictor.train_model()
    
    if success:
        print("✅ Modèles entraînés et sauvegardés avec succès!")
        
        # Affichage des performances
        try:
            comparison_data = predictor.get_model_comparison()
            if comparison_data:
                print("\n� Comparaison des performances des modèles :")
                print("-" * 60)
                for model_name, metrics in comparison_data.items():
                    print(f"📈 {model_name} :")
                    print(f"   • Score R² : {metrics['r2_percentage']:.1f}%")
                    print(f"   • MAE : ${metrics['mae']:,.0f}")
                    print(f"   • RMSE : ${metrics['rmse']:,.0f}")
                    print()
            else:
                print("ℹ️ Comparaison des modèles non disponible")
                
        except Exception as e:
            print(f"⚠️ Erreur lors de l'affichage de la comparaison : {e}")
        
        print("�🏠 Tous les modèles sont prêts pour les prédictions immobilières!")
        print("🌐 Vous pouvez maintenant accéder à la page de comparaison sur le site web")
        
    else:
        print("❌ Erreur lors de l'entraînement des modèles")

if __name__ == "__main__":
    train_models()