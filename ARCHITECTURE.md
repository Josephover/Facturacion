# Análisis técnico de arquitectura para migración Flask → Django

## Resumen del sistema

Este proyecto es un sistema de facturación web desarrollado en Python con Flask y Flask-SQLAlchemy. Su arquitectura sigue un patrón simple de MVC/Blueprints, con separación entre:

- modelos de datos
- controladores (blueprints)
- plantillas HTML
- utilidades para generación de PDF
- configuración de la aplicación

La aplicación permite:

- autenticación de usuarios
- registro y login
- gestión de administradores
- creación, edición y visualización de facturas
- cambio de estado de facturas
- descarga de facturas en PDF

## Árbol de carpetas

```text
Facturacion/
├── app/
│   ├── __init__.py
│   ├── config.py
│   ├── controllers/
│   │   ├── __init__.py
│   │   ├── admin_controller.py
│   │   ├── auth_controller.py
│   │   └── factura_controller.py
│   ├── models/
│   │   ├── __init__.py
│   │   ├── admin.py
│   │   ├── factura.py
│   │   ├── item_factura.py
│   │   └── usuario.py
│   ├── static/
│   │   ├── css/
│   │   │   └── style.css
│   │   └── js/
│   │       └── script.js
│   ├── templates/
│   │   ├── base.html
│   │   ├── dashboard.html
│   │   ├── admin/
│   │   │   ├── agregar_admin.html
│   │   │   └── lista_admins.html
│   │   ├── auth/
│   │   │   ├── login.html
│   │   │   └── register.html
│   │   └── factura/
│   │       ├── crear_factura.html
│   │       ├── detalle_factura.html
│   │       ├── editar_factura.html
│   │       └── lista_facturas.html
│   └── utils/
│       └── pdf_generator.py
├── instance/
├── pdfs/
├── install.bat
├── install.sh
├── README.md
├── requirements.txt
├── run.py
└── PROYECTO_COMPLETADO.md
```

## Módulos existentes

### 1. Aplicación principal
- Archivo: app/__init__.py
- Responsabilidad: crear la aplicación Flask, inicializar extensiones, registrar blueprints y definir la ruta raíz.
- Componentes principales:
  - SQLAlchemy
  - Flask-Login
  - Blueprints de autenticación, administración y facturas

### 2. Configuración
- Archivo: app/config.py
- Responsabilidad: definir configuración base de la aplicación.
- Configuración actual:
  - base de datos SQLite local
  - secret key
  - cookies de sesión
  - modo desarrollo/producción

### 3. Controlador de autenticación
- Archivo: app/controllers/auth_controller.py
- Responsabilidad: login, logout, registro y dashboard.
- Funcionalidades:
  - login con credenciales de usuario
  - registro de nuevos usuarios
  - redirección al dashboard
  - cierre de sesión

### 4. Controlador de administración
- Archivo: app/controllers/admin_controller.py
- Responsabilidad: gestión de administradores.
- Funcionalidades:
  - listar administradores
  - agregar administradores
  - editar administradores
  - eliminar administradores
  - validación de permisos por rol

### 5. Controlador de facturación
- Archivo: app/controllers/factura_controller.py
- Responsabilidad: CRUD de facturas y generación de PDF.
- Funcionalidades:
  - listar facturas por usuario y estado
  - crear facturas con múltiples items
  - ver detalle de factura
  - editar factura
  - descargar PDF
  - cambiar estado
  - eliminar factura

### 6. Modelos de datos
- Archivos:
  - app/models/usuario.py
  - app/models/admin.py
  - app/models/factura.py
  - app/models/item_factura.py
- Responsabilidad: representar entidades persistentes y relaciones SQLAlchemy.

### 7. Utilidades
- Archivo: app/utils/pdf_generator.py
- Responsabilidad: generar documentos PDF con ReportLab.

### 8. Vistas y plantillas
- Carpeta: app/templates/
- Responsabilidad: interfaz de usuario en HTML renderizada por Flask.

### 9. Recursos estáticos
- Carpeta: app/static/
- Responsabilidad: CSS y JS para la interfaz.

