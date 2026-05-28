#!/usr/bin/env python
# -*- coding: utf-8 -*-

import os
import sys
from app import create_app, db

app = create_app(os.getenv('FLASK_ENV', 'development'))

@app.shell_context_processor
def make_shell_context():
    return {'db': db}

@app.cli.command()
def init_db():
    """Inicializar base de datos"""
    db.create_all()
    print('Base de datos inicializada')

@app.cli.command()
def seed_db():
    """Agregar datos de prueba"""
    from app.models.usuario import Usuario
    
    # Crear usuario admin de prueba
    admin = Usuario(username='admin', email='admin@facturacion.com', es_admin=True)
    admin.set_password('admin123')
    
    # Crear usuario regular de prueba
    user = Usuario(username='vendedor', email='vendedor@facturacion.com')
    user.set_password('vendedor123')
    
    db.session.add(admin)
    db.session.add(user)
    db.session.commit()
    
    print('Datos de prueba agregados exitosamente')
    print('Admin: admin / admin123')
    print('Usuario: vendedor / vendedor123')

if __name__ == '__main__':
    # Crear carpeta de PDFs si no existe
    pdfs_dir = os.path.join(os.path.dirname(__file__), 'pdfs')
    os.makedirs(pdfs_dir, exist_ok=True)
    
    app.run(debug=True, host='0.0.0.0', port=5000)
