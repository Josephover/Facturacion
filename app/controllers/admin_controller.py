from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from app import db
from app.models.usuario import Usuario
from app.models.admin import Admin

admin_bp = Blueprint('admin', __name__, url_prefix='/admin')

@admin_bp.before_request
@login_required
def check_admin():
    """Verificar que el usuario sea administrador"""
    if not current_user.es_admin:
        flash('No tienes permiso para acceder a esta sección', 'danger')
        return redirect(url_for('auth.dashboard'))

@admin_bp.route('/lista')
def lista_admins():
    """Listar todos los administradores"""
    admins = Admin.query.all()
    return render_template('admin/lista_admins.html', admins=admins)

@admin_bp.route('/agregar', methods=['GET', 'POST'])
def agregar_admin():
    """Agregar un nuevo administrador"""
    usuarios = Usuario.query.filter_by(es_admin=False).all()
    
    if request.method == 'POST':
        usuario_id = request.form.get('usuario_id')
        nombre_completo = request.form.get('nombre_completo')
        telefono = request.form.get('telefono')
        departamento = request.form.get('departamento')
        
        usuario = Usuario.query.get(usuario_id)
        if not usuario:
            flash('Usuario no encontrado', 'danger')
            return redirect(url_for('admin.agregar_admin'))
        
        # Marcar usuario como admin
        usuario.es_admin = True
        
        # Crear perfil de admin
        admin = Admin(
            usuario_id=usuario_id,
            nombre_completo=nombre_completo,
            telefono=telefono,
            departamento=departamento,
            creado_por=current_user.id
        )
        
        db.session.add(admin)
        db.session.commit()
        
        flash(f'Administrador {nombre_completo} agregado exitosamente', 'success')
        return redirect(url_for('admin.lista_admins'))
    
    return render_template('admin/agregar_admin.html', usuarios=usuarios)

@admin_bp.route('/editar/<int:admin_id>', methods=['GET', 'POST'])
def editar_admin(admin_id):
    """Editar administrador"""
    admin = Admin.query.get_or_404(admin_id)
    
    if request.method == 'POST':
        admin.nombre_completo = request.form.get('nombre_completo')
        admin.telefono = request.form.get('telefono')
        admin.departamento = request.form.get('departamento')
        
        db.session.commit()
        flash('Administrador actualizado exitosamente', 'success')
        return redirect(url_for('admin.lista_admins'))
    
    return render_template('admin/editar_admin.html', admin=admin)

@admin_bp.route('/eliminar/<int:admin_id>')
def eliminar_admin(admin_id):
    """Eliminar administrador"""
    admin = Admin.query.get_or_404(admin_id)
    usuario = admin.usuario
    
    # Remover permisos de admin
    usuario.es_admin = False
    db.session.delete(admin)
    db.session.commit()
    
    flash('Administrador eliminado exitosamente', 'success')
    return redirect(url_for('admin.lista_admins'))
