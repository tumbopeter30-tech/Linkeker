# Content Platform Architecture

## System Overview

```
┌─────────────────────────────────────────────────┐
│              React Frontend (Port 3000)          │
├─────────────────────────────────────────────────┤
│  • User Interface (Pages & Components)          │
│  • State Management (Zustand)                   │
│  • API Client (Axios)                           │
│  • File Upload Handling                         │
└──────────────────────┬──────────────────────────┘
                       │
                       │ HTTP/REST
                       │
┌──────────────────────▼──────────────────────────┐
│         Flask Backend API (Port 5000)           │
├─────────────────────────────────────────────────┤
│  ┌────────────────────────────────────────┐   │
│  │ Routes Layer (Blueprints)              │   │
│  │ • auth_bp - Authentication             │   │
│  │ • content_bp - Content Management      │   │
│  │ • template_bp - Template Integration   │   │
│  │ • schedule_bp - Scheduling System      │   │
│  └────────────────────────────────────────┘   │
│                                                 │
│  ┌────────────────────────────────────────┐   │
│  │ Services Layer                         │   │
│  │ • file_service - Upload & Processing   │   │
│  │ • template_service - API Integration   │   │
│  │ • schedule_service - Task Scheduling   │   │
│  └────────────────────────────────────────┘   │
│                                                 │
│  ┌────────────────────────────────────────┐   │
│  │ Models Layer (SQLAlchemy ORM)          │   │
│  │ • User - User Accounts                 │   │
│  │ • Content - Uploaded Media             │   │
│  │ • Template - Design Templates          │   │
│  │ • ScheduledPost - Publishing Queue     │   │
│  └────────────────────────────────────────┘   │
└──────────────────────┬──────────────────────────┘
         ┌─────────────┼─────────────┬─────────────┐
         │             │             │             │
    ┌────▼────┐   ┌────▼────┐  ┌────▼────┐  ┌────▼────┐
    │ Database│   │ External │  │ Task    │  │ File    │
    │PostgreSQ│   │ APIs     │  │Scheduler│  │Storage  │
    │   L     │   │(CapCut,  │  │ (APSch.)│  │         │
    │         │   │ Canva)   │  │(Redis)  │  │(Local)  │
    └─────────┘   └──────────┘  └─────────┘  └─────────┘
```

## Data Flow

### 1. User Authentication
```
Frontend → Login Form → Backend API
↓
Backend → Hash Password → PostgreSQL
↓
Backend → Generate JWT Token → Frontend
↓
Frontend → Store Token → localStorage
↓
All subsequent requests include JWT token
```

### 2. Content Upload
```
Frontend → Select File → Validation
↓
Multipart Upload → Backend
↓
Backend → Validate Format/Size
↓
Backend → Save to uploads/ folder
↓
Backend → Generate Thumbnail (videos)
↓
Backend → Save Metadata → PostgreSQL
↓
Frontend → Display in Gallery
```

### 3. Template Integration
```
Frontend → Request Templates → Backend
↓
Backend → Call External API (CapCut/Canva)
↓
External API → Return Templates
↓
Backend → Cache & Format → Frontend
↓
Frontend → Display Template Gallery
↓
User → Select & Customize
↓
Backend → Save Configuration → PostgreSQL
```

### 4. Content Scheduling
```
Frontend → Set Date/Time/Platforms → Backend
↓
Backend → Create ScheduledPost Record
↓
Backend → APScheduler registers job
↓
At Scheduled Time:
  ├─ APScheduler triggers job
  ├─ Backend calls Social Media APIs
  ├─ Posts published to selected platforms
  ├─ Status updated to "published"
  └─ User notified
```

## Technology Stack Details

### Backend (Python/Flask)
**Core Framework**
- Flask: Web framework
- SQLAlchemy: ORM
- Flask-JWT-Extended: JWT authentication

**File Processing**
- Pillow: Image manipulation
- FFmpeg: Video processing
- Python-magic: File type detection

**Scheduling**
- APScheduler: Task scheduling
- Celery: Async task queue (optional)
- Redis: Message broker (optional)

**External APIs**
- Requests: HTTP client
- Instagram Graph API
- TikTok Open API
- YouTube Data API v3
- Twitter API v2

### Frontend (React/Node.js)
**Core**
- React 18: UI framework
- React Router v6: Navigation
- Zustand: State management

**UI & Styling**
- Tailwind CSS: Utility-first CSS
- React Dropzone: File upload
- React Big Calendar: Scheduling

**API & Utilities**
- Axios: HTTP client
- Date-fns: Date utilities

## Database Schema

### Users Table
```sql
CREATE TABLE users (
  id SERIAL PRIMARY KEY,
  username VARCHAR(80) UNIQUE NOT NULL,
  email VARCHAR(120) UNIQUE NOT NULL,
  password_hash VARCHAR(255) NOT NULL,
  full_name VARCHAR(120),
  profile_picture VARCHAR(255),
  bio TEXT,
  instagram_token VARCHAR(500),
  tiktok_token VARCHAR(500),
  youtube_token VARCHAR(500),
  twitter_token VARCHAR(500),
  capcut_token VARCHAR(500),
  canva_token VARCHAR(500),
  created_at TIMESTAMP DEFAULT NOW(),
  updated_at TIMESTAMP DEFAULT NOW()
);
```

