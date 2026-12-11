from app.extensions import db

class ExperimentEquipment(db.Model):
    __tablename__ = 'experiment_equipment'

    experiment_id = db.Column(db.Integer, db.ForeignKey('experiments.id'), primary_key=True)
    equipment_id = db.Column(db.Integer, db.ForeignKey('equipment.id'), primary_key=True)

    experiment = db.relationship("Experiment", back_populates="equipment_links")

    equipment = db.relationship("Equipment", back_populates="experiments_links")