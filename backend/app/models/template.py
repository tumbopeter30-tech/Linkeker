from app import db
from datetime import datetime
import uuid

class Template(db.Model):
    __tablename__ = 'templates'
    
    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    creator_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    name = db.Column(db.String(255), nullable=False)
    description = db.Column(db.Text)
    category = db.Column(db.String(100))  # 'captions', 'filters', 'transitions', 'effects', 'layouts'
    
    # Template source
    source = db.Column(db.String(50))  # 'capcut', 'canva', 'custom'
    external_id = db.Column(db.String(255))  # ID from CapCut or Canva
    template_url = db.Column(db.String(500))
    thumbnail = db.Column(db.String(500))
    
    # Template configuration
    config = db.Column(db.JSON)  # Stores editing parameters and customization options
    preview_image = db.Column(db.String(500))
    
    # Metadata
    is_public = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'description': self.description,
            'category': self.category,
            'source': self.source,
            'thumbnail': self.thumbnail,
            'preview_image': self.preview_image,
            'is_public': self.is_public,
            'created_at': self.created_at.isoformat()
        }
