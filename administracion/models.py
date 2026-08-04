from django.db import models
from django.utils import timezone


class Admin(models.Model):
    id = models.AutoField(primary_key=True)
    usuario = models.OneToOneField(
        "usuarios.Usuario",
        on_delete=models.CASCADE,
        related_name="admin_profile",
    )
    nombre_completo = models.CharField(max_length=255)
    telefono = models.CharField(max_length=20, blank=True, null=True)
    departamento = models.CharField(max_length=100, blank=True, null=True)
    fecha_creacion = models.DateTimeField(default=timezone.now)
    creado_por = models.ForeignKey(
        "usuarios.Usuario",
        on_delete=models.PROTECT,
        related_name="admins_creados",
        db_column="creado_por",
        blank=True,
        null=True,
    )

    class Meta:
        db_table = "admins"

    def __str__(self):
        return f"<Admin {self.nombre_completo}>"

