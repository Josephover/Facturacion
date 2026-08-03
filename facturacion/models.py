from django.db import models
from django.utils import timezone


class Factura(models.Model):
    id = models.AutoField(primary_key=True)
    numero_factura = models.CharField(max_length=50, unique=True)
    usuario = models.ForeignKey(
        "usuarios.Usuario",
        on_delete=models.CASCADE,
        related_name="facturas",
    )
    cliente_nombre = models.CharField(max_length=255)
    cliente_email = models.CharField(max_length=120, blank=True, null=True)
    cliente_telefono = models.CharField(max_length=20, blank=True, null=True)
    cliente_direccion = models.TextField(blank=True, null=True)
    cliente_ruc = models.CharField(max_length=50, blank=True, null=True)
    subtotal = models.FloatField(default=0)
    impuesto = models.FloatField(default=0)
    total = models.FloatField(default=0)
    notas = models.TextField(blank=True, null=True)
    fecha_emision = models.DateTimeField(default=timezone.now)
    fecha_vencimiento = models.DateTimeField(blank=True, null=True)
    estado = models.CharField(max_length=20, default="pendiente")

    class Meta:
        db_table = "facturas"

    def calcular_totales(self):
        self.subtotal = sum(item.subtotal for item in self.items.all())
        self.impuesto = self.subtotal * 0.12
        self.total = self.subtotal + self.impuesto

    def __str__(self):
        return f"<Factura {self.numero_factura}>"


class ItemFactura(models.Model):
    id = models.AutoField(primary_key=True)
    factura = models.ForeignKey(
        "facturacion.Factura",
        on_delete=models.CASCADE,
        related_name="items",
    )
    descripcion = models.CharField(max_length=255)
    cantidad = models.FloatField()
    precio_unitario = models.FloatField()
    subtotal = models.FloatField()

    class Meta:
        db_table = "items_factura"

    def calcular_subtotal(self):
        self.subtotal = self.cantidad * self.precio_unitario

    def __str__(self):
        return f"<ItemFactura {self.descripcion}>"

