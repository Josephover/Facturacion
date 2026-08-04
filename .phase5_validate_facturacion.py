import os
from uuid import uuid4

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "django_project.settings")

import django  # noqa: E402

django.setup()

from django.test import Client  # noqa: E402
from django.db import connection  # noqa: E402
from usuarios.models import Usuario  # noqa: E402
from facturacion.models import Factura  # noqa: E402

username = f"fase5_{uuid4().hex[:8]}"
email = f"{username}@example.com"
user = Usuario(username=username, email=email)
user.set_password("Pass12345!")
user.save()

client = Client()
client.defaults["HTTP_HOST"] = "localhost"
session = client.session
session["_auth_user_id"] = str(user.pk)
session["_auth_user_backend"] = "usuarios.backends.UsuarioBackend"
session["_auth_user_hash"] = user.get_session_auth_hash()
session.save()

created_factura_id = None
created_numero = None

try:
    create_response = client.post(
        "/facturacion/crear/",
        data={
            "cliente_nombre": "Cliente Prueba",
            "cliente_email": "cliente@example.com",
            "cliente_telefono": "0999999999",
            "cliente_direccion": "Calle 1",
            "cliente_ruc": "1234567890",
            "notas": "Nota inicial",
            "descripcion[]": ["Producto A", "Producto B"],
            "cantidad[]": ["2", "1"],
            "precio[]": ["10", "30"],
        },
        HTTP_HOST="localhost",
        follow=True,
    )
    assert create_response.status_code == 200, create_response.status_code
    factura = Factura.objects.get(usuario=user)
    created_factura_id = factura.id
    created_numero = factura.numero_factura
    assert factura.numero_factura in create_response.content.decode("utf-8")
    assert abs(factura.subtotal - 50.0) < 0.001, factura.subtotal
    assert abs(factura.impuesto - 6.0) < 0.001, factura.impuesto
    assert abs(factura.total - 56.0) < 0.001, factura.total

    list_response = client.get("/facturacion/lista/?estado=todas", HTTP_HOST="localhost")
    assert list_response.status_code == 200
    list_html = list_response.content.decode("utf-8")
    assert factura.numero_factura in list_html
    assert "Cliente Prueba" in list_html

    detail_response = client.get(f"/facturacion/detalle/{factura.id}/", HTTP_HOST="localhost")
    assert detail_response.status_code == 200
    detail_html = detail_response.content.decode("utf-8")
    assert "Producto A" in detail_html

    edit_response = client.post(
        f"/facturacion/editar/{factura.id}/",
        data={
            "cliente_nombre": "Cliente Editado",
            "cliente_email": "editado@example.com",
            "cliente_telefono": "0888888888",
            "cliente_direccion": "Calle 2",
            "cliente_ruc": "0987654321",
            "notas": "Nota editada",
            "descripcion[]": ["Servicio X", "Servicio Y"],
            "cantidad[]": ["3", "2"],
            "precio[]": ["5", "20"],
        },
        HTTP_HOST="localhost",
        follow=True,
    )
    assert edit_response.status_code == 200
    factura.refresh_from_db()
    assert factura.cliente_nombre == "Cliente Editado"
    assert abs(factura.subtotal - 55.0) < 0.001, factura.subtotal
    assert abs(factura.impuesto - 6.6) < 0.001, factura.impuesto
    assert abs(factura.total - 61.6) < 0.001, factura.total
    assert factura.items.count() == 2

    state_response = client.get(f"/facturacion/cambiar-estado/{factura.id}/pagada/", HTTP_HOST="localhost", follow=True)
    assert state_response.status_code == 200
    factura.refresh_from_db()
    assert factura.estado == "pagada"

    delete_response = client.get(f"/facturacion/eliminar/{factura.id}/", HTTP_HOST="localhost", follow=True)
    assert delete_response.status_code == 200
    assert not Factura.objects.filter(pk=factura.id).exists()

    print(
        {
            "created": True,
            "edited": True,
            "state_changed": True,
            "deleted": True,
            "numero_factura": created_numero,
            "factura_id": created_factura_id,
        }
    )
finally:
    Factura.objects.filter(usuario=user).delete()
    with connection.cursor() as cursor:
        cursor.execute("DELETE FROM usuarios WHERE id = %s", [user.id])
