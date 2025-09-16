from django.contrib.auth.tokens import default_token_generator
from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
from django.utils.encoding import force_bytes
from django.contrib.auth import get_user_model
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, permissions
from rest_framework_simplejwt.tokens import RefreshToken

User = get_user_model()

class LogoutView(APIView):
    permission_classes = [permissions.IsAuthenticated]
    def post(self, request):
        # Blacklist refresh token (CU2)
        refresh = request.data.get("refresh")
        if not refresh:
            return Response({"detail":"refresh token requerido"}, status=400)
        try:
            token = RefreshToken(refresh)
            token.blacklist()
        except Exception:
            return Response({"detail":"token inválido"}, status=400)
        return Response(status=204)

class ForgotPasswordView(APIView):
    permission_classes = [permissions.AllowAny]
    def post(self, request):
        email_or_username = request.data.get("email") or request.data.get("username")
        user = User.objects.filter(email=email_or_username).first() or \
               User.objects.filter(username=email_or_username).first()
        if not user:
            return Response({"detail":"No existe usuario"}, status=404)
        uid = urlsafe_base64_encode(force_bytes(user.pk))
        token = default_token_generator.make_token(user)
        # Aquí normalmente envías email; por ahora devolvemos el payload (para pruebas)
        return Response({"uid": uid, "token": token}, status=200)

class ResetPasswordView(APIView):
    permission_classes = [permissions.AllowAny]
    def post(self, request):
        uid = request.data.get("uid")
        token = request.data.get("token")
        new_password = request.data.get("password")
        try:
            user_id = urlsafe_base64_decode(uid).decode()
            user = User.objects.get(pk=user_id)
        except Exception:
            return Response({"detail":"uid inválido"}, status=400)
        if not default_token_generator.check_token(user, token):
            return Response({"detail":"token inválido/expirado"}, status=400)
        user.set_password(new_password)
        user.save()
        return Response({"detail":"contraseña actualizada"}, status=200)
