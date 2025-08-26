from rest_framework import generics

from apps.users.serializers import RegisterSerializer
from permissions.is_not_authenticated import IsNotAuthenticated

class RegisterView(generics.CreateAPIView):
    serializer_class = RegisterSerializer
    permission_classes = [IsNotAuthenticated]  