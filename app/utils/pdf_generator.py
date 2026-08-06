from reportlab.lib.pagesizes import letter, A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, PageBreak
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_RIGHT, TA_LEFT
from datetime import datetime
import os

def generar_pdf_factura(factura, usuario, pdf_folder=None):
    """Generar PDF de factura usando ReportLab"""
    
    # Crear carpeta para PDFs si no existe
    if pdf_folder is None:
        pdf_folder = os.path.join(os.path.dirname(__file__), '..', '..', 'pdfs')
    os.makedirs(pdf_folder, exist_ok=True)
    
    # Ruta del PDF
    filename = f"{factura.numero_factura}.pdf"
    filepath = os.path.join(pdf_folder, filename)
    
    # Crear documento PDF
    doc = SimpleDocTemplate(filepath, pagesize=letter, topMargin=0.5*inch, bottomMargin=0.5*inch)
    story = []
    
    styles = getSampleStyleSheet()
    
    # Estilos personalizados
    title_style = ParagraphStyle(
        'Title',
        parent=styles['Heading1'],
        fontSize=24,
        textColor=colors.HexColor('#1a5490'),
        spaceAfter=6,
        alignment=TA_CENTER,
        fontName='Helvetica-Bold'
    )
    
    heading_style = ParagraphStyle(
        'Heading',
        parent=styles['Heading2'],
        fontSize=12,
        textColor=colors.HexColor('#333333'),
        spaceAfter=6,
        fontName='Helvetica-Bold'
    )
    
    # Título
    story.append(Paragraph("FACTURA", title_style))
    story.append(Spacer(1, 0.15*inch))
    
    # Información básica de la factura
    info_data = [
        [f"Número: {factura.numero_factura}", f"Fecha: {factura.fecha_emision.strftime('%d/%m/%Y')}"],
        [f"Estado: {factura.estado.upper()}", f"Total: ${factura.total:,.2f}"]
    ]
    
    info_table = Table(info_data, colWidths=[3.25*inch, 3.25*inch])
    info_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#f0f0f0')),
        ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, -1), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
        ('TOPPADDING', (0, 0), (-1, -1), 8),
        ('LEFTPADDING', (0, 0), (-1, -1), 8),
        ('RIGHTPADDING', (0, 0), (-1, -1), 8),
        ('GRID', (0, 0), (-1, -1), 1, colors.grey),
    ]))
    
    story.append(info_table)
    story.append(Spacer(1, 0.2*inch))
    
    # Datos del vendedor y cliente
    story.append(Paragraph("DATOS DEL VENDEDOR", heading_style))
    vendedor_data = [
        [f"Nombre: {usuario.username}"],
        [f"Email: {usuario.email}"]
    ]
    
    vendedor_table = Table(vendedor_data, colWidths=[6.5*inch])
    vendedor_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#e8f0f7')),
        ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
        ('FONTSIZE', (0, 0), (-1, -1), 9),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('TOPPADDING', (0, 0), (-1, -1), 6),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
        ('LEFTPADDING', (0, 0), (-1, -1), 8),
        ('GRID', (0, 0), (-1, -1), 1, colors.grey),
    ]))
    
    story.append(vendedor_table)
    story.append(Spacer(1, 0.1*inch))
    
    # Datos del cliente
    story.append(Paragraph("DATOS DEL CLIENTE", heading_style))
    cliente_data = [
        [f"Nombre: {factura.cliente_nombre}"],
        [f"RUC: {factura.cliente_ruc or 'N/A'}"],
        [f"Email: {factura.cliente_email or 'N/A'}"],
        [f"Teléfono: {factura.cliente_telefono or 'N/A'}"],
        [f"Dirección: {factura.cliente_direccion or 'N/A'}"]
    ]
    
    cliente_table = Table(cliente_data, colWidths=[6.5*inch])
    cliente_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#f5e6f0')),
        ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
        ('FONTSIZE', (0, 0), (-1, -1), 9),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('TOPPADDING', (0, 0), (-1, -1), 6),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
        ('LEFTPADDING', (0, 0), (-1, -1), 8),
        ('GRID', (0, 0), (-1, -1), 1, colors.grey),
    ]))
    
    story.append(cliente_table)
    story.append(Spacer(1, 0.2*inch))
    
    # Tabla de items
    story.append(Paragraph("DETALLES DE LA FACTURA", heading_style))
    
    items_data = [['Descripción', 'Cantidad', 'Precio Unitario', 'Subtotal']]
    factura_items = factura.items.all() if hasattr(factura.items, 'all') else factura.items
    for item in factura_items:
        items_data.append([
            item.descripcion,
            f"{item.cantidad}",
            f"${item.precio_unitario:,.2f}",
            f"${item.subtotal:,.2f}"
        ])
    
    items_table = Table(items_data, colWidths=[2.5*inch, 1.2*inch, 1.3*inch, 1.5*inch])
    items_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1a5490')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('ALIGN', (1, 0), (-1, -1), 'RIGHT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 10),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 8),
        ('TOPPADDING', (0, 0), (-1, 0), 8),
        ('LEFTPADDING', (0, 0), (-1, 0), 8),
        ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
        ('TEXTCOLOR', (0, 1), (-1, -1), colors.black),
        ('FONTSIZE', (0, 1), (-1, -1), 9),
        ('ALIGN', (0, 1), (-1, -1), 'LEFT'),
        ('ALIGN', (1, 1), (-1, -1), 'RIGHT'),
        ('TOPPADDING', (0, 1), (-1, -1), 6),
        ('BOTTOMPADDING', (0, 1), (-1, -1), 6),
        ('LEFTPADDING', (0, 0), (-1, -1), 8),
        ('GRID', (0, 0), (-1, -1), 1, colors.grey),
    ]))
    
    story.append(items_table)
    story.append(Spacer(1, 0.2*inch))
    
    # Totales
    totales_data = [
        ['SUBTOTAL', f"${factura.subtotal:,.2f}"],
        ['IVA (12%)', f"${factura.impuesto:,.2f}"],
        ['TOTAL', f"${factura.total:,.2f}"]
    ]
    
    totales_table = Table(totales_data, colWidths=[5.8*inch, 1.2*inch])
    totales_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 1), colors.HexColor('#e8f0f7')),
        ('BACKGROUND', (0, 2), (-1, 2), colors.HexColor('#1a5490')),
        ('TEXTCOLOR', (0, 0), (-1, 1), colors.black),
        ('TEXTCOLOR', (0, 2), (-1, 2), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'RIGHT'),
        ('FONTNAME', (0, 0), (-1, 1), 'Helvetica'),
        ('FONTNAME', (0, 2), (-1, 2), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 1), 10),
        ('FONTSIZE', (0, 2), (-1, 2), 11),
        ('TOPPADDING', (0, 0), (-1, -1), 8),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
        ('RIGHTPADDING', (0, 0), (-1, -1), 8),
        ('LEFTPADDING', (0, 0), (-1, -1), 8),
        ('GRID', (0, 0), (-1, -1), 1, colors.grey),
    ]))
    
    story.append(totales_table)
    
    # Notas si existen
    if factura.notas:
        story.append(Spacer(1, 0.2*inch))
        story.append(Paragraph("NOTAS", heading_style))
        story.append(Paragraph(factura.notas, styles['Normal']))
    
    # Pie de página
    story.append(Spacer(1, 0.3*inch))
    pie_style = ParagraphStyle(
        'Footer',
        parent=styles['Normal'],
        fontSize=8,
        textColor=colors.grey,
        alignment=TA_CENTER
    )
    story.append(Paragraph(f"Generado el {datetime.now().strftime('%d/%m/%Y a las %H:%M:%S')}", pie_style))
    story.append(Paragraph("© 2026 Sistema de Facturación - Todos los derechos reservados", pie_style))
    
    # Construir PDF
    doc.build(story)
    
    return filepath
