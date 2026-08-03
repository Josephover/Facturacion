# PLAN_MIGRATION

## Objetivo general
Migrar progresivamente el proyecto de Flask a Django sin detener el funcionamiento actual, manteniendo el sistema estable en cada paso y evitando cambios que obliguen a una reescritura total de una sola vez.

## Estrategia de trabajo
- Mantener la aplicación Flask operativa mientras se prepara la base Django.
- Migrar por capas pequeñas y verificables.
- Evitar combinar en una misma fase cambios de arquitectura, autenticación, persistencia y frontend si no es estrictamente necesario.
- Validar cada fase antes de avanzar a la siguiente.
- Conservar comportamiento funcional equivalente en login, administración y facturación.

## Fase 1. Inventario funcional y mapeo técnico

### Objetivo
Definir con precisión qué hace el sistema actual y cómo se traduce a Django, incluyendo modelos, rutas, permisos, vistas y generación de PDF.

### Archivos involucrados
- [ARCHITECTURE.md](ARCHITECTURE.md)
- [README.md](README.md)
- [requirements.txt](requirements.txt)
- [app/__init__.py](app/__init__.py)
- [app/config.py](app/config.py)
- [app/controllers/auth_controller.py](app/controllers/auth_controller.py)
- [app/controllers/admin_controller.py](app/controllers/admin_controller.py)
- [app/controllers/factura_controller.py](app/controllers/factura_controller.py)
- [app/models/usuario.py](app/models/usuario.py)
- [app/models/admin.py](app/models/admin.py)
- [app/models/factura.py](app/models/factura.py)
- [app/models/item_factura.py](app/models/item_factura.py)
- [app/utils/pdf_generator.py](app/utils/pdf_generator.py)

### Riesgos
- Perder reglas de negocio implícitas que hoy están dentro de los controladores.
- Subestimar relaciones entre usuario, admin y factura.
- Omitir detalles de cálculo de totales, impuestos y estados.

### Dependencias
- Ninguna fase previa.
- Necesita confirmar el comportamiento real del sistema actual.

### Criterios de terminación
- Existe un inventario claro de entidades, rutas, permisos y reglas de negocio.
- Está definido el equivalente Django de cada pieza crítica.
- Se identifican dependencias y puntos sensibles antes de escribir la migración.

## Fase 2. Preparación de la base Django

### Objetivo
Crear la estructura mínima de Django para que pueda coexistir con el proyecto actual mientras se realiza la migración.

### Archivos involucrados
- Nuevos archivos de proyecto Django, por ejemplo:
  - `manage.py`
  - carpeta de proyecto Django con `settings.py`, `urls.py`, `asgi.py`, `wsgi.py`
  - apps Django para autenticación, facturación y administración
- [requirements.txt](requirements.txt)

### Riesgos
- Configuración incorrecta de entorno, rutas o base de datos.
- Duplicar lógica de arranque entre Flask y Django.
- Introducir cambios que afecten al sistema actual antes de tiempo.

### Dependencias
- Fase 1 completa.
- Decisión sobre estructura base de apps Django y motor de base de datos.

### Criterios de terminación
- Django arranca en un entorno separado sin interferir con Flask.
- La estructura inicial de proyecto y apps queda definida.
- La configuración base permite avanzar a autenticación y modelos.

## Fase 3. Modelado Django y equivalencia de datos

### Objetivo
Traducir las entidades actuales a modelos Django, preservando relaciones, tipos de datos y reglas esenciales.

### Archivos involucrados
- Nuevos `models.py` dentro de las apps Django
- [app/models/usuario.py](app/models/usuario.py)
- [app/models/admin.py](app/models/admin.py)
- [app/models/factura.py](app/models/factura.py)
- [app/models/item_factura.py](app/models/item_factura.py)

### Riesgos
- Diferencias en nombres de campos y relaciones.
- Problemas con dos relaciones hacia la misma tabla de usuarios.
- Pérdida de lógica de cálculos o restricciones de integridad.

### Dependencias
- Fase 2 completa.
- Mapeo confirmado de campos y relaciones.

