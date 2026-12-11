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

    from app.routes import main
    app.register_blueprint(main)

    return app