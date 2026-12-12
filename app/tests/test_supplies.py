from app.extensions import db
from app.models import Supply


def test_create_supply(app):
    with app.app_context():

        ethanol = Supply(name='Ethanol', category='Solvent', unit='mL',
                         quantity_on_hand=500, reorder_threshold=100)

        db.session.add(ethanol)
        db.session.commit()

        saved_supply = db.session.get(Supply, ethanol.id)

        assert saved_supply is not None
        assert saved_supply.name == 'Ethanol'
        assert saved_supply.quantity_on_hand == 500
        assert saved_supply.unit == 'mL'

def test_update_supply(app):
    with app.app_context():

        ethanol = Supply(name='Ethanol', category='Solvent', unit='mL',
                         quantity_on_hand=500, reorder_threshold=100)

        db.session.add(ethanol)
        db.session.commit()

        ethanol.quantity_on_hand = 350
        db.session.commit()

        updated_supply = db.session.get(Supply, ethanol.id)

        assert updated_supply.quantity_on_hand == 350
        assert updated_supply.name == 'Ethanol'

def test_delete_supply(app):
    with app.app_context():

        ethanol = Supply(name='Ethanol', category='Solvent', unit='mL',
                         quantity_on_hand=500, reorder_threshold=100)

        db.session.add(ethanol)
        db.session.commit()

        supply_id = ethanol.id

        db.session.delete(ethanol)
        db.session.commit()

        deleted_supply = db.session.get(Supply, supply_id)

        assert deleted_supply is None

def test_supply_database_starts_empty(app):
    with app.app_context():
        supplies = db.session.query(Supply).all()

        assert len(supplies) == 0