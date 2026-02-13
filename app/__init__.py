from flask import Flask
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager # 1. Importar Flask-Login

db = SQLAlchemy()
login_manager = LoginManager() # 2. Inicializar LoginManager

def create_app():

    app = Flask(__name__)
    CORS(app)

    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///python2.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False 
    app.config["SECRET_KEY"] = "dev-secret-key" 

    db.init_app(app)
    
    # 3. Configurar Flask-Login en la app
    login_manager.init_app(app)
    login_manager.login_view = "auth.login" # A dónde redirigir si no está logueado

    # Importar modelo de Usuario (dentro de la función para evitar error circular)
    from app.models.usuario import Usuario

    @login_manager.user_loader
    def load_user(user_id):
        return Usuario.query.get(int(user_id))

    # --- REGISTRO DE BLUEPRINTS ---
    
    from app.controllers.navigation_controller import navigation_bp
    app.register_blueprint(navigation_bp)
    
    from app.controllers.libros_controller import libros_bp
    app.register_blueprint(libros_bp)
    
    from app.controllers.api_controller import api_bp
    app.register_blueprint(api_bp)
    
    from app.controllers.socios_controller import socios_bp
    app.register_blueprint(socios_bp)

    # Nuevo Blueprint de Autenticación
    from app.controllers.auth_controller import auth_bp
    app.register_blueprint(auth_bp)
    
    
    

    # --- CREACIÓN DE BASE DE DATOS Y ADMIN ---
    with app.app_context():
        db.create_all()
        
        # Crear usuario administrador por defecto si no existe
        if not Usuario.query.filter_by(username='admin').first():
            # Nota: En un entorno real, la contraseña debería estar hasheada
            admin = Usuario(username='admin', password='123', role='admin')
            db.session.add(admin)
            db.session.commit()
            print(">>> Usuario 'admin' creado con contraseña '123'")

    return app