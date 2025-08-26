from rest_framework import viewsets
from apps.users.models import User
from apps.users.serializers import UserSerializer
from permissions import RoleBasePermission
from rest_framework.response import Response
from apps.users.pagination import UserPagination

class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [RoleBasePermission]
    allowed_roles = ['admin']
    pagination_class = UserPagination

# Used for filtering users by role with pagination
'''
    def list(self, request, *args, **kwargs):
        queryset = self.get_queryset()
        
        role = request.query_params.get('role', None)
        if role:
            queryset = queryset.filter(role=role)
        
        page = self.paginate_queryset(queryset)
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response(serializer.data)

        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data, status=200)
'''