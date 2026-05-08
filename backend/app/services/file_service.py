import os
import uuid
from werkzeug.utils import secure_filename
from flask import current_app
from PIL import Image
import subprocess

def allowed_file(filename):
    """Check if file extension is allowed"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in current_app.config['ALLOWED_EXTENSIONS']

def upload_file(file, user_id):
    """Upload and save file"""
    if not allowed_file(file.filename):
        return None
    
    # Create user directory
    user_dir = os.path.join(current_app.config['UPLOAD_FOLDER'], str(user_id))
    os.makedirs(user_dir, exist_ok=True)
    
    # Generate unique filename
    ext = os.path.splitext(file.filename)[1].lower()
    filename = f"{uuid.uuid4()}{ext}"
    filepath = os.path.join(user_dir, filename)
    
    # Save file
    file.save(filepath)
    
    # Return relative path for storage
    return os.path.join(str(user_id), filename)

def delete_file(file_path):
    """Delete a file"""
    if not file_path:
        return True
    
    full_path = os.path.join(current_app.config['UPLOAD_FOLDER'], file_path)
    
    try:
        if os.path.exists(full_path):
            os.remove(full_path)
        return True
    except Exception as e:
        print(f"Error deleting file {full_path}: {e}")
        return False

def process_video_thumbnail(file_path):
    """Extract thumbnail from video"""
    full_path = os.path.join(current_app.config['UPLOAD_FOLDER'], file_path)
    thumbnail_path = file_path.rsplit('.', 1)[0] + '_thumb.jpg'
    thumbnail_full_path = os.path.join(current_app.config['UPLOAD_FOLDER'], thumbnail_path)
    
    try:
        # Use ffmpeg to extract first frame
        cmd = [
            'ffmpeg',
            '-i', full_path,
            '-ss', '00:00:00.000',
            '-vf', 'scale=320:-1',
            '-vframes', '1',
            thumbnail_full_path
        ]
        
        subprocess.run(cmd, check=True, capture_output=True)
        return thumbnail_path
    except Exception as e:
        print(f"Error creating thumbnail: {e}")
        return None

def get_file_url(file_path):
    """Get public URL for file"""
    if not file_path:
        return None
    return f"/uploads/{file_path}"

def compress_image(file_path, quality=85):
    """Compress image file"""
    full_path = os.path.join(current_app.config['UPLOAD_FOLDER'], file_path)
    
    try:
        img = Image.open(full_path)
        img.save(full_path, quality=quality, optimize=True)
        return True
    except Exception as e:
        print(f"Error compressing image: {e}")
        return False
