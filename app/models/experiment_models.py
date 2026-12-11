from datetime import datetime, timezone

from app.extensions import db

class Experiment(db.Model):
    __tablename__ = 'experiments'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    category = db.Column(db.String(100), nullable=False)

    experiment_start_date = db.Column(db.DateTime(timezone=True))
    experiment_end_date = db.Column(db.DateTime(timezone=True))

    status = db.Column(db.String(20), nullable=False, default='ongoing')
    location = db.Column(db.String(100))
    created_at = db.Column(db.DateTime(timezone=True), nullable=False, default=lambda: datetime.now(timezone.utc))

    def __repr__(self):
        return f'Experiment {self.name}'

    equipment_links = db.relationship("ExperimentEquipment", back_populates="experiment", cascade="all, delete-orphan")

    supply_links = db.relationship("ExperimentSupply", back_populates="experiment", cascade="all, delete-orphan")