# academics_app/permissions.py
from rest_framework import permissions

class IsProfessorOrAdminOrReadOnly(permissions.BasePermission):
    """
    - SAFE_METHODS (GET, HEAD, OPTIONS): allowed to everyone (including students)
    - Non-safe methods (POST, PUT, PATCH, DELETE): allowed only for users with
      role == "professor" or staff/superuser.
    """
    def has_permission(self, request, view):
        # Allow read-only for everyone
        if request.method in permissions.SAFE_METHODS:
            return True

        user = request.user
        if not user or not user.is_authenticated:
            return False

        # allow staff/superuser OR professor role
        if getattr(user, "is_staff", False) or getattr(user, "is_superuser", False):
            return True

        return getattr(user, "role", None) == "professor"
