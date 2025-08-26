from rest_framework.permissions import BasePermission

class DynamicRoleBasePermission(BasePermission):
    
    role_map = {} 

    def has_permission(self, request, view):
        action = view.action
        allowed_roles = getattr(view, 'action_roles', {}).get(action, [])
        return hasattr(request.user, 'role') and request.user.role in allowed_roles