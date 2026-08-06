import os

from django.conf import settings
from django.db import transaction
from django.utils import timezone

from app.utils.pdf_generator import generar_pdf_factura

from .models import Factura, ItemFactura

ESTADOS_FACTURA = ("pendiente", "pagada", "cancelada")


def obtener_directorio_pdfs():
    pdf_folder = getattr(settings, "PDF_STORAGE_DIR", settings.BASE_DIR / "pdfs")
    os.makedirs(pdf_folder, exist_ok=True)
    return pdf_folder


def generar_pdf_de_factura(factura, usuario):
    return generar_pdf_factura(factura, usuario, pdf_folder=str(obtener_directorio_pdfs()))


def generar_numero_factura():
    ultima_factura = Factura.objects.order_by("-id").first()
    numero = (ultima_factura.id + 1) if ultima_factura else 1
    return f"FAC-{timezone.now().strftime('%Y%m%d')}-{numero:06d}"


def obtener_facturas_por_usuario(usuario, estado="todas"):
    facturas = Factura.objects.filter(usuario=usuario)
    if estado != "todas":
        facturas = facturas.filter(estado=estado)
    return facturas.order_by("-fecha_emision")


def extraer_items_de_post(post_data):
    descripciones = post_data.getlist("descripcion[]")
    cantidades = post_data.getlist("cantidad[]")
    precios = post_data.getlist("precio[]")

    items = []
    for descripcion, cantidad, precio in zip(descripciones, cantidades, precios):
        if descripcion and cantidad and precio:
            items.append(
                {
                    "descripcion": descripcion,
                    "cantidad": float(cantidad),
                    "precio_unitario": float(precio),
                }
            )
    return items


def _construir_factura_desde_data(factura, datos_factura, items_data):
    factura.cliente_nombre = datos_factura.get("cliente_nombre")
    factura.cliente_email = datos_factura.get("cliente_email")
    factura.cliente_telefono = datos_factura.get("cliente_telefono")
    factura.cliente_direccion = datos_factura.get("cliente_direccion")
    factura.cliente_ruc = datos_factura.get("cliente_ruc")
    factura.notas = datos_factura.get("notas")
    factura.save()

    factura.items.all().delete()

    for item_data in items_data:
        item = ItemFactura(
            factura=factura,
            descripcion=item_data["descripcion"],
            cantidad=item_data["cantidad"],
            precio_unitario=item_data["precio_unitario"],
        )
        item.calcular_subtotal()
        item.save()

    factura.calcular_totales()
    factura.save(update_fields=["subtotal", "impuesto", "total"])
    return factura


@transaction.atomic
def crear_factura_para_usuario(usuario, datos_factura, items_data):
    factura = Factura.objects.create(
        numero_factura=generar_numero_factura(),
        usuario=usuario,
        cliente_nombre=datos_factura.get("cliente_nombre"),
        cliente_email=datos_factura.get("cliente_email"),
        cliente_telefono=datos_factura.get("cliente_telefono"),
        cliente_direccion=datos_factura.get("cliente_direccion"),
        cliente_ruc=datos_factura.get("cliente_ruc"),
        notas=datos_factura.get("notas"),
    )
    return _construir_factura_desde_data(factura, datos_factura, items_data)


@transaction.atomic
def actualizar_factura_existente(factura, datos_factura, items_data):
    return _construir_factura_desde_data(factura, datos_factura, items_data)


@transaction.atomic
def cambiar_estado_factura(factura, nuevo_estado):
    if nuevo_estado not in ESTADOS_FACTURA:
        raise ValueError("Estado inválido")

    factura.estado = nuevo_estado
    factura.save(update_fields=["estado"])
    return factura


@transaction.atomic
def eliminar_factura(factura):
    numero_factura = factura.numero_factura
    factura.delete()
    return numero_factura
