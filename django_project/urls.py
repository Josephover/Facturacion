from django.contrib import admin
from django.http import HttpResponse
from django.urls import include, path


def home(request):
    return HttpResponse("Django listo")


urlpatterns = [
    path("admin/", admin.site.urls),
    path("", home, name="home"),
    path("usuarios/", include("usuarios.urls")),
    path("administracion/", include("administracion.urls")),
    path("facturacion/", include("facturacion.urls")),
]
