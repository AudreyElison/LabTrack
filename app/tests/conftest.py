import pytest
from app import create_app
from app.extensions import db
import app.models


@pytest.fixture
def app():
    app = create_app({"TESTING": True, "SQLALCHEMY_DATABASE_URI": "sqlite://"})

    with app.app_context():
        db.create_all()

        yield app

        db.session.rollback()
        db.session.remove()
        db.drop_all()