from django.db import models
from django.conf import settings
from units.models import UnidadHabitacional


class Vehiculo(models.Model):
    unidad = models.ForeignKey(UnidadHabitacional, on_delete=models.SET_NULL, null=True, related_name="vehiculos")
    placa = models.CharField(max_length=15, unique=True)
    marca = models.CharField(max_length=30, blank=True)
    modelo = models.CharField(max_length=30, blank=True)
    color = models.CharField(max_length=20, blank=True)
    propietario = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, related_name="vehiculos")

class AccesoTag(models.Model):
    TIPO = [("QR","QR"),("RFID","RFID")]
    codigo = models.CharField(max_length=64, unique=True)
    tipo = models.CharField(max_length=10, choices=TIPO, default="QR")
    estado = models.CharField(max_length=20, default="ACTIVO")
    vehiculo = models.OneToOneField(Vehiculo, on_delete=models.SET_NULL, null=True, blank=True, related_name="tag")
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, related_name="tags")