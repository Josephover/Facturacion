from flask import Blueprint, render_template, request, redirect, url_for, flash, send_file
from flask_login import login_required, current_user
from app import db
from app.models.factura import Factura
from app.models.item_factura import ItemFactura
from app.utils.pdf_generator import generar_pdf_factura
from datetime import datetime, timedelta
import os

factura_bp = Blueprint('factura', __name__, url_prefix='/factura')

@factura_bp.route('/lista')
@login_required
def lista_facturas():
    """Listar todas las facturas del usuario"""
    estado = request.args.get('estado', 'todas')
    
    if estado == 'todas':
        facturas = Factura.query.filter_by(usuario_id=current_user.id).order_by(Factura.fecha_emision.desc()).all()
    else:
        facturas = Factura.query.filter_by(usuario_id=current_user.id, estado=estado).order_by(Factura.fecha_emision.desc()).all()
    
    return render_template('factura/lista_facturas.html', facturas=facturas, estado=estado)

@factura_bp.route('/crear', methods=['GET', 'POST'])
@login_required
def crear_factura():
    """Crear nueva factura"""
    if request.method == 'POST':
        # Generar número de factura único
        ultima_factura = Factura.query.order_by(Factura.id.desc()).first()
        numero = (ultima_factura.id + 1) if ultima_factura else 1
        numero_factura = f"FAC-{datetime.now().strftime('%Y%m%d')}-{numero:06d}"
        
        factura = Factura(
            numero_factura=numero_factura,
            usuario_id=current_user.id,
            cliente_nombre=request.form.get('cliente_nombre'),
            cliente_email=request.form.get('cliente_email'),
            cliente_telefono=request.form.get('cliente_telefono'),
            cliente_direccion=request.form.get('cliente_direccion'),
            cliente_ruc=request.form.get('cliente_ruc'),
            notas=request.form.get('notas')
        )
        
        # Procesar items
        descripciones = request.form.getlist('descripcion[]')
        cantidades = request.form.getlist('cantidad[]')
        precios = request.form.getlist('precio[]')
        
        for desc, cant, precio in zip(descripciones, cantidades, precios):
            if desc and cant and precio:
                item = ItemFactura(
                    descripcion=desc,
                    cantidad=float(cant),
                    precio_unitario=float(precio)
                )
                item.calcular_subtotal()
                factura.items.append(item)
        
        factura.calcular_totales()
        
        db.session.add(factura)
        db.session.commit()
        
        flash(f'Factura {numero_factura} creada exitosamente', 'success')
        return redirect(url_for('factura.detalle_factura', factura_id=factura.id))
    
    return render_template('factura/crear_factura.html')

@factura_bp.route('/detalle/<int:factura_id>')
@login_required
def detalle_factura(factura_id):
    """Ver detalle de una factura"""
    factura = Factura.query.get_or_404(factura_id)
    
    if factura.usuario_id != current_user.id:
        flash('No tienes permiso para ver esta factura', 'danger')
        return redirect(url_for('factura.lista_facturas'))
    
    return render_template('factura/detalle_factura.html', factura=factura)

@factura_bp.route('/editar/<int:factura_id>', methods=['GET', 'POST'])
@login_required
def editar_factura(factura_id):
    """Editar factura"""
    factura = Factura.query.get_or_404(factura_id)
    
    if factura.usuario_id != current_user.id:
        flash('No tienes permiso para editar esta factura', 'danger')
        return redirect(url_for('factura.lista_facturas'))
    
    if factura.estado == 'pagada':
        flash('No puedes editar una factura pagada', 'danger')
        return redirect(url_for('factura.detalle_factura', factura_id=factura.id))
    
    if request.method == 'POST':
        factura.cliente_nombre = request.form.get('cliente_nombre')
        factura.cliente_email = request.form.get('cliente_email')
        factura.cliente_telefono = request.form.get('cliente_telefono')
        factura.cliente_direccion = request.form.get('cliente_direccion')
        factura.cliente_ruc = request.form.get('cliente_ruc')
        factura.notas = request.form.get('notas')
        
        # Limpiar items antiguos
        for item in factura.items:
            db.session.delete(item)
        
        # Agregar nuevos items
        descripciones = request.form.getlist('descripcion[]')
        cantidades = request.form.getlist('cantidad[]')
        precios = request.form.getlist('precio[]')
        
        for desc, cant, precio in zip(descripciones, cantidades, precios):
            if desc and cant and precio:
                item = ItemFactura(
                    descripcion=desc,
                    cantidad=float(cant),
                    precio_unitario=float(precio)
                )
                item.calcular_subtotal()
                factura.items.append(item)
        
        factura.calcular_totales()
        db.session.commit()
        
        flash('Factura actualizada exitosamente', 'success')
        return redirect(url_for('factura.detalle_factura', factura_id=factura.id))
    
    return render_template('factura/editar_factura.html', factura=factura)

@factura_bp.route('/descargar-pdf/<int:factura_id>')
@login_required
def descargar_pdf(factura_id):
    """Descargar factura en PDF"""
    factura = Factura.query.get_or_404(factura_id)
    
    if factura.usuario_id != current_user.id:
        flash('No tienes permiso para descargar esta factura', 'danger')
        return redirect(url_for('factura.lista_facturas'))
    
    # Generar PDF
    pdf_path = generar_pdf_factura(factura, current_user)
    
    return send_file(
        pdf_path,
        mimetype='application/pdf',
        as_attachment=True,
        download_name=f'{factura.numero_factura}.pdf'
    )

@factura_bp.route('/cambiar-estado/<int:factura_id>/<estado>')
@login_required
def cambiar_estado(factura_id, estado):
    """Cambiar estado de la factura"""
    factura = Factura.query.get_or_404(factura_id)
    
    if factura.usuario_id != current_user.id:
        flash('No tienes permiso para modificar esta factura', 'danger')
        return redirect(url_for('factura.lista_facturas'))
    
    if estado not in ['pendiente', 'pagada', 'cancelada']:
        flash('Estado inválido', 'danger')
        return redirect(url_for('factura.detalle_factura', factura_id=factura.id))
    
    factura.estado = estado
    db.session.commit()
    
    flash(f'Estado de la factura cambiado a {estado}', 'success')
    return redirect(url_for('factura.detalle_factura', factura_id=factura.id))

@factura_bp.route('/eliminar/<int:factura_id>')
@login_required
def eliminar_factura(factura_id):
    """Eliminar factura"""
    factura = Factura.query.get_or_404(factura_id)
    
    if factura.usuario_id != current_user.id:
        flash('No tienes permiso para eliminar esta factura', 'danger')
        return redirect(url_for('factura.lista_facturas'))
    
    numero = factura.numero_factura
    db.session.delete(factura)
    db.session.commit()
    
    flash(f'Factura {numero} eliminada correctamente', 'success')
    return redirect(url_for('factura.lista_facturas'))
