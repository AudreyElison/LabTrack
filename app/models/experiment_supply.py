from app.extensions import db

class ExperimentSupply(db.Model):
    __tablename__ = 'experiment_supply'

    experiment_id = db.Column(db.Integer, db.ForeignKey('experiments.id'), primary_key=True)
    supply_id = db.Column(db.Integer, db.ForeignKey('supplies.id'), primary_key=True)
    quantity_used = db.Column(db.Float, nullable=False)

    experiment = db.relationship("Experiment", back_populates="supply_links")

    supply = db.relationship("Supply", back_populates="experiment_links")
