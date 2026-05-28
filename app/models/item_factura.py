from app import db

class ItemFactura(db.Model):
    __tablename__ = 'items_factura'
    
    id = db.Column(db.Integer, primary_key=True)
    factura_id = db.Column(db.Integer, db.ForeignKey('facturas.id'), nullable=False)
    descripcion = db.Column(db.String(255), nullable=False)
    cantidad = db.Column(db.Float, nullable=False)
    precio_unitario = db.Column(db.Float, nullable=False)
    subtotal = db.Column(db.Float, nullable=False)
    
    def calcular_subtotal(self):
        """Calcular subtotal del item"""
        self.subtotal = self.cantidad * self.precio_unitario
    
    def __repr__(self):
        return f'<ItemFactura {self.descripcion}>'
