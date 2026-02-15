from .views import PredictPrice
from rest_framework import routers
from django.urls import path, include


urlpatterns = [
    path('predict/', PredictPrice.as_view(), name='predict_price' ),
]