from flask import Flask
from config import Config
from app.database import db
from flask_migrate import Migrate
from flask_login import LoginManager
import os

migrate = Migrate()
login_manager = LoginManager()
login_manager.login_view = 'auth.login'
login_manager.login_message = 'Lütfen önce giriş yapın.'
login_manager.login_message_category = 'warning'

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)
    
    from app.models.user import User
    
    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))
    
    from app.utils import format_rating
    app.jinja_env.filters['format_rating'] = format_rating

    from app.routes.main import bp as main_bp
    app.register_blueprint(main_bp)

    from app.routes.api import bp as api_bp
    app.register_blueprint(api_bp, url_prefix='/api')

    from app.routes.cities import bp as cities_bp
    app.register_blueprint(cities_bp, url_prefix='/cities')

    from app.routes.entries import bp as entries_bp
    app.register_blueprint(entries_bp, url_prefix='/entries')

    from app.routes.capsules import bp as capsules_bp
    app.register_blueprint(capsules_bp, url_prefix='/capsules')

    from app.routes.auth import bp as auth_bp
    app.register_blueprint(auth_bp, url_prefix='/auth')

    # Ensure upload folder exists
    if not os.path.exists(app.config['UPLOAD_FOLDER']):
        os.makedirs(app.config['UPLOAD_FOLDER'])

    return app
