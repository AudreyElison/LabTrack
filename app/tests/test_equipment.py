from app.extensions import db
from app.models import Equipment

def test_create_equipment(app):
    with app.app_context():

        ph_meter = Equipment(name='pH Meter', category='Sensor',
                             location='Lab B')

        db.session.add(ph_meter)
        db.session.commit()

        saved_equipment = db.session.get(Equipment, ph_meter.id)

        assert saved_equipment is not None
        assert saved_equipment.name == 'pH Meter'
        assert saved_equipment.category == 'Sensor'
        assert saved_equipment.location == 'Lab B'

def test_update_equipment(app):
    with app.app_context():

        ph_meter = Equipment(name='pH Meter', category='Sensor',
                             location='Lab B')

        db.session.add(ph_meter)
        db.session.commit()

        ph_meter.status = 'in_use'
        db.session.commit()

        updated_ph_meter = db.session.get(Equipment, ph_meter.id)

        assert updated_ph_meter.status == 'in_use'
        assert updated_ph_meter.name == 'pH Meter'

def test_delete_equipment(app):
    with app.app_context():

        ph_meter = Equipment(name='pH Meter', category='Sensor',
                             location='Lab B')

        db.session.add(ph_meter)
        db.session.commit()

        ph_meter_id = ph_meter.id

        db.session.delete(ph_meter)
        db.session.commit()

        deleted_equipment = db.session.get(Equipment, ph_meter_id)

        assert deleted_equipment is None

def test_equipment_database_starts_empty(app):
    with app.app_context():
        equipment = db.session.query(Equipment).all()

        assert len(equipment) == 0

