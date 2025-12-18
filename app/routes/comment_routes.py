
from flask import Blueprint, request, jsonify
from app import db
from app.models.comment import Comment

comment_bp = Blueprint('comments', __name__)

@comment_bp.route('/tasks/<int:task_id>/comments', methods=['POST'])
def add_comment(task_id):
    data = request.get_json()
    comment = Comment(task_id=task_id, text=data['text'])
    db.session.add(comment)
    db.session.commit()
    return jsonify({"message": "Comment added"}), 201

@comment_bp.route('/comments/<int:comment_id>', methods=['PUT'])
def edit_comment(comment_id):
    data = request.get_json()
    comment = Comment.query.get_or_404(comment_id)
    comment.text = data['text']
    db.session.commit()
    return jsonify({"message": "Comment updated"})

@comment_bp.route('/comments/<int:comment_id>', methods=['DELETE'])
def delete_comment(comment_id):
    comment = Comment.query.get_or_404(comment_id)
    db.session.delete(comment)
    db.session.commit()
    return jsonify({"message": "Comment deleted"})
