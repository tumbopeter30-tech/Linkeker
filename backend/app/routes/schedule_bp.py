from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app import db
from app.models import ScheduledPost, Content
from app.services.schedule_service import schedule_post_job
from datetime import datetime
import pytz

bp = Blueprint('schedule', __name__, url_prefix='/api/schedule')

@bp.route('/create', methods=['POST'])
@jwt_required()
def create_scheduled_post():
    """Create a scheduled post"""
    user_id = get_jwt_identity()
    data = request.get_json()
    
    content_id = data.get('content_id')
    content = Content.query.get(content_id)
    
    if not content or content.user_id != user_id:
        return jsonify({'error': 'Content not found or unauthorized'}), 404
    
    try:
        # Parse scheduled time
        scheduled_time = datetime.fromisoformat(data.get('scheduled_time'))
        timezone = data.get('timezone', 'UTC')
        
        # Create scheduled post
        scheduled_post = ScheduledPost(
            user_id=user_id,
            content_id=content_id,
            scheduled_time=scheduled_time,
            timezone=timezone,
            instagram_enabled=True,
            caption=data.get('caption', ''),
            hashtags=data.get('hashtags', [])
        )
        
        db.session.add(scheduled_post)
        db.session.commit()
        
        # Schedule the job
        schedule_post_job(scheduled_post.id)
        
        return jsonify({
            'message': 'Post scheduled successfully',
            'scheduled_post': scheduled_post.to_dict()
        }), 201
        
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@bp.route('/user', methods=['GET'])
@jwt_required()
def get_user_scheduled_posts():
    """Get all scheduled posts for user"""
    user_id = get_jwt_identity()
    status = request.args.get('status')
    
    query = ScheduledPost.query.filter_by(user_id=user_id)
    if status:
        query = query.filter_by(status=status)
    
    posts = query.order_by(ScheduledPost.scheduled_time.desc()).all()
    
    return jsonify({
        'scheduled_posts': [p.to_dict() for p in posts],
        'total': len(posts)
    }), 200

@bp.route('/<post_id>', methods=['GET'])
@jwt_required()
def get_scheduled_post(post_id):
    """Get scheduled post details"""
    user_id = get_jwt_identity()
    post = ScheduledPost.query.get(post_id)
    
    if not post or post.user_id != user_id:
        return jsonify({'error': 'Post not found or unauthorized'}), 404
    
    return jsonify(post.to_dict()), 200

@bp.route('/<post_id>', methods=['PUT'])
@jwt_required()
def update_scheduled_post(post_id):
    """Update scheduled post"""
    user_id = get_jwt_identity()
    post = ScheduledPost.query.get(post_id)
    
    if not post or post.user_id != user_id:
        return jsonify({'error': 'Post not found or unauthorized'}), 404
    
    if post.status == 'published':
        return jsonify({'error': 'Cannot modify published posts'}), 400
    
    data = request.get_json()
    
    if 'scheduled_time' in data:
        post.scheduled_time = datetime.fromisoformat(data['scheduled_time'])
    if 'caption' in data:
        post.caption = data['caption']
    if 'hashtags' in data:
        post.hashtags = data['hashtags']
    
    post.updated_at = datetime.utcnow()
    db.session.commit()
    
    return jsonify({
        'message': 'Scheduled post updated successfully',
        'scheduled_post': post.to_dict()
    }), 200

@bp.route('/<post_id>/cancel', methods=['POST'])
@jwt_required()
def cancel_scheduled_post(post_id):
    """Cancel a scheduled post"""
    user_id = get_jwt_identity()
    post = ScheduledPost.query.get(post_id)
    
    if not post or post.user_id != user_id:
        return jsonify({'error': 'Post not found or unauthorized'}), 404
    
    if post.status != 'scheduled':
        return jsonify({'error': 'Only scheduled posts can be cancelled'}), 400
    
    post.status = 'cancelled'
    db.session.commit()
    
    return jsonify({
        'message': 'Scheduled post cancelled successfully',
        'scheduled_post': post.to_dict()
    }), 200
