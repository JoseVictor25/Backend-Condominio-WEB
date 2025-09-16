from rest_framework import viewsets
from identity.permissions import HasRole
from .models import Vehiculo, AccesoTag
from .serializers import VehiculoSerializer, AccesoTagSerializer

class _AdminOrGuard(HasRole): allowed_roles = ("ADMIN","GUARDIA")

class VehiculoViewSet(viewsets.ModelViewSet):      # CU14
    queryset = Vehiculo.objects.all()
    serializer_class = VehiculoSerializer
    permission_classes = [_AdminOrGuard]

class AccesoTagViewSet(viewsets.ModelViewSet):     # CU16
    queryset = AccesoTag.objects.all()
    serializer_class = AccesoTagSerializer
    permission_classes = [_AdminOrGuard]
