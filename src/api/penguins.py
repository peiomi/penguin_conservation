from flask import Blueprint, jsonify, abort, request
from ..models import Penguin, Species, Habitat, db
from datetime import datetime, date

bp_penguins = Blueprint('penguins', __name__, url_prefix='/penguins')

@bp_penguins.route('', methods=['GET'])
def index():
    penguins = Penguin.query.all()
    result = []
    for p in penguins:
        result.append(p.serialize())
    return jsonify(result)

@bp_penguins.route('/<int:id>', methods=['GET'])
def show(id: int):
    p = Penguin.query.get_or_404(id)
    return jsonify(p.serialize())

@bp_penguins.route('', methods=['POST'])
def create():
    data = request.json
    required_fields = ['sex', 'species_id', 'habitat_id']
    if not data or not all(field in data for field in required_fields):
        return abort(400)
    name = data['name']
    sex = data['sex']
    species_id = data['species_id']
    habitat_id = data['habitat_id']
    date_hatched = data['date_hatched']
    if not Species.query.filter_by(id=species_id).first():
        return abort(400)
    if not Habitat.query.filter_by(id=habitat_id).first():
        return abort(400)
    
    p = Penguin(
        name = None,
        sex = sex,
        species_id = species_id,
        habitat_id = habitat_id,
        date_hatched = None
    )
    if name:
        p.name = name
    if date_hatched:
        try:
            date_hatched = datetime.strptime(date_hatched, "%Y-%m-%d").date()
            if date_hatched > date.today():
                return abort(400)
        except ValueError:
            return abort(400)
        p.date_hatched = date_hatched

    db.session.add(p)
    db.session.commit()
    return jsonify(p.serialize())

@bp_penguins.route('/<int:id>', methods=['PUT'])
def update(id: int):
    p = Penguin.query.get_or_404(id)
    data = request.json
    if not data:
        return abort(400)
    if 'name' in data:
        name = data['name']
        if name is not name.strip() or not isinstance(name, str):
            return abort(400)
        p.name = name
    if 'sex' in data:
        sex = data['sex']
        if sex is None or not sex.strip() or not isinstance(sex, str):
            return abort(400)
        p.sex = sex
    if 'species_id' in data:
        species_id = data['species_id']
        if species_id is None:
            return abort(400)
        if not Species.query.filter_by(id=species_id).first():
            return abort(400)
        p.species_id = species_id
    if 'habitat_id' in data:
        p.habitat_id = data['habitat_id']
    if 'date_hatched' in data:
        try:
            date_hatched = datetime.strptime(date_hatched, "%Y-%m-%d").date()
            if date_hatched > date.today():
                return abort(400)
        except ValueError:
            return abort(400)
    db.session.commit()
    return jsonify(p.serialize())

@bp_penguins.route('/<int:id>', methods=['DELETE'])
def delete(id: int):
    p = Penguin.query.get_or_404(id)
    try:
        db.session.delete(p)
        db.session.commit()
        return jsonify(True)
    except:
        return jsonify(False)
