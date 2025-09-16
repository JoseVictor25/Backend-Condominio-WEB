from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter

from identity.views import RoleViewSet, UserViewSet, StaffViewSet
from units.views import UnidadViewSet, PropietarioViewSet, InquilinoViewSet, ResidenteViewSet
from mobility.views import VehiculoViewSet, AccesoTagViewSet

router = DefaultRouter()
# identity
router.register(r"roles", RoleViewSet, basename="roles")           # CU4
router.register(r"users", UserViewSet, basename="users")           # CU7
router.register(r"staff", StaffViewSet, basename="staff")          # CU8
# units
router.register(r"units", UnidadViewSet, basename="units")         # CU12
router.register(r"owners", PropietarioViewSet, basename="owners")  # CU9
router.register(r"tenants", InquilinoViewSet, basename="tenants")  # CU10
router.register(r"residents", ResidenteViewSet, basename="residents") # CU11
# mobility
router.register(r"vehicles", VehiculoViewSet, basename="vehicles") # CU14
router.register(r"tags", AccesoTagViewSet, basename="tags")        # CU16

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", include(router.urls)),
    path("api/auth/", include("identity.auth_urls")),               # CU1–CU3
]
