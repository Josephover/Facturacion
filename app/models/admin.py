from app import db
from datetime import datetime

class Admin(db.Model):
    __tablename__ = 'admins'
    
    id = db.Column(db.Integer, primary_key=True)
    usuario_id = db.Column(db.Integer, db.ForeignKey('usuarios.id'), nullable=False)
    nombre_completo = db.Column(db.String(255), nullable=False)
    telefono = db.Column(db.String(20))
    departamento = db.Column(db.String(100))
    fecha_creacion = db.Column(db.DateTime, default=datetime.utcnow)
    creado_por = db.Column(db.Integer, db.ForeignKey('usuarios.id'))
    
    # Relaciones
    usuario = db.relationship('Usuario', foreign_keys=[usuario_id], backref='admin_profile')
    administrador = db.relationship('Usuario', foreign_keys=[creado_por])
    
    def __repr__(self):
        return f'<Admin {self.nombre_completo}>'
