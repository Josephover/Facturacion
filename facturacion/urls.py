from django.urls import path

from . import views

app_name = "facturacion"

urlpatterns = [
	path("lista/", views.lista_facturas, name="lista_facturas"),
	path("crear/", views.crear_factura, name="crear_factura"),
	path("detalle/<int:factura_id>/", views.detalle_factura, name="detalle_factura"),
	path("descargar-pdf/<int:factura_id>/", views.descargar_pdf_factura, name="descargar_pdf"),
	path("editar/<int:factura_id>/", views.editar_factura, name="editar_factura"),
	path("cambiar-estado/<int:factura_id>/<str:estado>/", views.cambiar_estado, name="cambiar_estado"),
	path("eliminar/<int:factura_id>/", views.eliminar_factura_view, name="eliminar_factura"),
]