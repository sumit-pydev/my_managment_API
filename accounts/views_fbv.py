from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework import status
from .models import User
from .serializers import UserSerializer, UserCreateSerializer, UserUpdateSerializer
from .permissions import IsAdmin, IsSuperUser, IsOwnerOrAdmin


@api_view(['POST'])
@permission_classes([IsAdmin|IsSuperUser])
def create_user_fbv(request):
    serializer = UserCreateSerializer(data=request.data)
    if serializer.is_valid():
        user = serializer.save()
        return Response(UserSerializer(user).data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
@permission_classes([IsAdmin|IsSuperUser])
def list_users_fbv(request):
    users = User.objects.all()
    serializer = UserSerializer(users, many=True)
    return Response(serializer.data)


@api_view(['GET'])
@permission_classes([IsOwnerOrAdmin])
def retrieve_user_fbv(request, pk):
    try:
        user = User.objects.get(pk=pk)
    except User.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)
    # object permission
    perm = IsOwnerOrAdmin()
    if not perm.has_object_permission(request, None, user):
        return Response(status=status.HTTP_403_FORBIDDEN)
    return Response(UserSerializer(user).data)


@api_view(['PUT', 'PATCH'])
@permission_classes([IsOwnerOrAdmin])
def update_user_fbv(request, pk):
    try:
        user = User.objects.get(pk=pk)
    except User.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)
    perm = IsOwnerOrAdmin()
    if not perm.has_object_permission(request, None, user):
        return Response(status=status.HTTP_403_FORBIDDEN)
    serializer = UserUpdateSerializer(user, data=request.data, partial=('PATCH'==request.method))
    if serializer.is_valid():
        serializer.save()
        return Response(UserSerializer(user).data)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['DELETE'])
@permission_classes([IsSuperUser])
def delete_user_fbv(request, pk):
    try:
        user = User.objects.get(pk=pk)
    except User.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)
    user.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)