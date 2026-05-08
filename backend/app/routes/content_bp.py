from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app import db
from app.models import Content, Template
from app.services.file_service import upload_file, delete_file, process_video_thumbnail
from datetime import datetime
import os

bp = Blueprint('content', __name__, url_prefix='/api/content')

@bp.route('/upload', methods=['POST'])
@jwt_required()
def upload_content():
    """Upload content (image or video)"""
    user_id = get_jwt_identity()
    
    if 'file' not in request.files:
        return jsonify({'error': 'No file provided'}), 400
    
    file = request.files['file']
    title = request.form.get('title', 'Untitled')
    description = request.form.get('description', '')
    
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    
    # Upload file
    file_path = upload_file(file, user_id)
    
    if not file_path:
        return jsonify({'error': 'File upload failed'}), 400
    
    # Determine content type
    ext = os.path.splitext(file.filename)[1].lower()
    content_type = 'video' if ext in ['.mp4', '.mov', '.avi', '.webm'] else 'image'
    
    # Create content record
    content = Content(
        user_id=user_id,
        title=title,
        description=description,
        content_type=content_type,
        file_path=file_path,
        status='ready' if content_type == 'image' else 'processing'
    )
    
    # Process video thumbnail if video
    if content_type == 'video':
        thumbnail_path = process_video_thumbnail(file_path)
        content.thumbnail_path = thumbnail_path
    else:
        content.thumbnail_path = file_path
    
    content.file_size = file.content_length
    
    db.session.add(content)
    db.session.commit()
    
    return jsonify({
        'message': 'Content uploaded successfully',
        'content': content.to_dict()
    }), 201

@bp.route('/<content_id>', methods=['GET'])
@jwt_required()
def get_content(content_id):
    """Get content details"""
    user_id = get_jwt_identity()
    content = Content.query.get(content_id)
    
    if not content or content.user_id != user_id:
        return jsonify({'error': 'Content not found or unauthorized'}), 404
    
    return jsonify(content.to_dict()), 200

@bp.route('/user/contents', methods=['GET'])
@jwt_required()
def get_user_contents():
    """Get all contents for current user"""
    user_id = get_jwt_identity()
    contents = Content.query.filter_by(user_id=user_id).all()
    
    return jsonify({
        'contents': [c.to_dict() for c in contents],
        'total': len(contents)
    }), 200

@bp.route('/<content_id>', methods=['PUT'])
@jwt_required()
def update_content(content_id):
    """Update content"""
    user_id = get_jwt_identity()
    content = Content.query.get(content_id)
    
    if not content or content.user_id != user_id:
        return jsonify({'error': 'Content not found or unauthorized'}), 404
    
    data = request.get_json()
    
    if 'title' in data:
        content.title = data['title']
    if 'description' in data:
        content.description = data['description']
    if 'template_id' in data:
        content.template_id = data['template_id']
    if 'edits_applied' in data:
        content.edits_applied = data['edits_applied']
    
    content.updated_at = datetime.utcnow()
    db.session.commit()
    
    return jsonify({
        'message': 'Content updated successfully',
        'content': content.to_dict()
    }), 200

@bp.route('/<content_id>', methods=['DELETE'])
@jwt_required()
def delete_content(content_id):
    """Delete content"""
    user_id = get_jwt_identity()
    content = Content.query.get(content_id)
    
    if not content or content.user_id != user_id:
        return jsonify({'error': 'Content not found or unauthorized'}), 404
    
    # Delete file
    delete_file(content.file_path)
    if content.thumbnail_path:
        delete_file(content.thumbnail_path)
    
    db.session.delete(content)
    db.session.commit()
    
    return jsonify({'message': 'Content deleted successfully'}), 200

@bp.route('/<content_id>/apply-template', methods=['POST'])
@jwt_required()
def apply_template(content_id):
    """Apply template to content"""
    user_id = get_jwt_identity()
    content = Content.query.get(content_id)
    
    if not content or content.user_id != user_id:
        return jsonify({'error': 'Content not found or unauthorized'}), 404
    
    data = request.get_json()
    template_id = data.get('template_id')
    edits = data.get('edits', {})
    
    template = Template.query.get(template_id)
    if not template:
        return jsonify({'error': 'Template not found'}), 404
    
    content.template_id = template_id
    content.edits_applied = edits
    content.status = 'processing'
    
    db.session.commit()
    
    return jsonify({
        'message': 'Template applied successfully',
        'content': content.to_dict()
    }), 200
