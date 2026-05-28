# 🚀 GUÍA RÁPIDA DE USO - Sistema de Facturación

## ✅ Instalación y Ejecución

### 1. **Instalar Dependencias**
```bash
cd c:\laragon\www\Facturacion
pip install -r requirements.txt
```

### 2. **Ejecutar la Aplicación**
```bash
python run.py
```

Accede a: **http://localhost:5000**

---

## 🔑 Credenciales de Prueba

| Rol | Usuario | Contraseña |
|-----|---------|-----------|
| **Administrador** | `admin` | `admin123` |
| **Vendedor** | `vendedor` | `vendedor123` |

---

## 📋 MÓDULOS PRINCIPALES

### 1️⃣ **AUTENTICACIÓN** (Login/Registro)
- **Ruta:** `/auth/login` y `/auth/register`
- **Funciones:**
  - ✅ Crear nuevas cuentas
  - ✅ Iniciar sesión seguro
  - ✅ Gestión de sesiones
  - ✅ Cerrar sesión

---

### 2️⃣ **DASHBOARD**
- **Ruta:** `/auth/dashboard`
- **Muestra:**
  - 📊 Total de facturas emitidas
  - 💰 Total vendido
  - 🔗 Accesos rápidos a módulos

---

### 3️⃣ **MÓDULO DE FACTURAS** ⭐
- **Rutas:**
  - `/factura/lista` - Ver todas las facturas
  - `/factura/crear` - Crear nueva factura
  - `/factura/detalle/<id>` - Ver detalle
  - `/factura/editar/<id>` - Editar factura
  - `/factura/descargar-pdf/<id>` - Descargar PDF
  - `/factura/cambiar-estado/<id>/<estado>` - Cambiar estado

**Funcionalidades:**
- ✅ Crear facturas con múltiples artículos
- ✅ Agregar datos del cliente (nombre, RUC, email, teléfono, dirección)
- ✅ Cálculo automático de subtotal, IVA y total
- ✅ Estados: Pendiente, Pagada, Cancelada
- ✅ Descargar en PDF profesional
- ✅ Filtrar por estado
- ✅ Editar facturas (no pagadas)
- ✅ Agregar notas

**Datos que se capturan por artículo:**
- Descripción del producto/servicio
- Cantidad
- Precio unitario
- Subtotal (se calcula automáticamente)

---

### 4️⃣ **MÓDULO DE ADMINISTRADORES** (Solo para Admin)
- **Rutas:**
  - `/admin/lista` - Ver administradores
  - `/admin/agregar` - Agregar nuevo admin
  - `/admin/editar/<id>` - Editar admin
  - `/admin/eliminar/<id>` - Eliminar admin

**Funcionalidades:**
- ✅ Seleccionar usuarios para convertir en administradores
- ✅ Agregar nombre completo, departamento y teléfono
- ✅ Editar datos de administradores
- ✅ Eliminar administradores

---

## 📄 GENERACIÓN DE PDF

**Características:**
- 📋 Número de factura único (formato: FAC-YYYYMMDD-XXXXXX)
- 👤 Datos del vendedor (usuario logueado)
- 🏢 Datos del cliente completos
- 📊 Tabla de artículos con detalles
- 💵 Cálculo de subtotal, IVA (12%) y total
- 📝 Notas adicionales
- ⏰ Timestamp de generación

**Ejemplo:** `FAC-20260527-000001.pdf`

---

## 💾 BASE DE DATOS

**Motor:** SQLite (facturacion.db)

**Tablas:**
1. **usuarios** - Registro de usuarios del sistema
2. **admins** - Perfiles de administradores
3. **facturas** - Datos de facturas
4. **items_factura** - Líneas de cada factura

---

## 🎯 CASOS DE USO

### Caso 1: Crear una Factura
1. Login como `admin` o `vendedor`
2. Ir a "Nueva Factura"
3. Llenar datos del cliente
4. Agregar artículos con descripción, cantidad y precio
5. Revisar totales (se calculan automáticamente)
6. Crear factura
7. Descargar PDF

### Caso 2: Gestionar Administradores (Solo Admin)
1. Login como `admin`
2. Ir a "Administradores" → "Ver Administradores"
3. Hacer click en "Agregar Administrador"
4. Seleccionar un usuario regular
5. Agregar datos (nombre, departamento, teléfono)
6. Crear

### Caso 3: Cambiar Estado de Factura
1. Ir a lista de facturas
2. Ver detalle de la factura
3. Hacer click en "Marcar como Pagada" o "Cancelar"
4. Estado se actualiza al instante

---

## 🔒 SEGURIDAD

- ✅ Contraseñas hasheadas con Werkzeug
- ✅ Sesiones seguras con Flask-Login
- ✅ Validación de permisos (admin vs usuario)
- ✅ Protección CSRF
- ✅ SQL Injection prevention (SQLAlchemy ORM)

---

## 📁 ESTRUCTURA DE ARCHIVOS

```
Facturacion/
├── app/
│   ├── models/              # Modelos de BD (usuario, factura, etc)
│   ├── controllers/         # Rutas y lógica
│   ├── templates/           # HTML
│   ├── static/              # CSS y JavaScript
│   ├── utils/               # pdf_generator.py
│   ├── config.py           # Configuración
│   └── __init__.py         # Inicialización Flask
├── run.py                   # Punto de entrada
├── requirements.txt         # Dependencias
├── README.md               # Documentación completa
└── install.bat/sh          # Scripts de instalación
```

---

## 🛠️ SOLUCIÓN DE PROBLEMAS

### **Error: "Base de datos no inicializada"**
```bash
python -c "from app import create_app, db; app = create_app(); app.app_context().push(); db.create_all()"
```

### **Error: "Puerto 5000 en uso"**
```bash
# Cambiar puerto en run.py:
app.run(debug=True, host='0.0.0.0', port=5001)
```

### **Usuarios no aparecen**
Ejecutar:
```bash
python -c "from app import create_app, db; from app.models.usuario import Usuario; app = create_app(); app.app_context().push(); print([u.username for u in Usuario.query.all()])"
```

---

## 🚀 PRÓXIMAS MEJORAS SUGERIDAS

- 📧 Envío de facturas por email
- 📞 Notificaciones SMS
- 📊 Reportes y estadísticas avanzadas
- 🔐 Autenticación de dos factores (2FA)
- 💳 Integración con pasarelas de pago
- 🌐 Versión móvil/PWA
- 📱 API REST
- 🔔 Sistema de recordatorio de pagos

---

## 📞 SOPORTE

Para más información, consulta [README.md](README.md)

