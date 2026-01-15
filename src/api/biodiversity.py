from flask import Blueprint, jsonify, abort, request
from ..models import Biodiversity, Habitat, Species, db

bp_biodiversity = Blueprint('biodiversity', __name__, url_prefix='/biodiversity')

@bp_biodiversity.route('', methods=['GET'])
def index():
    bios = Biodiversity.query.all()
    result = []
    for b in bios:
        result.append(b.serialize())
    return jsonify(result)

@bp_biodiversity.route('/<int:id>', methods=['GET'])
def show(id: int):
    b = Biodiversity.query.get_or_404(id)
    return jsonify(b.serialize())

@bp_biodiversity.route('', methods=['POST'])
def create():
    data = request.json
    required_fields = ['species_id','habitat_id', 'food_sources', 'migration_patterns', 'climate_change_effects', 'human_activity_effects', 'breeding']
    if not data or not all(field in data for field in required_fields):
        return abort(400)
    if not Habitat.query.filter_by(id=data['habitat_id']).first():
        return abort(400)
    if not Species.query.filter_by(id=data['species_id']).first():
        return abort(400)
    b = Biodiversity(
        species_id = data['species_id'],
        habitat_id = data['habitat_id'], 
        food_sources = data['food_sources'], 
        migration_patterns = data['migration_patterns'],
        climate_change_effects = data['climate_change_effects'], 
        human_activity_effects = data['human_activity_effects'], 
        breeding = data['breeding']
    )

    db.session.add(b)
    db.session.commit()
    return jsonify(b.serialize())

@bp_biodiversity.route('/<int:id>', methods=['PUT'])
def update(id: int):
    b = Biodiversity.query.get_or_404(id)
    data = request.json
    if not data:
        return abort(400)
    if 'species_id' in data:
        if not Species.query.filter_by(id=data['species_id']).first():
            return abort(400)
        b.species_id = data['species_id']
    if 'habitat_id' in data:
        if not Habitat.query.filter_by(id=data['habitat_id']).first():
            return abort(400)
        b.habitat_id = data['habitat_id']
    if 'food_sources' in data:
        b.food_sources = data['food_sources']
    if 'migration_patterns' in data:
        b.migration_patterns = data['migration_patterns']
    if 'climate_change_effects' in data:
        b.climate_change_effects = data['climate_change_effects']
    if 'human_activity_effects' in data:
        b.human_activity_effects = data['human_activity_effects']
    if 'breeding' in data:
        b.breeding = data['breeding']
    
    db.session.commit()
    return jsonify(b.serialize())

@bp_biodiversity.route('/<int:id>', methods=['DELETE'])
def delete(id: int):
    b = Biodiversity.query.get_or_404(id)
    try:
        db.session.delete(b)
        db.session.commit()
        return jsonify(True)
    except:
        return jsonify(False)