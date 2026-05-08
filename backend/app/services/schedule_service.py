from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.triggers.date import DateTrigger
from app.models import ScheduledPost, Content
from app import db
import requests
from datetime import datetime, timezone
from flask import current_app

# Global scheduler instance
scheduler = BackgroundScheduler()

def init_scheduler(app):
    """Initialize scheduler"""
    if not scheduler.running:
        scheduler.start()
        # Load pending scheduled posts
        with app.app_context():
            load_pending_posts()

def load_pending_posts():
    """Load pending scheduled posts into scheduler"""
    pending = ScheduledPost.query.filter_by(status='scheduled').all()
    for post in pending:
        schedule_post_job(post.id)

def schedule_post_job(post_id):
    """Schedule a post to be published at scheduled time"""
    post = ScheduledPost.query.get(post_id)
    
    if not post or post.status != 'scheduled':
        return
    
    # Create trigger for scheduled time
    trigger = DateTrigger(run_date=post.scheduled_time)
    
    # Schedule the job
    scheduler.add_job(
        publish_post,
        trigger=trigger,
        args=[post_id],
        id=f'post_{post_id}',
        replace_existing=True
    )

def publish_post(post_id):
    """Publish scheduled post to social media"""
    from app import create_app
    app = create_app()
    
    with app.app_context():
        post = ScheduledPost.query.get(post_id)
        
        if not post:
            return
        
        content = Content.query.get(post.content_id)
        if not content:
            return
        
        try:
            # Publish to Instagram
            if post.instagram_enabled:
                instagram_post_id = publish_to_instagram(content, post)
                post.instagram_post_id = instagram_post_id
            
            # Update post status
            post.status = 'published'
            post.published_at = datetime.utcnow()
            
            db.session.commit()
            
        except Exception as e:
            post.status = 'failed'
            post.error_message = str(e)
            db.session.commit()

def publish_to_instagram(content, post):
    """Publish to Instagram using Instagram Graph API"""
    user = content.author
    
    if not user.instagram_token:
        raise Exception("Instagram token not configured")
    
    # This is a placeholder - actual implementation depends on your Instagram setup
    # Using Instagram Business Account Graph API
    
    api_url = "https://graph.instagram.com/v18.0/me/media"
    
    headers = {
        'Authorization': f'Bearer {user.instagram_token}'
    }
    
    # Prepare file based on content type
    files = {'file': open(f"uploads/{content.file_path}", 'rb')}
    
    data = {
        'caption': post.caption,
        'media_type': 'VIDEO' if content.content_type == 'video' else 'IMAGE'
    }
    
    try:
        response = requests.post(api_url, headers=headers, files=files, data=data)
        response.raise_for_status()
        return response.json().get('id')
    except Exception as e:
        raise Exception(f"Instagram publish failed: {str(e)}")

def cancel_scheduled_post(post_id):
    """Cancel a scheduled post job"""
    job_id = f'post_{post_id}'
    try:
        scheduler.remove_job(job_id)
    except Exception as e:
        print(f"Error removing job: {e}")
