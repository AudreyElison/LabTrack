from flask import Blueprint, jsonify
from app.extensions import db
from app.models import Supply


supply_bp = Blueprint('supplies', __name__, url_prefix='/api/supplies')

@supply_bp.route('/', methods=['GET'])
def get_supplies():
    supplies = db.session.execute(db.select(Supply)).scalars().all()

    supply_data = [
        {
            'id': supply.id,
            'name': supply.name,
            'category': supply.category,
            'unit': supply.unit,
            'quantity_on_hand': supply.quantity_on_hand,
            'reorder_threshold': supply.reorder_threshold,
            'lot_number': supply.lot_number,
            'manufacturer': supply.manufacturer,
            'storage_location': supply.storage_location
        }
        for supply in supplies]

    return jsonify(supply_data), 200

@supply_bp.route('/<int:supply_id>', methods=['GET'])
def get_supply(supply_id):
    supply = db.session.get(Supply, supply_id)

    if supply is None:
        return jsonify({'error': 'Supply not found'}), 404

    supply_data = {
            'id': supply.id,
            'name': supply.name,
            'category': supply.category,
            'unit': supply.unit,
            'quantity_on_hand': supply.quantity_on_hand,
            'reorder_threshold': supply.reorder_threshold,
            'lot_number': supply.lot_number,
            'manufacturer': supply.manufacturer,
            'storage_location': supply.storage_location}

    return jsonify(supply_data), 200