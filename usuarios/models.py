from django.db import models
from django.utils.crypto import salted_hmac
from django.utils import timezone
from werkzeug.security import check_password_hash, generate_password_hash


class Usuario(models.Model):
    id = models.AutoField(primary_key=True)
    username = models.CharField(max_length=80, unique=True)
    email = models.CharField(max_length=120, unique=True)
    password_hash = models.CharField(max_length=255)
    es_admin = models.BooleanField(default=False)
    activo = models.BooleanField(default=True)
    last_login = models.DateTimeField(blank=True, null=True)
    fecha_creacion = models.DateTimeField(default=timezone.now)

    class Meta:
        db_table = "usuarios"

    @property
    def is_authenticated(self):
        return True

    @property
    def is_anonymous(self):
        return False

    @property
    def is_active(self):
        return self.activo

    @property
    def is_staff(self):
        return self.es_admin

    def get_username(self):
        return self.username

    def get_full_name(self):
        return self.username

    def get_short_name(self):
        return self.username

    def set_password(self, raw_password):
        self.password_hash = generate_password_hash(raw_password)

    def check_password(self, raw_password):
        return check_password_hash(self.password_hash, raw_password)

    def get_session_auth_hash(self):
        return salted_hmac("usuarios.Usuario.get_session_auth_hash", self.password_hash).hexdigest()

    def has_perm(self, perm, obj=None):
        return self.es_admin

    def has_module_perms(self, app_label):
        return self.es_admin

    def __str__(self):
        return f"<Usuario {self.username}>"

