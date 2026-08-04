from functools import wraps

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.shortcuts import get_object_or_404, redirect, render

from .forms import AdminCreateForm, AdminUpdateForm
from .models import Admin


def user_can_manage_admins(user):
    if not user.is_authenticated or not user.is_active:
        return False

    return bool(
        getattr(user, "es_admin", False)
        or user.has_perm("administracion.manage_admin_module")
        or user.has_perm("administracion.view_admin")
    )


def admin_required(view_func):
    @wraps(view_func)
    @login_required
    def wrapper(request, *args, **kwargs):
        if not user_can_manage_admins(request.user):
            messages.error(request, "No tienes permiso para acceder a esta sección")
            return redirect("usuarios:dashboard")

        return view_func(request, *args, **kwargs)

    return wrapper


@admin_required
def lista_admins(request):
    admins = Admin.objects.select_related("usuario", "creado_por").order_by("nombre_completo", "id")
    return render(request, "administracion/lista_admins.html", {"admins": admins})


@admin_required
def agregar_admin(request):
    if request.method == "POST":
        form = AdminCreateForm(request.POST)
        if form.is_valid():
            usuario = form.cleaned_data["usuario"]

            with transaction.atomic():
                usuario.es_admin = True
                usuario.save(update_fields=["es_admin"])

                admin = Admin.objects.create(
                    usuario=usuario,
                    nombre_completo=form.cleaned_data["nombre_completo"],
                    telefono=form.cleaned_data["telefono"],
                    departamento=form.cleaned_data["departamento"],
                    creado_por=request.user,
                )

            messages.success(request, f"Administrador {admin.nombre_completo} agregado exitosamente")
            return redirect("administracion:lista_admins")
    else:
        form = AdminCreateForm()

    return render(request, "administracion/agregar_admin.html", {"form": form})


@admin_required
def editar_admin(request, admin_id):
    admin = get_object_or_404(Admin.objects.select_related("usuario"), pk=admin_id)

    if request.method == "POST":
        form = AdminUpdateForm(request.POST, instance=admin)
        if form.is_valid():
            form.save()
            messages.success(request, "Administrador actualizado exitosamente")
            return redirect("administracion:lista_admins")
    else:
        form = AdminUpdateForm(instance=admin)

    return render(request, "administracion/editar_admin.html", {"form": form, "admin": admin})


@admin_required
def eliminar_admin(request, admin_id):
    admin = get_object_or_404(Admin.objects.select_related("usuario"), pk=admin_id)

    if request.method != "POST":
        messages.error(request, "La eliminación de administradores requiere confirmación")
        return redirect("administracion:lista_admins")

    usuario = admin.usuario

    with transaction.atomic():
        admin.delete()
        usuario.es_admin = False
        usuario.save(update_fields=["es_admin"])

    messages.success(request, "Administrador eliminado exitosamente")
    return redirect("administracion:lista_admins")