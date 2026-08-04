from django.urls import path

from . import views


app_name = "administracion"


urlpatterns = [
	path("lista/", views.lista_admins, name="lista_admins"),
	path("agregar/", views.agregar_admin, name="agregar_admin"),
	path("editar/<int:admin_id>/", views.editar_admin, name="editar_admin"),
	path("eliminar/<int:admin_id>/", views.eliminar_admin, name="eliminar_admin"),
]
