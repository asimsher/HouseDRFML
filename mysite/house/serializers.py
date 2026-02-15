from rest_framework import serializers
from .models import *
from .views import *


class HousePredictSerializer(serializers.ModelSerializer):
    class Meta:
        model = House
        fields = '__all__'