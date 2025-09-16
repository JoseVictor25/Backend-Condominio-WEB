from rest_framework import viewsets
from .models import Condominio, UnidadHabitacional, Propietario, Inquilino, Residente
from .serializers import CondominioSerializer, UnidadSerializer, PropietarioSerializer, InquilinoSerializer, ResidenteSerializer
from identity.permissions import HasRole

class _AdminOnly(HasRole): allowed_roles = ("ADMIN",)

class UnidadViewSet(viewsets.ModelViewSet):        # CU12
    queryset = UnidadHabitacional.objects.select_related("condominio").all()
    serializer_class = UnidadSerializer
    permission_classes = [_AdminOnly]

class PropietarioViewSet(viewsets.ModelViewSet):   # CU9
    queryset = Propietario.objects.select_related("user").all()
    serializer_class = PropietarioSerializer
    permission_classes = [_AdminOnly]

class InquilinoViewSet(viewsets.ModelViewSet):     # CU10
    queryset = Inquilino.objects.select_related("user","unidad").all()
    serializer_class = InquilinoSerializer
    permission_classes = [_AdminOnly]

class ResidenteViewSet(viewsets.ModelViewSet):     # CU11
    queryset = Residente.objects.select_related("user","unidad").all()
    serializer_class = ResidenteSerializer
    permission_classes = [_AdminOnly]
