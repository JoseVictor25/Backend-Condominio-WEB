from rest_framework.permissions import BasePermission, SAFE_METHODS

def user_has_role(user, *roles):
    return user.is_superuser or user.roles.filter(name__in=roles).exists()

class IsAdminOrReadOnly(BasePermission):
    def has_permission(self, request, view):
        if request.method in SAFE_METHODS:
            return request.user and request.user.is_authenticated
        return request.user and request.user.is_authenticated and user_has_role(request.user, "ADMIN")

class HasRole(BasePermission):
    """Usa en cada ViewSet para operaciones sensibles."""
    allowed_roles = ()

    def has_permission(self, request, view):
        if request.method in SAFE_METHODS:
            return request.user and request.user.is_authenticated
        if not request.user or not request.user.is_authenticated:
            return False
        return user_has_role(request.user, *self.allowed_roles)
