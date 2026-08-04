from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

from .models import Usuario


@login_required
def dashboard(request):
    facturas = request.user.facturas.all()
    total_facturas = facturas.count()
    total_vendido = sum(factura.total for factura in facturas)

    context = {
        "total_facturas": total_facturas,
        "total_vendido": total_vendido,
    }
    return render(request, "dashboard.html", context)


def login_view(request):
    if request.user.is_authenticated:
        return redirect("usuarios:dashboard")

    next_url = request.POST.get("next") or request.GET.get("next") or ""

    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        password = request.POST.get("password", "")

        usuario = authenticate(request, username=username, password=password)
        if usuario is not None:
            login(request, usuario)
            messages.success(request, "Sesión iniciada correctamente")
            return redirect(next_url or "usuarios:dashboard")

        messages.error(request, "Usuario o contraseña incorrectos")

    return render(request, "auth/login.html", {"next": next_url})


def register_view(request):
    if request.user.is_authenticated:
        return redirect("usuarios:dashboard")

    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        email = request.POST.get("email", "").strip()
        password = request.POST.get("password", "")
        password_confirm = request.POST.get("password_confirm", "")

        if Usuario.objects.filter(username=username).exists():
            messages.error(request, "El usuario ya existe")
            return redirect("usuarios:register")

        if Usuario.objects.filter(email=email).exists():
            messages.error(request, "El email ya está registrado")
            return redirect("usuarios:register")

        if password != password_confirm:
            messages.error(request, "Las contraseñas no coinciden")
            return redirect("usuarios:register")

        usuario = Usuario(username=username, email=email, es_admin=False, activo=True)
        usuario.set_password(password)
        usuario.save()

        messages.success(request, "Registro exitoso. Por favor inicia sesión")
        return redirect("usuarios:login")

    return render(request, "auth/register.html")


@login_required
def logout_view(request):
    logout(request)
    messages.success(request, "Sesión cerrada correctamente")
    return redirect("usuarios:login")