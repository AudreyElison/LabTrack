from app import create_app
from app.extensions import db
from sqlalchemy import inspect
import app.models


app = create_app()

with app.app_context():
    db.create_all()
    inspector = inspect(db.engine)

    print("Database location:", db.engine.url.database)
    print("Tables created:", inspector.get_table_names())