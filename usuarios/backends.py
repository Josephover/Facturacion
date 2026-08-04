from django.contrib.auth.backends import BaseBackend

from .models import Usuario


class UsuarioBackend(BaseBackend):
    def authenticate(self, request, username=None, password=None, **kwargs):
        if not username or not password:
            return None

        try:
            usuario = Usuario.objects.get(username=username)
        except Usuario.DoesNotExist:
            return None

        if not usuario.activo:
            return None

        if usuario.check_password(password):
            return usuario

        return None

    def get_user(self, user_id):
        try:
            return Usuario.objects.get(pk=user_id, activo=True)
        except Usuario.DoesNotExist:
            return None