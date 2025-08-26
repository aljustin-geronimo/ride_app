from rest_framework.permissions import BasePermission

class RoleBasePermission(BasePermission):
    """
    Reads allowed roles from the view: view.allowed_roles
    """
    def has_permission(self, request, view):
        allowed_roles = getattr(view, 'allowed_roles', [])
        return bool(
            request.user
            and request.user.is_authenticated
            and getattr(request.user, 'role', None) in allowed_roles
        )