## Cómo se comunican entre sí

La comunicación actual es principalmente de este tipo:

1. El archivo app/__init__.py inicializa la app y registra los blueprints.
2. Cada blueprint usa los modelos SQLAlchemy para leer o modificar datos.
3. Los controladores renderizan plantillas HTML y pasan contexto.
4. La generación de PDF se ejecuta desde factura_controller.py usando pdf_generator.py.
5. La autenticación se apoya en Flask-Login y en el modelo Usuario.

### Dependencia general

- app/__init__.py → depende de controllers, models y config
- auth_controller.py → depende de Usuario y de app/__init__.py (db, login)
- admin_controller.py → depende de Usuario, Admin y db
- factura_controller.py → depende de Factura, ItemFactura, pdf_generator y db
- pdf_generator.py → depende de la instancia de factura y usuario, no de modelos adicionales

## Flujo de autenticación

1. El usuario accede a /auth/login.
2. El controlador auth_controller.login valida el usuario en la base de datos.
3. Si las credenciales son correctas y el usuario está activo, se inicia sesión con Flask-Login.
4. El usuario queda autenticado para las rutas protegidas.
5. El middleware de Flask-Login protege rutas con @login_required.
6. El panel principal se sirve desde /auth/dashboard.
7. El logout se realiza en /auth/logout.

### Puntos clave

- El usuario se identifica con username y email.
- La contraseña se almacena como hash usando Werkzeug.
- El rol de administrador se determina con es_admin.
- El controlador de administración valida permisos en cada petición.

## Flujo de facturación

1. El usuario accede a /factura/crear.
2. El controlador recupera los datos del formulario.
3. Se genera un número de factura único.
4. Se crean los objetos Factura e ItemFactura.
5. Se calculan subtotal, impuesto (12%) y total.
6. La factura se guarda en la base de datos.
7. El usuario puede ver el detalle en /factura/detalle/<id>.
8. Puede editarla, cambiar de estado o descargarla como PDF.

### Lógica de negocio actual

- La factura tiene un cliente con datos básicos.
- Cada factura puede tener múltiples items.
- El subtotal se calcula como suma de subtotales de items.
- El impuesto se calcula como 12% del subtotal.
- El total se calcula como subtotal + impuesto.
- El estado puede ser pendiente, pagada o cancelada.

## Modelo de datos

### Usuario
Atributos:
- id
- username
- email
- password_hash
- es_admin
- activo
- fecha_creacion

Relaciones:
- una colección de facturas
- un perfil de administrador opcional

### Admin
Atributos:
- id
- usuario_id
- nombre_completo
- telefono
- departamento
- fecha_creacion
- creado_por

Relaciones:
- relación con Usuario por usuario_id
- relación con Usuario por creado_por

### Factura
Atributos:
- id
- numero_factura
- usuario_id
- cliente_nombre
- cliente_email
- cliente_telefono
- cliente_direccion
- cliente_ruc
- subtotal
- impuesto
- total
- notas
- fecha_emision
- fecha_vencimiento
- estado

Relaciones:
- pertenece a un usuario
- tiene muchos items

### ItemFactura
Atributos:
- id
- factura_id
- descripcion
- cantidad
- precio_unitario
- subtotal

Relaciones:
- pertenece a una factura

## Rutas Flask existentes

### Rutas base
- / → redirige a login o dashboard

### Rutas de autenticación
- /auth/login
- /auth/register
- /auth/logout
- /auth/dashboard

### Rutas de administración
- /admin/lista
- /admin/agregar
- /admin/editar/<int:admin_id>
- /admin/eliminar/<int:admin_id>

### Rutas de facturación
- /factura/lista
- /factura/crear
- /factura/detalle/<int:factura_id>
- /factura/editar/<int:factura_id>
- /factura/descargar-pdf/<int:factura_id>
- /factura/cambiar-estado/<int:factura_id>/<estado>
- /factura/eliminar/<int:factura_id>

## Modelos SQLAlchemy

Los modelos están implementados con SQLAlchemy clásico usando db.Model. Los puntos más relevantes son:

