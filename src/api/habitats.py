from flask import Blueprint, jsonify, abort, request
from ..models import Habitat, db

bp_habitats = Blueprint('habitats', __name__, url_prefix='/habitats')

@bp_habitats.route('', methods=['GET'])
def index():
    habitats = Habitat.query.all()
    result = []
    for h in habitats:
        result.append(h.serialize())
    return jsonify(result)

@bp_habitats.route('/<int:id>', methods=['GET'])
def show(id: int):
    h = Habitat.query.get_or_404(id)
    return jsonify(h.serialize())


@bp_habitats.route('', methods=['POST'])
def create():
    data = request.json
    if not data or 'country' not in data or 'city' not in data:
        return abort(400)
    h = Habitat(
        country = data['country'],
        city = data['city'],
        conservatory_name = None
    )
    if data['conservatory_name']:
        h.conservatory_name = data['conservatory_name']
    db.session.add(h)
    db.session.commit()
    return jsonify(h.serialize())

@bp_habitats.route('/<int:id>', methods=['PUT'])
def update(id: int):
    h = Habitat.query.get_or_404(id)
    data = request.json
    if not data:
        return abort(400)
    
    if 'country' in data:
        country = data['country']
        if country is None or not country.strip() or not isinstance(country, str):
            return abort(400)
        h.country = country
    if 'city' in data:
        city = data['city']
        if city is None or not city.strip() or not isinstance(city, str):
            return abort(400)
        h.city = city
    if 'conservatory_name' in data:
        conservatory_name = data['conservatory_name']
        if not conservatory_name.strip() or not isinstance(conservatory_name, str):
            return abort(400)
        h.conservatory_name = data['conservatory_name']
    
    db.session.commit()
    return jsonify(h.serialize())

@bp_habitats.route('/<int:id>', methods=['DELETE'])
def delete(id: int):
    h = Habitat.query.get_or_404(id)
    try:
        db.session.delete(h)
        db.session.commit()
        return jsonify(True)
    except:
        return jsonify(False)