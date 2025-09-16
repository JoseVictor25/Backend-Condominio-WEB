from django.db import models
from django.conf import settings

class Condominio(models.Model):
    nombre = models.CharField(max_length=100)
    direccion = models.CharField(max_length=200, blank=True)

class UnidadHabitacional(models.Model):
    condominio = models.ForeignKey(Condominio, on_delete=models.CASCADE, related_name="unidades")
    numero = models.CharField(max_length=20)
    tipo = models.CharField(max_length=20, default="DEPARTAMENTO")
    estado = models.CharField(max_length=20, default="ACTIVO")

    class Meta:
        unique_together = [("condominio","numero")]

class Propietario(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="propietario")
    estado = models.CharField(max_length=20, default="ACTIVO")

class Inquilino(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="inquilino")
    unidad = models.ForeignKey(UnidadHabitacional, on_delete=models.CASCADE, related_name="inquilinos")
    estado = models.CharField(max_length=20, default="ACTIVO")

class Residente(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="residente")
    unidad = models.ForeignKey(UnidadHabitacional, on_delete=models.CASCADE, related_name="residentes")
    parentesco = models.CharField(max_length=30, blank=True)  # Integrante/familiar