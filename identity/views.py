from rest_framework import viewsets
from .models import User, Role, Staff
from .serializers import RoleSerializer, UserCreateSerializer, UserDetailSerializer, StaffSerializer
from .permissions import HasRole, IsAdminOrReadOnly

class RoleViewSet(viewsets.ModelViewSet):
    queryset = Role.objects.all()
    serializer_class = RoleSerializer
    permission_classes = [IsAdminOrReadOnly]           # CU4

class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all().order_by("id")
    # Solo ADMIN crea/edita usuarios (CU7)
    class _P(HasRole): allowed_roles = ("ADMIN",)
    permission_classes = [_P]

    def get_serializer_class(self):
        if self.action in ["create", "update", "partial_update"]:
            return UserCreateSerializer
        return UserDetailSerializer

class StaffViewSet(viewsets.ModelViewSet):
    queryset = Staff.objects.select_related("user").all()
    serializer_class = StaffSerializer
    class _P(HasRole): allowed_roles = ("ADMIN",)
    permission_classes = [_P]                          # CU8