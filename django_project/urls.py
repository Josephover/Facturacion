from django.contrib import admin
from django.shortcuts import redirect
from django.urls import include, path


def home(request):
    if request.user.is_authenticated:
        return redirect("usuarios:dashboard")
    return redirect("usuarios:login")


urlpatterns = [
    path("admin/", admin.site.urls),
    path("", home, name="home"),
    path("usuarios/", include("usuarios.urls")),
    path("administracion/", include("administracion.urls")),
    path("facturacion/", include("facturacion.urls")),
]
