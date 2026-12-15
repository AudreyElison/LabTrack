from math import isfinite
from sqlalchemy import update
from app.extensions import db
from app.models import Experiment, Supply, ExperimentSupply

def record_supply_usage(experiment_id, supply_id, quantity_used):
    try:
        quantity_used = float(quantity_used)
    except (TypeError, ValueError):
        raise ValueError("Quantity used must be a valid number")
    if not isfinite(quantity_used) or quantity_used <= 0:
        raise ValueError("Quantity used must be greater than 0")

    try:
        experiment = db.session.get(Experiment, experiment_id)
        if experiment is None:
            raise LookupError("Experiment not found")

        supply = db.session.get(Supply, supply_id)
        if supply is None:
            raise LookupError("Supply not found")

        result = db.session.execute(update(Supply).where
                                    (Supply.id == supply_id,
                                     Supply.quantity_on_hand >= quantity_used)
                                    .values(quantity_on_hand=Supply.quantity_on_hand - quantity_used))

        if result.rowcount == 0:
            raise ValueError("Insufficient supply inventory")

        usage = db.session.get(ExperimentSupply,(experiment_id, supply_id))

        if usage is None:
            usage = ExperimentSupply(experiment_id=experiment_id, supply_id = supply_id,
                quantity_used=quantity_used)
            db.session.add(usage)

        else:
            usage.quantity_used += quantity_used

        db.session.commit()

        return usage

    except Exception:
        db.session.rollback()
        raise