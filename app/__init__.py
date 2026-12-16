from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_wtf.csrf import CSRFProtect

db = SQLAlchemy()
migrate = Migrate()
csrf = CSRFProtect()


def create_app():

    app = Flask(__name__)

    app.config.from_object('config')

    db.init_app(app)
    migrate.init_app(app, db)
    csrf.init_app(app)

    from app import models

    # Import Blueprints
    from app.main import main_bp
    from app.auth import auth_bp
    from app.patient import patient_bp
    from app.doctor import doctor_bp
    from app.admin import admin_bp

    # Register Blueprints
    app.register_blueprint(main_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(patient_bp)
    app.register_blueprint(doctor_bp)
    app.register_blueprint(admin_bp)

    return app