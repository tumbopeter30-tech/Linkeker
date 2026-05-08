from app import db
from datetime import datetime
import uuid

class Content(db.Model):
    __tablename__ = 'contents'
    
    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    title = db.Column(db.String(255), nullable=False)
    description = db.Column(db.Text)
    content_type = db.Column(db.String(50), nullable=False)  # 'image', 'video'
    file_path = db.Column(db.String(500), nullable=False)
    thumbnail_path = db.Column(db.String(500))
    duration = db.Column(db.Integer)  # For videos, in seconds
    file_size = db.Column(db.Integer)  # In bytes
    
    # Editing and templates
    template_id = db.Column(db.String(36), db.ForeignKey('templates.id'))
    edits_applied = db.Column(db.JSON)  # Store editing parameters
    
    # Status tracking
    status = db.Column(db.String(50), default='draft')  # draft, processing, ready, published
    
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    template = db.relationship('Template', backref='used_in_contents')
    scheduled_posts = db.relationship('ScheduledPost', backref='content', lazy=True, cascade='all, delete-orphan')
    
    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'content_type': self.content_type,
            'file_path': self.file_path,
            'thumbnail_path': self.thumbnail_path,
            'status': self.status,
            'template_id': self.template_id,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat()
        }
