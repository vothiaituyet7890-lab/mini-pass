from flask import Blueprint, request, jsonify
from models import db, Post

api_bp = Blueprint('api', __name__)

@api_bp.route('/posts', methods=['GET'])
def list_posts():
    posts = Post.query.all()
    return jsonify([{'id':p.id,'title':p.title,'body':p.body} for p in posts])

@api_bp.route('/posts', methods=['POST'])
def create_post():
    data = request.json or {}
    p = Post(title=data.get('title',''), body=data.get('body',''))
    db.session.add(p)
    db.session.commit()
    return jsonify({'id':p.id,'title':p.title,'body':p.body}), 201

@api_bp.route('/posts/<int:post_id>', methods=['PUT','PATCH'])
def update_post(post_id):
    p = Post.query.get_or_404(post_id)
    data = request.json or {}
    p.title = data.get('title', p.title)
    p.body = data.get('body', p.body)
    db.session.commit()
    return jsonify({'id':p.id,'title':p.title,'body':p.body})

@api_bp.route('/posts/<int:post_id>', methods=['DELETE'])
def delete_post(post_id):
    p = Post.query.get_or_404(post_id)
    db.session.delete(p)
    db.session.commit()
    return '', 204
