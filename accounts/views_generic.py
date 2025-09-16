from rest_framework import generics
from .models import User
from .serializers import UserSerializer, UserCreateSerializer, UserUpdateSerializer
from .permissions import IsAdmin, IsSuperUser, IsOwnerOrAdmin


# Create User
class UserCreateGeneric(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserCreateSerializer
    permission_classes = [IsAdmin | IsSuperUser]


# List Users
class UserListGeneric(generics.ListAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [IsAdmin | IsSuperUser]


# Retrieve / Update / Delete
class UserDetailGeneric(generics.RetrieveUpdateDestroyAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [IsOwnerOrAdmin]

    def get_serializer_class(self):
        if self.request.method in ['PUT', 'PATCH']:
            return UserUpdateSerializer
        if self.request.method == 'POST':
            return UserCreateSerializer
        return UserSerializer

    def perform_destroy(self, instance):
        # Delete sirf Superuser kar sakta hai
        if not self.request.user.is_superuser:
            from rest_framework.exceptions import PermissionDenied
            raise PermissionDenied("Only superuser can delete users")
        instance.delete()