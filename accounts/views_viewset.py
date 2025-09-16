from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import User
from .serializers import UserSerializer, UserCreateSerializer, UserUpdateSerializer
from .permissions import IsAdmin, IsSuperUser, IsOwnerOrAdmin



class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer

    # Permission control per action
    def get_permissions(self):
        if self.action == 'create':
            permission_classes = [IsAdmin | IsSuperUser]
        elif self.action == 'list':
            permission_classes = [IsAdmin | IsSuperUser]
        elif self.action in ['retrieve', 'update', 'partial_update']:
            permission_classes = [IsOwnerOrAdmin]
        elif self.action == 'destroy':
            permission_classes = [IsSuperUser]
        else:
            permission_classes = [IsOwnerOrAdmin]
        return [p() for p in permission_classes]

    # Different serializers per action
    def get_serializer_class(self):
        if self.action == 'create':
            return UserCreateSerializer
        if self.action in ['update', 'partial_update']:
            return UserUpdateSerializer
        return UserSerializer

    # Custom action: Current user profile
    @action(detail=False, methods=['get'])
    def me(self, request):
        serializer = UserSerializer(request.user)
        return Response(serializer.data)