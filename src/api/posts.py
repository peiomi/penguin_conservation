from flask import Blueprint, jsonify, abort, request
from ..models import Post, db

bp_posts = Blueprint('posts', __name__, url_prefix='/posts')

@bp_posts.route('', methods=['GET'])
def index():
    posts = Post.query.all()
    results = []
    for p in posts:
        results.append(p.serialize())
    return jsonify(results)

@bp_posts.route('/<int:id>', methods=['GET'])
def show(id: int):
    p = Post.query.get_or_404(id)
    return jsonify(p.serialize())

@bp_posts.route('', methods=['POST'])
def create():
    if 'user_id' not in request.json or 'content' not in request.json:
        return abort(400)
        
    p = Post(
        user_id=request.json['user_id'],
        content=request.json['content']
    )
    db.session.add(p)
    db.session.commit()
    return jsonify(p.serialize())

@bp_posts.route('/<int:id>', methods=['DELETE'])
def delete(id: int):
    p = Post.query.get_or_404(id)
    try:
        db.session.delete(p)
        db.session.commit()
        return jsonify(True)
    except:
        return jsonify(False)