### Contents Table
```sql
CREATE TABLE contents (
  id VARCHAR(36) PRIMARY KEY,
  user_id INTEGER NOT NULL REFERENCES users(id),
  title VARCHAR(255) NOT NULL,
  description TEXT,
  content_type VARCHAR(50), -- 'image' or 'video'
  file_path VARCHAR(500) NOT NULL,
  thumbnail_path VARCHAR(500),
  duration INTEGER, -- seconds for videos
  file_size INTEGER, -- bytes
  template_id VARCHAR(36) REFERENCES templates(id),
  edits_applied JSONB,
  status VARCHAR(50), -- 'draft', 'processing', 'ready', 'published'
  created_at TIMESTAMP DEFAULT NOW(),
  updated_at TIMESTAMP DEFAULT NOW()
);
```

### Templates Table
```sql
CREATE TABLE templates (
  id VARCHAR(36) PRIMARY KEY,
  creator_id INTEGER NOT NULL REFERENCES users(id),
  name VARCHAR(255) NOT NULL,
  description TEXT,
  category VARCHAR(100),
  source VARCHAR(50), -- 'capcut', 'canva', 'custom'
  external_id VARCHAR(255),
  template_url VARCHAR(500),
  thumbnail VARCHAR(500),
  config JSONB,
  preview_image VARCHAR(500),
  is_public BOOLEAN DEFAULT FALSE,
  created_at TIMESTAMP DEFAULT NOW(),
  updated_at TIMESTAMP DEFAULT NOW()
);
```

### ScheduledPosts Table
```sql
CREATE TABLE scheduled_posts (
  id VARCHAR(36) PRIMARY KEY,
  user_id INTEGER NOT NULL REFERENCES users(id),
  content_id VARCHAR(36) NOT NULL REFERENCES contents(id),
  scheduled_time TIMESTAMP NOT NULL,
  timezone VARCHAR(50),
  platforms JSONB, -- {'instagram': true, 'tiktok': false, ...}
  caption TEXT,
  hashtags JSONB, -- Array of hashtags
  status VARCHAR(50), -- 'scheduled', 'published', 'failed', 'cancelled'
  published_at TIMESTAMP,
  error_message TEXT,
  external_post_ids JSONB, -- {'instagram': 'post_id', ...}
  metrics JSONB, -- {'likes': 100, 'comments': 5, ...}
  created_at TIMESTAMP DEFAULT NOW(),
  updated_at TIMESTAMP DEFAULT NOW()
);
```

## API Architecture

### Request/Response Format
```json
Request Headers:
{
  "Content-Type": "application/json",
  "Authorization": "Bearer <jwt_token>"
}

Response Success (200):
{
  "message": "Operation completed",
  "data": { /* response data */ }
}

Response Error (4xx/5xx):
{
  "error": "Error description"
}
```

## Deployment Architecture

### Local Development
- Frontend: React dev server (hot reload)
- Backend: Flask dev server
- Database: PostgreSQL local instance

### Docker Deployment
- Frontend: Node container (React)
- Backend: Python container (Flask)
- Database: PostgreSQL container
- Redis: Cache/Message broker
- Volumes: Persistent data storage

### Production
- Frontend: NGINX serving static files
- Backend: Gunicorn + NGINX proxy
- Database: Managed PostgreSQL
- S3/Cloud Storage: File uploads
- CDN: Static asset delivery
- Redis Cloud: Caching & sessions

## Security Architecture

### Authentication
- JWT tokens in Authorization header
- Tokens stored in localStorage (frontend)
- HttpOnly cookies (future enhancement)
- Token expiration: 30 days

### File Security
- File type validation
- Size limits (500MB max)
- Virus scanning (future)
- Secure file paths

### API Security
- CORS enabled for development
- Rate limiting (future)
- Input validation & sanitization
- SQL injection prevention (ORM)

## Scalability Considerations

### Current Limitations
- Single server deployment
- Local file storage
- Synchronous task processing

### Future Improvements
- Horizontal scaling with load balancer
- Cloud storage (S3, Azure Blob)
- Celery for async processing
- Database replication
- CDN for static files
- Message queue for reliability

## Performance Optimization

### Frontend
- Code splitting by route
- Lazy loading components
- Image compression
- Browser caching
- Gzip compression

### Backend
- Database indexing
- Query optimization
- Caching layers
- Thumbnail pre-generation
- Async file processing

## Monitoring & Logging

### Metrics to Track
- API response times
- Error rates
- User engagement
- File upload success rate
- Scheduled post delivery rate
- Database query performance

### Logging Strategy
- Application logs (Flask)
- Error tracking (Sentry - future)
- Access logs (NGINX)
- Database logs (PostgreSQL)
