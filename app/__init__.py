from flask import Flask, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, current_user
from app.config import config

db = SQLAlchemy()
login_manager = LoginManager()

def create_app(config_name='development'):
    app = Flask(__name__)
    app.config.from_object(config[config_name])
    
    # Inicializar extensiones
    db.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = 'auth.login'
    login_manager.login_message = 'Por favor inicia sesión para acceder.'
    
    with app.app_context():
        # Importar modelos
        from app.models.usuario import Usuario
        from app.models.admin import Admin
        from app.models.factura import Factura
        from app.models.item_factura import ItemFactura
        
        # Crear tablas
        db.create_all()
        
        # Registrar blueprints
        from app.controllers.auth_controller import auth_bp
        from app.controllers.admin_controller import admin_bp
        from app.controllers.factura_controller import factura_bp
        
        app.register_blueprint(auth_bp)
        app.register_blueprint(admin_bp)
        app.register_blueprint(factura_bp)
        
        # Ruta raíz
        @app.route('/')
        def index():
            if current_user.is_authenticated:
                return redirect(url_for('auth.dashboard'))
            return redirect(url_for('auth.login'))
        
        @login_manager.user_loader
        def load_user(user_id):
            return Usuario.query.get(int(user_id))
    
    return app
