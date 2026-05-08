from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app import db
from app.models import Template
from app.services.template_service import fetch_capcut_templates, fetch_canva_templates
from datetime import datetime

bp = Blueprint('template', __name__, url_prefix='/api/templates')

@bp.route('/capcut', methods=['GET'])
@jwt_required()
def get_capcut_templates():
    """Fetch templates from CapCut"""
    category = request.args.get('category')
    
    try:
        templates = fetch_capcut_templates(category)
        return jsonify({
            'source': 'capcut',
            'templates': templates,
            'total': len(templates)
        }), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@bp.route('/canva', methods=['GET'])
@jwt_required()
def get_canva_templates():
    """Fetch templates from Canva"""
    category = request.args.get('category')
    
    try:
        templates = fetch_canva_templates(category)
        return jsonify({
            'source': 'canva',
            'templates': templates,
            'total': len(templates)
        }), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@bp.route('/saved', methods=['GET'])
@jwt_required()
def get_saved_templates():
    """Get user's saved templates"""
    user_id = get_jwt_identity()
    templates = Template.query.filter_by(creator_id=user_id).all()
    
    return jsonify({
        'templates': [t.to_dict() for t in templates],
        'total': len(templates)
    }), 200

@bp.route('/save', methods=['POST'])
@jwt_required()
def save_template():
    """Save a template from CapCut or Canva"""
    user_id = get_jwt_identity()
    data = request.get_json()
    
    template = Template(
        creator_id=user_id,
        name=data.get('name', 'Untitled Template'),
        description=data.get('description'),
        category=data.get('category'),
        source=data.get('source'),  # 'capcut' or 'canva'
        external_id=data.get('external_id'),
        template_url=data.get('template_url'),
        thumbnail=data.get('thumbnail'),
        config=data.get('config', {})
    )
    
    db.session.add(template)
    db.session.commit()
    
    return jsonify({
        'message': 'Template saved successfully',
        'template': template.to_dict()
    }), 201

@bp.route('/<template_id>', methods=['GET'])
@jwt_required()
def get_template(template_id):
    """Get template details"""
    template = Template.query.get(template_id)
    
    if not template:
        return jsonify({'error': 'Template not found'}), 404
    
    # Check authorization if not public
    user_id = get_jwt_identity()
    if not template.is_public and template.creator_id != user_id:
        return jsonify({'error': 'Unauthorized'}), 403
    
    return jsonify(template.to_dict()), 200

@bp.route('/<template_id>/edit', methods=['PUT'])
@jwt_required()
def edit_template(template_id):
    """Edit template configuration"""
    user_id = get_jwt_identity()
    template = Template.query.get(template_id)
    
    if not template or template.creator_id != user_id:
        return jsonify({'error': 'Template not found or unauthorized'}), 404
    
    data = request.get_json()
    
    if 'name' in data:
        template.name = data['name']
    if 'description' in data:
        template.description = data['description']
    if 'config' in data:
        template.config = data['config']
    
    template.updated_at = datetime.utcnow()
    db.session.commit()
    
    return jsonify({
        'message': 'Template updated successfully',
        'template': template.to_dict()
    }), 200

@bp.route('/<template_id>', methods=['DELETE'])
@jwt_required()
def delete_template(template_id):
    """Delete template"""
    user_id = get_jwt_identity()
    template = Template.query.get(template_id)
    
    if not template or template.creator_id != user_id:
        return jsonify({'error': 'Template not found or unauthorized'}), 404
    
    db.session.delete(template)
    db.session.commit()
    
    return jsonify({'message': 'Template deleted successfully'}), 200
