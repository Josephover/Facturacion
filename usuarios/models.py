from django.db import models
from django.utils import timezone


class Usuario(models.Model):
    id = models.AutoField(primary_key=True)
    username = models.CharField(max_length=80, unique=True)
    email = models.CharField(max_length=120, unique=True)
    password_hash = models.CharField(max_length=255)
    es_admin = models.BooleanField(default=False)
    activo = models.BooleanField(default=True)
    fecha_creacion = models.DateTimeField(default=timezone.now)

    class Meta:
        db_table = "usuarios"

    def __str__(self):
        return f"<Usuario {self.username}>"

