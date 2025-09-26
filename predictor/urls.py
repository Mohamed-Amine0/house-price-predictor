from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('predict/', views.predict_form, name='predict_form'),
    path('predict/api/', views.predict_price, name='predict_price'),
    path('compare/', views.model_comparison, name='model_comparison'),
    path('compare/api/', views.predict_with_comparison, name='predict_comparison'),
    path('predictions/api/', views.list_predictions_view, name='list_predictions'),
    path('about/', views.about, name='about'),
    path('test/', views.test_view, name='test'),
]