from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import FileResponse
from django.shortcuts import get_object_or_404, redirect, render

from .models import Factura
from .services import (
    ESTADOS_FACTURA,
    actualizar_factura_existente,
    cambiar_estado_factura,
    crear_factura_para_usuario,
    eliminar_factura,
    extraer_items_de_post,
    generar_pdf_de_factura,
    obtener_facturas_por_usuario,
)


@login_required
def lista_facturas(request):
    estado = request.GET.get("estado", "todas")
    facturas = obtener_facturas_por_usuario(request.user, estado)
    return render(request, "facturacion/lista_facturas.html", {"facturas": facturas, "estado": estado})


@login_required
def crear_factura(request):
    if request.method == "POST":
        factura = crear_factura_para_usuario(
            request.user,
            request.POST,
            extraer_items_de_post(request.POST),
        )
        messages.success(request, f"Factura {factura.numero_factura} creada exitosamente")
        return redirect("facturacion:detalle_factura", factura_id=factura.id)

    return render(request, "facturacion/crear_factura.html")


@login_required
def detalle_factura(request, factura_id):
    factura = get_object_or_404(Factura, pk=factura_id)

    if factura.usuario_id != request.user.id:
        messages.error(request, "No tienes permiso para ver esta factura")
        return redirect("facturacion:lista_facturas")

    return render(request, "facturacion/detalle_factura.html", {"factura": factura, "estados_factura": ESTADOS_FACTURA})


@login_required
def descargar_pdf_factura(request, factura_id):
    factura = get_object_or_404(Factura, pk=factura_id)

    if factura.usuario_id != request.user.id:
        messages.error(request, "No tienes permiso para descargar esta factura")
        return redirect("facturacion:lista_facturas")

    pdf_path = generar_pdf_de_factura(factura, request.user)
    pdf_file = open(pdf_path, "rb")
    response = FileResponse(
        pdf_file,
        as_attachment=True,
        filename=f"{factura.numero_factura}.pdf",
        content_type="application/pdf",
    )
    return response


@login_required
def editar_factura(request, factura_id):
    factura = get_object_or_404(Factura, pk=factura_id)

    if factura.usuario_id != request.user.id:
        messages.error(request, "No tienes permiso para editar esta factura")
        return redirect("facturacion:lista_facturas")

    if factura.estado == "pagada":
        messages.error(request, "No puedes editar una factura pagada")
        return redirect("facturacion:detalle_factura", factura_id=factura.id)

    if request.method == "POST":
        factura = actualizar_factura_existente(
            factura,
            request.POST,
            extraer_items_de_post(request.POST),
        )
        messages.success(request, "Factura actualizada exitosamente")
        return redirect("facturacion:detalle_factura", factura_id=factura.id)

    return render(request, "facturacion/editar_factura.html", {"factura": factura})


@login_required
def cambiar_estado(request, factura_id, estado):
    factura = get_object_or_404(Factura, pk=factura_id)

    if factura.usuario_id != request.user.id:
        messages.error(request, "No tienes permiso para modificar esta factura")
        return redirect("facturacion:lista_facturas")

    try:
        cambiar_estado_factura(factura, estado)
    except ValueError:
        messages.error(request, "Estado inválido")
        return redirect("facturacion:detalle_factura", factura_id=factura.id)

    messages.success(request, f"Estado de la factura cambiado a {estado}")
    return redirect("facturacion:detalle_factura", factura_id=factura.id)


@login_required
def eliminar_factura_view(request, factura_id):
    factura = get_object_or_404(Factura, pk=factura_id)

    if factura.usuario_id != request.user.id:
        messages.error(request, "No tienes permiso para eliminar esta factura")
        return redirect("facturacion:lista_facturas")

    numero_factura = eliminar_factura(factura)
    messages.success(request, f"Factura {numero_factura} eliminada correctamente")
    return redirect("facturacion:lista_facturas")
