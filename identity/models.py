from django.db import models
from django.contrib.auth.models import AbstractUser
from django.conf import settings

class Role(models.Model):
    name = models.CharField(max_length=50, unique=True)
    description = models.CharField(max_length=200, blank=True)

    def __str__(self):
        return self.name

class User(AbstractUser):
    # username, password, first_name, last_name, email ya vienen
    phone = models.CharField(max_length=20, blank=True)
    estado = models.CharField(max_length=20, default="ACTIVO")   # enum simple al inicio
    registro_facial = models.CharField(max_length=255, blank=True)  # referencia/ID biométrico
    roles = models.ManyToManyField(Role, related_name="users", blank=True)

    class Meta:
        db_table = "usuario"

class Staff(models.Model):
    """Personal del condominio (guardias, admin, mantenimiento administrativo)."""
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="staff")
    cargo = models.CharField(max_length=50, default="GUARDIA")
    horario_entrada = models.TimeField(null=True, blank=True)
    horario_salida = models.TimeField(null=True, blank=True)
    estado = models.CharField(max_length=20, default="ACTIVO")

    def __str__(self):
        return f"{self.cargo} - {self.user.username}"