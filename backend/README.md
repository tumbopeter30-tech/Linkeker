# Backend README

## Prerequisites
- Python 3.8+
- PostgreSQL 12+
- FFmpeg (for video processing)
- Redis (optional, for Celery)

## Local Development Setup

### 1. Create Virtual Environment
```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Database Setup
```bash
# Create PostgreSQL database
createdb content_platform

# Or use PostgreSQL GUI tool
```

### 4. Environment Configuration
```bash
cp .env.example .env

# Edit .env with your configuration:
# - DATABASE_URL: PostgreSQL connection string
# - JWT_SECRET_KEY: Random secret key
# - API Keys: CapCut and Canva API keys
```

### 5. Run Development Server
```bash
python run.py
```

The API will be available at `http://localhost:5000`

## API Documentation

### Response Format
All responses are JSON with the following structure:
```json
{
  "message": "Operation description",
  "data": { /* response data */ },
  "error": "Error message (if applicable)"
}
```

### Authentication
Include JWT token in headers:
```
Authorization: Bearer <access_token>
```

## Database Models

### User
- username (unique)
- email (unique)
- password_hash
- full_name, profile_picture, bio
- Social media tokens
- Created/Updated timestamps

### Content
- title, description
- content_type (image/video)
- file_path, thumbnail_path
- file_size, duration
- status (draft, processing, ready, published)
- template_id, edits_applied

### Template
- name, description, category
- source (capcut, canva, custom)
- external_id, template_url
- config (JSON configuration)
- is_public flag

### ScheduledPost
- user_id, content_id
- scheduled_time, timezone
- platforms (JSON: Instagram, TikTok, YouTube, Twitter)
- caption, hashtags
- status (scheduled, published, failed)
- metrics

## File Upload

### Supported Formats
- Images: JPG, PNG, GIF
- Videos: MP4, MOV, AVI, WebM
- Max size: 500MB

### Upload Endpoint
```
POST /api/content/upload
Content-Type: multipart/form-data

file: <binary>
title: "Content Title"
description: "Optional description"
```

## Scheduling

### How It Works
1. User creates scheduled post with future date/time
2. APScheduler stores the job
3. At scheduled time, job triggers automatically
4. Content publishes to selected platforms
5. Status updated to "published" or "failed"

### Timezone Support
All times are converted to user's timezone before scheduling.

## External API Integration

### CapCut API
- Endpoint: `https://api.capcut.com/v1`
- Get templates: `GET /templates?category=<category>`
- Apply template: `POST /apply-template`

### Canva API
- Endpoint: `https://api.canva.com/v1`
- Search templates: `GET /templates/search?query=<query>`
- Apply template: `POST /apply-template`

## Social Media Publishing

### Instagram Graph API
- Requires Business Account
- Uses long-lived access tokens
- Supports image and video uploads

### TikTok Open API
- Requires Creator Marketplace approval
- Token-based authentication
- Rate limited

### YouTube Data API v3
- Requires OAuth 2.0 authentication
- Video metadata configuration
- Thumbnail support

### Twitter API v2
- Bearer token authentication
- Text-only tweets (Media upload planned)

## Error Handling

### Common Errors
- 400: Bad Request - Invalid parameters
- 401: Unauthorized - Missing or invalid token
- 403: Forbidden - Insufficient permissions
- 404: Not Found - Resource doesn't exist
- 500: Server Error - Internal error

### Error Response
```json
{
  "error": "Error message"
}
```

## Logging

Check logs for debugging:
```bash
# Application logs printed to console
# Set FLASK_DEBUG=False for production
```

## Performance Tips

1. **Image Compression**: Automatically compresses uploaded images
2. **Thumbnail Generation**: FFmpeg creates video thumbnails
3. **Async Publishing**: Use Celery for heavy operations
4. **Database Indexing**: Add indexes on frequently queried fields

## Production Deployment

### Using Gunicorn
```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 run:app
```

### Using Docker
```bash
docker build -t content-platform-backend .
docker run -p 5000:5000 content-platform-backend
```

### Environment Variables for Production
- Set `FLASK_ENV=production`
- Generate secure `JWT_SECRET_KEY`
- Use strong database credentials
- Enable HTTPS
- Set proper CORS origins

## Testing

```bash
pytest tests/
```

## Security Notes

1. Never commit `.env` files with real credentials
2. Use environment variables for all secrets
3. Enable HTTPS in production
4. Validate and sanitize all inputs
5. Implement rate limiting
6. Use secure password hashing (already implemented)

## Troubleshooting

### Database Connection Error
```
Check DATABASE_URL format:
postgresql://username:password@host:port/database
```

### FFmpeg Not Found
```bash
# Install FFmpeg:
# Ubuntu/Debian: sudo apt-get install ffmpeg
# macOS: brew install ffmpeg
# Windows: Download from https://ffmpeg.org/download.html
```

### Port Already in Use
```bash
# Change port in run.py or use:
python run.py --port 5001
```

## Performance Considerations

- Use Redis for caching templates
- Implement database connection pooling
- Enable gzip compression
- Use CDN for uploaded files
- Implement pagination for large queries
