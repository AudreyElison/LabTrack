import pytest
from app.extensions import db
from app.models import Supply, Experiment, ExperimentSupply
from app.services.inventory_services import record_supply_usage


def test_record_supply_usage(app):
    with app.app_context():

        ethanol = Supply(name='Ethanol', category='Solvent', unit='mL',
                         quantity_on_hand=500, reorder_threshold=100)

        experiment = Experiment(name='Proteomics Diagnosis', category='Biochemistry',
                                location='Lab A')

        db.session.add_all([ethanol, experiment])
        db.session.commit()

        usage = record_supply_usage(experiment.id, ethanol.id,150)
        assert usage.quantity_used == 150

        updated_supply = db.session.get(Supply, ethanol.id)
        assert updated_supply.quantity_on_hand == 350

        saved_usage = db.session.get(ExperimentSupply, (experiment.id, ethanol.id))

        assert saved_usage.quantity_used == 150

def test_insufficient_supply_inventory(app):
    with app.app_context():

        ethanol = Supply(name='Ethanol', category='Solvent', unit='mL',
                         quantity_on_hand=500, reorder_threshold=100)

        experiment = Experiment(name='Proteomic Diagnosis', category='Biochemistry',
                                location='Lab A')

        db.session.add_all([ethanol, experiment])
        db.session.commit()

        with pytest.raises(ValueError, match="Insufficient supply inventory"):
            record_supply_usage(experiment.id, ethanol.id, 600)

        updated_supply = db.session.get(Supply, ethanol.id)
        assert updated_supply.quantity_on_hand == 500

        saved_usage = db.session.get(ExperimentSupply, (experiment.id, ethanol.id))

        assert saved_usage is None

def test_missing_experiment_id(app):
    with app.app_context():

        ethanol = Supply(name='Ethanol', category='Solvent', unit='mL',
                         quantity_on_hand=500, reorder_threshold=100)

        db.session.add(ethanol)
        db.session.commit()

        with pytest.raises(LookupError, match="Experiment not found"):
            record_supply_usage(999, ethanol.id, 150)
        updated_supply = db.session.get(Supply, ethanol.id)

        assert updated_supply.quantity_on_hand == 500

def test_missing_supply_id(app):
    with app.app_context():
        experiment = Experiment(name='Proteomic Diagnosis', category='Biochemistry',
                                location='Lab A')

        db.session.add(experiment)
        db.session.commit()

        with pytest.raises(LookupError, match="Supply not found"):
            record_supply_usage(experiment.id, 999, 150)


def test_repeated_supply_usage(app):
    with app.app_context():

        ethanol = Supply(name='Ethanol', category='Solvent', unit='mL',
                         quantity_on_hand=600, reorder_threshold=100)

        experiment = Experiment(name='Proteomics Diagnosis', category='Biochemistry',
                                location='Lab A')

        db.session.add_all([ethanol, experiment])
        db.session.commit()

        record_supply_usage(experiment.id, ethanol.id,100)

        updated_supply = db.session.get(Supply, ethanol.id)
        assert updated_supply.quantity_on_hand == 500

        saved_usage = db.session.get(ExperimentSupply, (experiment.id, ethanol.id))

        assert saved_usage.quantity_used == 100

        record_supply_usage(experiment.id, ethanol.id, 200)
        second_updated_supply = db.session.get(Supply, ethanol.id)

        assert second_updated_supply.quantity_on_hand == 300

        second_saved_usage = db.session.get(ExperimentSupply, (experiment.id, ethanol.id))

        assert second_saved_usage.quantity_used == 300

def test_invalid_quantities(app):
    with app.app_context():
        ethanol = Supply(name='Ethanol', category='Solvent', unit='mL',
                         quantity_on_hand=100, reorder_threshold=100)

        experiment = Experiment(name='Proteomics Diagnosis', category='Biochemistry',
                                location='Lab A')

        db.session.add_all([ethanol, experiment])
        db.session.commit()


        with pytest.raises(ValueError, match="Quantity used must be a valid number"):
            record_supply_usage(experiment.id, ethanol.id, 'string')

        ethanol_supply = db.session.get(Supply, ethanol.id)
        assert ethanol_supply.quantity_on_hand == 100

        saved_usage = db.session.get(ExperimentSupply, (experiment.id, ethanol.id))
        assert saved_usage is None

def test_negative_quantities(app):
    with app.app_context():
        ethanol = Supply(name='Ethanol', category='Solvent', unit='mL',
                         quantity_on_hand=100, reorder_threshold=100)

        experiment = Experiment(name='Proteomics Diagnosis', category='Biochemistry',
                                location='Lab A')

        db.session.add_all([ethanol, experiment])
        db.session.commit()

        with pytest.raises(ValueError, match="Quantity used must be greater than 0"):
            record_supply_usage(experiment.id, ethanol.id, -1)

        ethanol_supply = db.session.get(Supply, ethanol.id)
        assert ethanol_supply.quantity_on_hand == 100

        saved_usage = db.session.get(ExperimentSupply, (experiment.id, ethanol.id))

        assert saved_usage is None

def test_rollback_on_commit_failure(app, monkeypatch):
    with app.app_context():
        ethanol = Supply(name='ethanol', category='Solvent', unit='mL',
                         quantity_on_hand=500, reorder_threshold=100)

        experiment = Experiment(name='Proteomics Diagnosis', category='Biochemistry',
                                location='Lab A')

        db.session.add_all([ethanol, experiment])
        db.session.commit()

        def fail_commit():
            raise RuntimeError("Simulated database commit failed")

        monkeypatch.setattr(db.session, 'commit', fail_commit)

        with pytest.raises(RuntimeError, match='Simulated database commit failed'):
            record_supply_usage(experiment.id, ethanol.id, 150)

        updated_supply = db.session.get(Supply, ethanol.id)
        assert updated_supply.quantity_on_hand == 500

        saved_usage = db.session.get(ExperimentSupply, (experiment.id, ethanol.id))
        assert saved_usage is None