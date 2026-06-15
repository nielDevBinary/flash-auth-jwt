from flask import Flask
from .extensions import db, migrate, jwt
from .config import Config
from app.utils.handlers import register_error_handlers
from app.routes.auth import auth_bp
from app.routes.user import user_bp
from flask_cors import CORS

def create_app():

    app = Flask(__name__)

    CORS(
        app,
        supports_credentials=True,
        origins=["http://localhost:5173"]
    )
    app.config.from_object(Config)

    # Inicializar extensiones
    db.init_app(app)
    migrate.init_app(app, db)
    jwt.init_app(app)
    from app.models import user
    from app.models import refresh_token

    
    # blueprints
    app.register_blueprint(auth_bp, url_prefix="/api/auth")
    app.register_blueprint(user_bp, url_prefix="/api/users")


    # global errors
    register_error_handlers(app)

    return app