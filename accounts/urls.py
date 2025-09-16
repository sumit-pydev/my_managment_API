from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

# import all views
from . import views_fbv, views_cbv, views_generic
from .views_viewset import UserViewSet

# Router for ViewSet
router = DefaultRouter()
router.register(r'users', UserViewSet, basename='user')

urlpatterns = [
    # ================= JWT Auth =================
    path('token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    # ================= FBV =================
    path('fbv/users/', views_fbv.list_users_fbv, name='fbv-users-list'),
    path('fbv/users/create/', views_fbv.create_user_fbv, name='fbv-users-create'),
    path('fbv/users/<int:pk>/', views_fbv.retrieve_user_fbv, name='fbv-users-detail'),
    path('fbv/users/<int:pk>/update/', views_fbv.update_user_fbv, name='fbv-users-update'),
    path('fbv/users/<int:pk>/delete/', views_fbv.delete_user_fbv, name='fbv-users-delete'),

    # ================= CBV =================
    path('cbv/users/', views_cbv.UserListCBV.as_view(), name='cbv-users-list'),
    path('cbv/users/create/', views_cbv.UserCreateCBV.as_view(), name='cbv-users-create'),
    path('cbv/users/<int:pk>/', views_cbv.UserDetailCBV.as_view(), name='cbv-users-detail'),

    # ================= Generic Views =================
    path('generic/users/', views_generic.UserListGeneric.as_view(), name='generic-users-list'),
    path('generic/users/create/', views_generic.UserCreateGeneric.as_view(), name='generic-users-create'),
    path('generic/users/<int:pk>/', views_generic.UserDetailGeneric.as_view(), name='generic-users-detail'),

    # ================= ViewSet (Router) =================
    path('viewset/', include(router.urls)),
]
