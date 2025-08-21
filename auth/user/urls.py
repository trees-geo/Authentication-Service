from django.urls import path
from .views import NewUserView, UserProfile
from rest_framework_simplejwt.views import (TokenObtainPairView, TokenRefreshView)

urlpatterns = [
    path('signup/', NewUserView.as_view(), name='sign_up_user'),
    path("login/", TokenObtainPairView.as_view(), name='token_access'),
    path('refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('profile/', UserProfile.as_view(), name='my_profile'),
]
