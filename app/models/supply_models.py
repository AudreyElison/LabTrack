from datetime import datetime, timezone

from app.extensions import db

class Supply(db.Model):
    __tablename__ = 'supplies'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    category = db.Column(db.String(100), nullable=False)

    unit = db.Column(db.String(100), nullable=False)
    quantity_on_hand = db.Column(db.Float, nullable=False, default=0)
    reorder_threshold = db.Column(db.Float)

    lot_number = db.Column(db.String(100))
    manufacturer = db.Column(db.String(100))
    storage_location = db.Column(db.String(100))

    created_at = db.Column(db.DateTime(timezone=True), nullable=False, default=lambda: datetime.now(timezone.utc))

    def __repr__(self):
        return f'Supplies {self.name}'

    experiment_links = db.relationship("ExperimentSupply", back_populates="supply", cascade="all, delete-orphan")
