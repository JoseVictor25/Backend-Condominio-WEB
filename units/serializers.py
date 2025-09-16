from rest_framework import serializers
from .models import Condominio, UnidadHabitacional, Propietario, Inquilino, Residente
from identity.serializers import UserDetailSerializer
from django.conf import settings
from identity.models import User

class CondominioSerializer(serializers.ModelSerializer):
    class Meta:
        model = Condominio
        fields = ["id","nombre","direccion"]

class UnidadSerializer(serializers.ModelSerializer):
    condominio = CondominioSerializer(read_only=True)
    condominio_id = serializers.PrimaryKeyRelatedField(source="condominio", queryset=Condominio.objects.all(), write_only=True)
    class Meta:
        model = UnidadHabitacional
        fields = ["id","condominio","condominio_id","numero","tipo","estado"]

class PropietarioSerializer(serializers.ModelSerializer):
    user = UserDetailSerializer(read_only=True)
    user_id = serializers.PrimaryKeyRelatedField(source="user", queryset=User.objects.all(), write_only=True)
    class Meta:
        model = Propietario
        fields = ["id","user","user_id","estado"]

class InquilinoSerializer(serializers.ModelSerializer):
    user = UserDetailSerializer(read_only=True)
    user_id = serializers.PrimaryKeyRelatedField(source="user", queryset=User.objects.all(), write_only=True)
    class Meta:
        model = Inquilino
        fields = ["id","user","user_id","unidad","estado"]

class ResidenteSerializer(serializers.ModelSerializer):
    user = UserDetailSerializer(read_only=True)
    user_id = serializers.PrimaryKeyRelatedField(source="user", queryset=User.objects.all(), write_only=True)
    class Meta:
        model = Residente
        fields = ["id","user","user_id","unidad","parentesco"]
