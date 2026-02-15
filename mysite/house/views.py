from django.shortcuts import render
from rest_framework import viewsets, generics, status, views
from django.conf import settings
from rest_framework.response import Response
import os
import joblib
from .serializers import *

model_path = os.path.join(settings.BASE_DIR, 'model.pkl')
model = joblib.load(model_path)


scaler_path = os.path.join(settings.BASE_DIR, 'scaler.pkl')
scaler = joblib.load(scaler_path)

Neighborhoods = [
    'Blueste', 'BrDale', 'BrkSide', 'ClearCr', 'CollgCr', 'Crawfor', 'Edwards',
    'Gilbert', 'IDOTRR', 'MeadowV', 'Mitchel', 'NAmes', 'NPKVill', 'NWAm es',
    'NoRidge', 'NridgHt', 'OldTown', 'SWISU', 'Sawyer', 'SawyerW', 'Somerst',
    'StoneBr', 'Timber', 'Veenker'
]


class PredictPrice(views.APIView):
    def post(self, request):
        serializer = HousePredictSerializer(data=request.data)
        if serializer.is_valid():
            data = serializer.validated_data
            new_neighborhood = data.get('Neighborhood')
            neighborhood1_0 = [1 if new_neighborhood == name else 0 for name in Neighborhoods]

            features = [data['GrLivArea'],
                        data['YearBuilt'],
                        data['GarageCars'],
                        data['TotalBsmtSF'],
                        data['FullBath'],
                        data['OverallQual']
                        ] + neighborhood1_0
            scaled_data = scaler.transform([features])
            pred = model.predict(scaled_data)[0]
            house = serializer.save(predicted_price=round(pred))
            return Response({'Predict Price': round(pred),
                            'data': HousePredictSerializer(house).data}, status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
