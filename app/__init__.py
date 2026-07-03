from flask import Flask
from .config import Config
from .extensions import init_db
from .services.user_service import UserService
from pydantic import ValidationError
from .services.auth_service import JwtProvider


def create_app():
    app = Flask(__name__)
    app.config["SECRET_KEY"] = Config.SECRET_KEY
    
    
    app.db = init_db()
    app.user_service = UserService(app.db)
    app.jwtprovider = JwtProvider(Config.SECRET_KEY, Config.ALGORITHM)
    
    
    from .blueprints.users import users_bp
    
    app.register_blueprint(users_bp, url_prefix="/api/v1/user")

    
    return app
