from datetime import datetime, timezone

from app.extensions import db

class Equipment(db.Model):
    __tablename__ = 'equipment'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    category = db.Column(db.String(50), nullable=False)

    manufacturer = db.Column(db.String(100))
    model_number = db.Column(db.String(100))
    serial_number = db.Column(db.String(100), unique=True)

    status = db.Column(db.String(20), nullable=False, default="available")
    location = db.Column(db.String(100))
    created_at = db.Column(db.DateTime(timezone=True), nullable=False, default=lambda: datetime.now(timezone.utc))

    def __repr__(self):
        return f'Equipment {self.name}'

    experiment_links = db.relationship("ExperimentEquipment", back_populates="equipment", cascade="all, delete-orphan")