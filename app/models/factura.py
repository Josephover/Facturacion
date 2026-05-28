from app import db
from datetime import datetime

class Factura(db.Model):
    __tablename__ = 'facturas'
    
    id = db.Column(db.Integer, primary_key=True)
    numero_factura = db.Column(db.String(50), unique=True, nullable=False)
    usuario_id = db.Column(db.Integer, db.ForeignKey('usuarios.id'), nullable=False)
    cliente_nombre = db.Column(db.String(255), nullable=False)
    cliente_email = db.Column(db.String(120))
    cliente_telefono = db.Column(db.String(20))
    cliente_direccion = db.Column(db.Text)
    cliente_ruc = db.Column(db.String(50))
    
    subtotal = db.Column(db.Float, default=0)
    impuesto = db.Column(db.Float, default=0)  # IVA u otro impuesto
    total = db.Column(db.Float, default=0)
    
    notas = db.Column(db.Text)
    fecha_emision = db.Column(db.DateTime, default=datetime.utcnow)
    fecha_vencimiento = db.Column(db.DateTime)
    estado = db.Column(db.String(20), default='pendiente')  # pendiente, pagada, cancelada
    
    # Relaciones
    items = db.relationship('ItemFactura', backref='factura', lazy=True, cascade='all, delete-orphan')
    
    def calcular_totales(self):
        """Calcular subtotal, impuesto y total"""
        self.subtotal = sum(item.subtotal for item in self.items)
        self.impuesto = self.subtotal * 0.12  # IVA del 12%
        self.total = self.subtotal + self.impuesto
    
    def __repr__(self):
        return f'<Factura {self.numero_factura}>'
