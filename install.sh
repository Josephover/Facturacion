#!/bin/bash

echo "============================================="
echo "Sistema de Facturacion - Instalacion"
echo "============================================="
echo ""

echo "[1/4] Creando entorno virtual..."
python3 -m venv venv
echo "[OK] Entorno virtual creado"

echo ""
echo "[2/4] Activando entorno virtual..."
source venv/bin/activate
echo "[OK] Entorno virtual activado"

echo ""
echo "[3/4] Instalando dependencias..."
pip install -r requirements.txt
echo "[OK] Dependencias instaladas"

echo ""
echo "[4/4] Inicializando base de datos..."
python -c "from app import create_app, db; app = create_app(); ctx = app.app_context(); ctx.push(); db.create_all(); print('[OK] Base de datos inicializada')"

echo ""
echo "============================================="
echo "Instalacion completada!"
echo "============================================="
echo ""
echo "Para ejecutar la aplicacion, usa:"
echo ""
echo "  python run.py"
echo ""
echo "Luego accede a: http://localhost:5000"
echo ""
echo "Datos de prueba:"
echo "  Admin: admin / admin123"
echo "  Usuario: vendedor / vendedor123"
echo ""
