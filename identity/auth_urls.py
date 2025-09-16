from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView, TokenBlacklistView
from .auth_views import ForgotPasswordView, ResetPasswordView, LogoutView

urlpatterns = [
    path("login/", TokenObtainPairView.as_view(), name="token_obtain_pair"),      # CU1
    path("refresh/", TokenRefreshView.as_view(), name="token_refresh"),
    path("logout/", LogoutView.as_view(), name="logout"),                         # CU2
    path("forgot/", ForgotPasswordView.as_view(), name="forgot_password"),        # CU3
    path("reset/", ResetPasswordView.as_view(), name="reset_password"),
]