### Criterios de terminación
- Los modelos Django representan las mismas entidades funcionales.
- Las relaciones críticas quedan expresadas sin ambigüedad.
- La estructura está lista para generar migraciones y trabajar con datos.

## Fase 4. Autenticación y autorización

### Objetivo
Sustituir gradualmente Flask-Login por el sistema de autenticación de Django, manteniendo login, logout, registro y protección de rutas.

### Archivos involucrados
- [app/controllers/auth_controller.py](app/controllers/auth_controller.py)
- Nuevas vistas, formularios y URLs de Django para autenticación
- Nuevos templates de autenticación si se reubican o adaptan
- [app/models/usuario.py](app/models/usuario.py)

### Riesgos
- Incompatibilidad entre el modelo actual de usuario y el de Django.
- Fallos en sesiones, permisos o redirecciones.
- Cambios accidentales en el acceso al dashboard o rutas protegidas.

### Dependencias
- Fase 2 y Fase 3 completas.
- Definición clara de equivalencia entre `es_admin` y permisos/grupos de Django.

### Criterios de terminación
- El login y logout funcionan bajo Django.
- El registro de usuarios se comporta de forma equivalente o mejor definida.
- Las rutas protegidas siguen bloqueando acceso no autenticado.
- El sistema no pierde el concepto de usuario administrador.

## Fase 5. Migración del módulo de facturación

### Objetivo
Llevar la lógica de facturas, items, estados, totales y detalle a Django sin alterar la funcionalidad de negocio.

### Archivos involucrados
- [app/controllers/factura_controller.py](app/controllers/factura_controller.py)
- [app/models/factura.py](app/models/factura.py)
- [app/models/item_factura.py](app/models/item_factura.py)
- Nuevas views, forms y URLs de Django para facturación

### Riesgos
- Errores en cálculos de subtotal, impuesto o total.
- Problemas con la creación de múltiples items en una sola operación.
- Regresión en cambio de estado, edición o eliminación de facturas.

### Dependencias
- Fase 3 completa.
- Fase 4 completa si las vistas dependen de autenticación de Django.

### Criterios de terminación
- Crear, editar, listar, ver detalle y eliminar facturas funciona en Django.
- Los cálculos monetarios coinciden con el sistema actual.
- El manejo de estados de factura se conserva.

## Fase 6. Administración de usuarios y perfiles

### Objetivo
Migrar la gestión de administradores y el control de permisos a la estructura de Django.

### Archivos involucrados
- [app/controllers/admin_controller.py](app/controllers/admin_controller.py)
- [app/models/admin.py](app/models/admin.py)
- Nuevas vistas, formularios y URLs de Django para administración

### Riesgos
- Doble fuente de verdad para permisos o perfiles.
- Confusión entre perfil de administrador y usuario con privilegios.
- Rotura de las validaciones de acceso a pantallas de administración.

### Dependencias
- Fase 3 y Fase 4 completas.

### Criterios de terminación
- Se puede listar, crear, editar y eliminar administradores en Django.
- Las restricciones por rol o permiso quedan aplicadas de forma consistente.
- El comportamiento de acceso administrativo sigue controlado.

## Fase 7. Plantillas y frontend

### Objetivo
Adaptar las plantillas Jinja actuales al sistema de templates de Django, conservando la experiencia de uso y el flujo de navegación.

### Archivos involucrados
- [app/templates/base.html](app/templates/base.html)
- [app/templates/dashboard.html](app/templates/dashboard.html)
- [app/templates/admin/agregar_admin.html](app/templates/admin/agregar_admin.html)
- [app/templates/admin/lista_admins.html](app/templates/admin/lista_admins.html)
- [app/templates/auth/login.html](app/templates/auth/login.html)
- [app/templates/auth/register.html](app/templates/auth/register.html)
- [app/templates/factura/crear_factura.html](app/templates/factura/crear_factura.html)
- [app/templates/factura/detalle_factura.html](app/templates/factura/detalle_factura.html)
- [app/templates/factura/editar_factura.html](app/templates/factura/editar_factura.html)
- [app/templates/factura/lista_facturas.html](app/templates/factura/lista_facturas.html)
- [app/static/css/style.css](app/static/css/style.css)
- [app/static/js/script.js](app/static/js/script.js)

