from pathlib import Path
from flask import Flask
from app.extensions import db

def create_app():
    app = Flask(__name__)

    Path(app.instance_path).mkdir(parents=True, exist_ok=True)

    app.config["SQLALCHEMY_DATABASE_URI"] = (f"sqlite:///{Path(app.instance_path) / 'labtrack.db'}")

    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    db.init_app(app)

    return app