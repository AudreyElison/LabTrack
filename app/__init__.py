from pathlib import Path
from flask import Flask
from app.extensions import db

def create_app(test_config=None):
    app = Flask(__name__)

    Path(app.instance_path).mkdir(parents=True, exist_ok=True)

    app.config["SQLALCHEMY_DATABASE_URI"] = (f"sqlite:///{Path(app.instance_path) / 'labtrack.db'}")

    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    if test_config:
        app.config.update(test_config)

    db.init_app(app)

    from app.routes.supply_routes import supply_bp
    app.register_blueprint(supply_bp)

    return app