### Riesgos
- Diferencias de sintaxis entre Jinja y Django templates.
- Cambios visuales no deseados por reubicar archivos estáticos o formularios.
- Pérdida de interacciones del frontend si dependen de nombres de contexto antiguos.

### Dependencias
- Fases 2, 4 y 5 completas.
- Contextos de vista ya definidos en Django.

### Criterios de terminación
- Las pantallas principales se renderizan correctamente en Django.
- Los formularios reciben y muestran datos esperados.
- CSS y JS siguen cargando sin errores.

## Fase 8. Generación de PDF y utilidades

### Objetivo
Conservar la exportación de facturas a PDF adaptando la integración al flujo de Django.

### Archivos involucrados
- [app/utils/pdf_generator.py](app/utils/pdf_generator.py)
- Nuevas vistas o servicios Django para descarga de PDF
- Configuración de almacenamiento de archivos generados

### Riesgos
- Cambios en nombres de archivo o rutas de guardado.
- Diferencias en acceso a datos desde la vista de descarga.
- Problemas de permisos al servir archivos PDF.

### Dependencias
- Fase 5 completa.
- Definición de cómo Django servirá archivos generados.

### Criterios de terminación
- Una factura puede exportarse a PDF desde Django.
- El contenido del PDF coincide funcionalmente con el actual.
- La descarga funciona sin romper el flujo de detalle de factura.

## Fase 9. Rutas, URL conf y navegación

### Objetivo
Recrear el mapa de navegación del sistema en Django con URLs equivalentes y predecibles.

### Archivos involucrados
- Nuevos `urls.py` del proyecto y de cada app Django
- [ARCHITECTURE.md](ARCHITECTURE.md)
- Rutas equivalentes a las que hoy viven en los controladores Flask

### Riesgos
- Rutas duplicadas o ambiguas.
- Cambios de URL que rompan enlaces o botones existentes.
- Navegación inconsistente entre módulos migrados y módulos aún no migrados.

### Dependencias
- Fases 4, 5, 6 y 7 completas.

### Criterios de terminación
- Todas las rutas principales tienen equivalente en Django.
- La navegación entre autenticación, administración y facturación es estable.
- No quedan enlaces críticos apuntando a endpoints obsoletos.

## Fase 10. Validación funcional y cierre de la migración

### Objetivo
Comprobar que el sistema migrado cumple el comportamiento esperado antes de retirar la versión Flask.

### Archivos involucrados
- Nuevos tests de Django
- [README.md](README.md)
- Documentación de despliegue y uso

### Riesgos
- Diferencias sutiles de comportamiento entre Flask y Django.
- Casos borde no cubiertos en facturas, permisos o autenticación.
- Problemas de migración de datos si se adopta una base existente.

### Dependencias
- Todas las fases anteriores completadas.

### Criterios de terminación
- Login, registro, dashboard, administración y facturación funcionan.
- La generación de PDF está validada.
- Las rutas críticas pasan pruebas manuales o automatizadas.
- Se puede retirar la app Flask sin pérdida funcional relevante.

## Orden recomendado de ejecución
1. Fase 1: inventario y mapeo.
2. Fase 2: base Django.
3. Fase 3: modelos y datos.
4. Fase 4: autenticación.
5. Fase 5: facturación.
6. Fase 6: administración.
7. Fase 7: plantillas y frontend.
8. Fase 8: PDF y utilidades.
9. Fase 9: rutas y navegación.
10. Fase 10: validación final.

## Regla práctica para no romper el sistema
No mezclar en una misma fase cambios de persistencia, autenticación y renderizado si se puede evitar. Cada fase debe dejar el sistema en un estado ejecutable o al menos mantener la versión Flask intacta mientras la equivalente de Django se valida aparte.

## Resultado esperado
Al finalizar este plan, la aplicación debe existir en Django con la misma lógica funcional esencial del sistema actual, pero con una estructura más mantenible y alineada con las convenciones del framework.