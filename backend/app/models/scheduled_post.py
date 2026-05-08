from app import db
from datetime import datetime
import uuid

class ScheduledPost(db.Model):
    __tablename__ = 'scheduled_posts'
    
    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    content_id = db.Column(db.String(36), db.ForeignKey('contents.id'), nullable=False)
    
    # Scheduling
    scheduled_time = db.Column(db.DateTime, nullable=False)
    timezone = db.Column(db.String(50), default='UTC')
    
    # Instagram publication
    instagram_enabled = db.Column(db.Boolean, default=True)
    caption = db.Column(db.Text)
    hashtags = db.Column(db.JSON)  # List of hashtags
    
    # Status
    status = db.Column(db.String(50), default='scheduled')  # scheduled, published, failed, cancelled
    published_at = db.Column(db.DateTime)
    error_message = db.Column(db.Text)
    
    # Post tracking
    instagram_post_id = db.Column(db.String(500))  # Instagram post ID
    metrics = db.Column(db.JSON)  # likes, comments, shares, views
    
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'content_id': self.content_id,
            'scheduled_time': self.scheduled_time.isoformat(),
            'caption': self.caption,
            'hashtags': self.hashtags,
            'instagram_post_id': self.instagram_post_id,
            'status': self.status,
            'published_at': self.published_at.isoformat() if self.published_at else None,
            'metrics': self.metrics,
            'created_at': self.created_at.isoformat()
        }
