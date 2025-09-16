from rest_framework import serializers
from .models import Vehiculo, AccesoTag

class VehiculoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Vehiculo
        fields = ["id","unidad","placa","marca","modelo","color","propietario"]

class AccesoTagSerializer(serializers.ModelSerializer):
    class Meta:
        model = AccesoTag
        fields = ["id","codigo","tipo","estado","vehiculo","user"]
