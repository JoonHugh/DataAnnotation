from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_marshmallow import Marshmallow
from flask_cors import CORS

db = SQLAlchemy()
ma = Marshmallow()


def create_app(config_name=None):
    app = Flask(__name__)

    # Load config
    if config_name == "testing":
        app.config.from_object("config.testing.TestingConfig")
    else:
        app.config.from_object("config.default.DefaultConfig")

    CORS(app)
    db.init_app(app)
    ma.init_app(app)

    # Register blueprints
    from src.routes.users import users_bp
    from src.routes.projects import projects_bp
    from src.routes.tasks import tasks_bp

    app.register_blueprint(users_bp, url_prefix="/api")
    app.register_blueprint(projects_bp, url_prefix="/api")
    app.register_blueprint(tasks_bp, url_prefix="/api")

    with app.app_context():
        db.create_all()

    return app