- Usuario extiende UserMixin para integración con Flask-Login.
- Admin y Factura usan relaciones explícitas con ForeignKey.
- ItemFactura está asociado a una factura por relación de uno a muchos.
- La base de datos actual es SQLite, definida en app/config.py.

### Observaciones de diseño

- Se usa una sola tabla de usuarios para autenticación y roles.
- El rol de administrador se representa con un booleano es_admin.
- El perfil de admin vive en una tabla separada.
- La lógica de cálculo de totales está en el modelo Factura y en el modelo ItemFactura.

## Dependencias entre archivos

```text
run.py
  └── app.create_app()
        └── app/__init__.py
              ├── app.config
              ├── controllers/auth_controller.py
              ├── controllers/admin_controller.py
              ├── controllers/factura_controller.py
              ├── models/usuario.py
              ├── models/admin.py
              ├── models/factura.py
              ├── models/item_factura.py
              └── utils/pdf_generator.py
```

## Posibles problemas para migrar a Django

### 1. Cambios de arquitectura
- Flask blueprints no se traducen directamente a Django views/apps.
- La organización actual es muy simple, pero la migración debe preservar rutas y lógica.

### 2. Gestión de autenticación
- Flask-Login y SQLAlchemy deben reemplazarse por Django auth.
- El modelo Usuario actual no coincide directamente con el modelo User de Django.
- Hay un campo es_admin booleano que puede adaptarse a grupos o permisos.

### 3. Base de datos
- SQLAlchemy y SQLite requieren una migración de esquema a Django ORM.
- Se deben revisar tipos de columnas y valores por defecto.
- Los nombres de tablas y campos actuales son simples, pero hay diferencias en convenciones.

### 4. Relaciones entre modelos
- La relación entre Usuario y Admin es algo no trivial debido a dos foreign keys hacia la misma tabla.
- Se deben definir cuidadosamente los nombres de relaciones en Django.

### 5. Lógica de negocio en controladores
- La lógica de creación y edición de facturas está embebida en vistas/blueprints.
- En Django sería mejor moverla a services o forms para mejorar mantenibilidad.

### 6. Generación de PDF
- ReportLab puede mantenerse, pero la integración debe adaptarse al flujo de Django.
- El nombre del archivo y la ruta de almacenamiento deberían revisarse.

### 7. Plantillas y frontend
- Las plantillas Jinja actuales deben adaptarse a Django templates.
- Los formularios HTML y las rutas de renderizado deben reescribirse.

### 8. Rutas y permisos
- Algunas rutas usan lógica de control manual en los controladores.
- Django necesita una estrategia clara para permisos y grupos.

## Orden recomendado para la migración

1. Inventario y mapeo de modelos
   - Identificar equivalencias entre SQLAlchemy y Django ORM.
   - Definir los modelos Django base.

2. Preparar la estructura Django
   - Crear apps como auth, billing, admin y core.
   - Configurar settings, URLs y middleware de autenticación.

3. Migrar autenticación
   - Sustituir Flask-Login por Django Authentication.
   - Adaptar usuarios y permisos.

4. Migrar modelos de datos
   - Crear migraciones iniciales.
   - Transferir datos desde SQLite si aplica.

5. Migrar vistas y lógica de negocio
   - Traducir controladores Flask a views Django.
   - Mantener el mismo comportamiento funcional.

6. Migrar plantillas
   - Reemplazar templates Jinja por Django templates.
   - Conservar diseño y estructura.

7. Migrar PDF y utilidades
   - Adaptar la generación de documentos sin afectar el flujo principal.

8. Validación funcional progresiva
   - Verificar login, registro, administración y facturación por módulos.
   - Comprobar que los casos críticos no se pierdan durante la migración.

## Conclusión

El proyecto está bien estructurado para una migración progresiva, porque ya presenta una separación clara entre modelos, vistas/controladores, plantillas y utilidades. El mayor esfuerzo no está en la estructura general, sino en traducir la lógica de autenticación, ORM y controladores a los paradigmas de Django, preservando compatibilidad funcional durante el proceso.
