from flask import Blueprint, jsonify, abort, request
from ..models import User, db
from hashlib import sha512
from secrets import token_hex

def scramble(password: str):
    """Hash and salt the given password"""
    salt = token_hex(16)
    return sha512((password + salt).encode('utf-8')).hexdigest()

bp_users = Blueprint('users', __name__, url_prefix='/users')

@bp_users.route('', methods=['GET'])
def index():
    users = User.query.all()
    results = []
    for u in users:
        results.append(u.serialize())
    return jsonify(results)

@bp_users.route('/<int:id>', methods=['GET'])
def show(id: int):
    u = User.query.get_or_404(id)
    return jsonify(u.serialize())

@bp_users.route('', methods=['POST'])
def create():
    data = request.json
    required_fields = ['user_name', 'password', 'first_name', 'last_name', 'license_num']
    if not data or not all(field in data for field in required_fields):
        return abort(400)
    if len(data['user_name']) < 3 or len(data['password']) < 5:
        return abort(400)
    if User.query.filter_by(user_name=data['user_name']).first():
        return abort(400)
    u = User(
        user_name = data['user_name'],
        password = scramble(data['password']),
        first_name = data['first_name'],
        last_name = data['last_name'],
        license_num = data['license_num'],
        employed_at = None
    )
    employed_at = data['employed_at']
    if employed_at:
        u.employed_at = employed_at
    db.session.add(u)
    db.session.commit()
    return jsonify(u.serialize())

@bp_users.route('/<int:id>', methods=['PATCH','PUT'])
def update(id: int):
    u = User.query.get_or_404(id)
    updated = False
    data = request.json
    if 'user_name' in data:
        if len(data['user_name']) < 3: 
            return abort(400)
        if User.query.filter_by(user_name=data['user_name']).filter(User.id != id).first():
            return abort(400)
        u.user_name = data['user_name']
        updated = True
    if 'password' in data:
        if len(data['password']) < 8:
            return abort(400)
        u.password = scramble(data['password'])
        updated = True
    if 'first_name' in data:
        u.first_name = data['first_name']
        updated = True
    if 'last_name' in data:
        u.last_name = data['last_name']
        updated = True
    if 'license_num' in data:
        u.license_num = data['license_num']
        updated = True
    if 'employed_at' in data:
        u.employed_at = data['employed_at']
        updated = True
    if not updated:
        return abort(400)
    try:
        db.session.commit()
        return jsonify(u.serialize())
    except:
        return jsonify(False)   

@bp_users.route('/<int:id>', methods=['DELETE'])
def delete(id: int):
    u = User.query.get_or_404(id)
    try:
        db.session.delete(u)
        db.session.commit()
        return jsonify(True)
    except:
        return jsonify(False)