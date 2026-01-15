from flask import Blueprint, jsonify, abort, request
from ..models import Species, db

bp_species = Blueprint('species', __name__, url_prefix='/species')

@bp_species.route('', methods=['GET'])
def index():
    species = Species.query.all()
    result = []
    for s in species:
        result.append(s.serialize())
    return jsonify(result)

@bp_species.route('/<int:id>', methods=['GET'])
def show(id: int):
    s = Species.query.get_or_404(id)
    return jsonify(s.serialize())

@bp_species.route('', methods=['POST'])
def create():
    data = request.json
    if not data or 'scientific_name' not in data or 'conservation_status' not in data:
        return abort(400)
    
    scientific_name = data['scientific_name']
    common_name = data['common_name']
    conservation_status = data['conservation_status']

    if Species.query.filter_by(scientific_name=scientific_name).first():
        return abort(400)
    
    s = Species(
        scientific_name = scientific_name,
        common_name = None,
        conservation_status = conservation_status
    )
    if common_name:
        s.common_name = common_name
    db.session.add(s)
    db.session.commit()
    return jsonify(s.serialize())

@bp_species.route('/<int:id>', methods=['PUT'])
def update(id: int):
    s = Species.query.get_or_404(id)
    data = request.json
    if 'scientific_name' in data:
        scientific_name = data['scientific_name']
        if scientific_name is None or not scientific_name.strip() or not isinstance(scientific_name, str):
            return abort(400)
        existing = Species.query.filter_by(scientific_name=scientific_name).first()
        if existing and existing.id != id:
            return abort(400)
        s.scientific_name = scientific_name
    if 'common_name' in data:
        common_name = data['common_name']
        if not common_name.strip() or not isinstance(common_name, str):
            return abort(400)
        s.common_name = common_name
    if 'conservation_status' in data:
        conservation_status = data['conservation_status']
        if conservation_status is None or not conservation_status.strip() or not isinstance(conservation_status, str):
            return abort(400)
        s.conservation_status = conservation_status
    if not data:
        return abort(400)
    try:
        db.session.commit()
        return jsonify(s.serialize())
    except:
        return jsonify(False)
    
@bp_species.route('/<int:id>', methods=['DELETE'])
def delete(id: int):
    s = Species.query.get_or_404(id)
    try:
        db.session.delete(s)
        db.session.commit()
        return jsonify(True)
    except:
        return jsonify(False)

    

