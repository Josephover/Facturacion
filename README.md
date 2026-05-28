python run.py
http://localhost:5000
# Sistema de Facturación en Python con MVC

Sistema completo de facturación desarrollado con **Flask** (framework web) siguiendo el patrón **MVC** (Model-View-Controller).

## 📋 Características

- ✅ **Autenticación de usuarios** - Login y registro
- ✅ **Módulo de administradores** - Agregar y gestionar administradores
- ✅ **Módulo de facturas** - Crear, editar y visualizar facturas
- ✅ **Generación de PDF** - Descargar facturas en formato PDF
- ✅ **Base de datos SQLite** - Persistencia de datos
- ✅ **Interfaz responsiva** - Diseño Bootstrap 5
- ✅ **Validación de formularios** - Cliente y servidor

## 🚀 Instalación

### Requisitos
- Python 3.8 o superior
- pip

### Pasos de instalación

1. **Clonar o descargar el proyecto**
```bash
cd c:\laragon\www\Facturacion
```

2. **Crear entorno virtual**
```bash
python -m venv venv
```

3. **Activar entorno virtual**

**En Windows (PowerShell):**
```bash
venv\Scripts\Activate.ps1
```

**En Windows (CMD):**
```bash
venv\Scripts\activate
```

**En Linux/Mac:**
```bash
source venv/bin/activate
```

4. **Instalar dependencias**
```bash
pip install -r requirements.txt
```

5. **Inicializar la base de datos**
```bash
python run.py
```

En la consola, ejecutar:
```bash
python
>>> from app import create_app, db
>>> app = create_app()
>>> with app.app_context():
...     db.create_all()
>>> exit()
```

6. **Agregar datos de prueba (opcional)**
```bash
flask --app run.py seed-db
```

## 🎯 Uso

### Iniciar la aplicación
```bash
python run.py
```

Luego accede a: `http://localhost:5000`

### Credenciales de prueba
- **Usuario Admin:** admin / admin123
- **Usuario Regular:** vendedor / vendedor123

## 📁 Estructura del proyecto

```
Facturacion/
├── app/
│   ├── models/              # Modelos de datos
│   │   ├── usuario.py
│   │   ├── admin.py
│   │   ├── factura.py
│   │   └── item_factura.py
│   ├── controllers/         # Controladores (rutas)
│   │   ├── auth_controller.py
│   │   ├── admin_controller.py
│   │   └── factura_controller.py
│   ├── templates/           # Plantillas HTML
│   │   ├── base.html
│   │   ├── auth/
│   │   ├── admin/
│   │   └── factura/
│   ├── static/              # CSS, JS
│   │   ├── css/style.css
│   │   └── js/script.js
│   ├── utils/               # Utilidades
│   │   └── pdf_generator.py
│   ├── config.py            # Configuración
│   └── __init__.py          # Inicialización
├── run.py                   # Punto de entrada
├── requirements.txt         # Dependencias
└── README.md               # Este archivo
```

## 🔑 Módulos principales

### 1. **Autenticación (auth_controller.py)**
- Registro de nuevos usuarios
- Login de usuarios
- Logout
- Dashboard principal

### 2. **Administración (admin_controller.py)**
- Listar administradores
- Agregar nuevos administradores
- Editar información de administradores
- Eliminar administradores

### 3. **Facturas (factura_controller.py)**
- Crear nuevas facturas
- Editar facturas
- Ver detalle de facturas
- Cambiar estado (pendiente, pagada, cancelada)
- Descargar en PDF
- Listar facturas con filtros

### 4. **Generador de PDF (pdf_generator.py)**
- Genera PDFs profesionales
- Incluye datos del vendedor y cliente
- Detalle de artículos
- Cálculo de totales con IVA
- Marca de agua con fecha y hora

## 💾 Modelos de datos

### Usuario
- ID
- Username (único)
- Email (único)
- Password (hasheada)
- Es Admin
- Activo
- Fecha de creación

### Admin
- ID
- Usuario ID (FK)
- Nombre Completo
- Teléfono
- Departamento
- Fecha de creación
- Creado por (FK)

### Factura
- ID
- Número de factura (único)
- Usuario ID (FK)
- Datos del cliente (nombre, email, RUC, dirección)
- Subtotal
- Impuesto (IVA 12%)
- Total
- Estado (pendiente, pagada, cancelada)
- Notas
- Fecha de emisión

### Item Factura
- ID
- Factura ID (FK)
- Descripción
- Cantidad
- Precio unitario
- Subtotal

## 🎨 Interfaz

- **Navbar:** Menú de navegación con opciones según el rol del usuario
- **Dashboard:** Vista general con estadísticas
- **Responsive:** Adaptado para móvil, tablet y desktop
- **Tema:** Bootstrap 5 con colores personalizados
- **Alertas:** Mensajes de éxito, error e información

## 🔒 Seguridad

- Contraseñas hasheadas con Werkzeug
- Sesiones seguras
- CSRF protection (Flask)
- Validación de permisos en controladores
- SQL Injection prevención (SQLAlchemy ORM)

## 📦 Dependencias

- Flask 3.0.0 - Framework web
- Flask-SQLAlchemy 3.1.1 - ORM
- Flask-Login 0.6.3 - Gestión de sesiones
- Werkzeug 3.0.1 - Utilidades WSGI
- reportlab 4.0.9 - Generación de PDFs
- python-dotenv 1.0.0 - Manejo de variables de entorno

## 🤝 Contribuir

Este proyecto es de código abierto. Siéntete libre de hacer fork, mejorarlo y enviar pull requests.

## 📝 Licencia

Este proyecto es de uso libre para propósitos educativos y comerciales.

## 👨‍💻 Desarrollado por Joseph

Sistema de Facturación MVC en Python - 2025

---

**¿Necesitas ayuda?** Revisa la documentación de Flask: https://flask.palletsprojects.com/
