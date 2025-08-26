from rest_framework.permissions import BasePermission

class IsNotAuthenticated(BasePermission):
    """
    Deny access if user is already authenticated.
    """
    def has_permission(self, request, view):
        return not (request.user and request.user.is_authenticated)