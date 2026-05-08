# Social Media Content Management Platform

A comprehensive platform for social media users to upload, edit, schedule, and publish content across multiple platforms with AI-powered templates from CapCut and Canva.

## Features

### Core Features
- **User Authentication**: Secure registration and login with JWT tokens
- **Content Upload**: Upload images and videos with drag-and-drop support
- **Content Management**: Organize and manage your media library
- **Instagram Integration**: Connect your Instagram Business Account
- **Template Integration**: Fetch and apply templates from CapCut and Canva
- **Content Editing**: Simple instruction-based editing tools
- **Schedule Posts**: Schedule content to publish automatically at specific times on Instagram

### Content Editing
- Apply professional templates from CapCut and Canva
- Simple instruction-based editing interface
- Real-time preview
- Template customization

### Scheduling
- Calendar-based scheduling interface
- Multi-timezone support
- Instagram-specific captions and hashtags
- Automatic publishing at scheduled time to Instagram
- Post analytics and metrics

## Tech Stack

### Backend
- **Framework**: Flask
- **Database**: PostgreSQL
- **API**: RESTful API with JWT authentication
- **Task Scheduling**: APScheduler
- **Video Processing**: FFmpeg
- **Message Queue**: Celery + Redis (optional)

### Frontend
- **Framework**: React 18
- **Routing**: React Router
- **State Management**: Zustand
- **UI**: Tailwind CSS
- **HTTP Client**: Axios
- **File Upload**: React Dropzone
- **Calendar**: React Big Calendar

## Project Structure

```
idea/
├── backend/
│   ├── app/
│   │   ├── models/
│   │   │   ├── user.py
│   │   │   ├── content.py
│   │   │   ├── template.py
│   │   │   └── scheduled_post.py
│   │   ├── routes/
│   │   │   ├── auth_bp.py
│   │   │   ├── content_bp.py
│   │   │   ├── template_bp.py
│   │   │   └── schedule_bp.py
│   │   ├── services/
│   │   │   ├── file_service.py
│   │   │   ├── template_service.py
│   │   │   └── schedule_service.py
│   │   └── __init__.py
│   ├── config.py
│   ├── requirements.txt
│   ├── run.py
│   └── .env.example
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── ContentUpload.jsx
│   │   │   ├── ContentGallery.jsx
│   │   │   └── ScheduleView.jsx
│   │   ├── pages/
│   │   │   ├── LoginPage.jsx
│   │   │   ├── RegisterPage.jsx
│   │   │   └── Dashboard.jsx
│   │   ├── services/
│   │   │   ├── api.js
│   │   │   └── authStore.js
│   │   ├── App.jsx
│   │   ├── index.jsx
│   │   └── index.css
│   ├── public/
│   │   └── index.html
│   └── package.json
│
└── README.md
```

## Installation & Setup

### Prerequisites
- Python 3.8+
- Node.js 16+
- PostgreSQL 12+
- Redis (optional, for Celery)

### Backend Setup

1. **Clone and navigate to backend**
```bash
cd backend
```

2. **Create virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Set up PostgreSQL database**
```bash
createdb content_platform
```

5. **Configure environment variables**
```bash
cp .env.example .env
# Edit .env with your settings
```

6. **Run migrations (if using Alembic in future)**
```bash
# Currently, tables are created automatically on app start
```

7. **Start the backend server**
```bash
python run.py
```

The backend will be available at `http://localhost:5000`

### Frontend Setup

1. **Navigate to frontend**
```bash
cd frontend
```

2. **Install dependencies**
```bash
npm install
```

3. **Configure environment (optional)**
```bash
echo "REACT_APP_API_URL=http://localhost:5000/api" > .env.local
```

4. **Start development server**
```bash
npm start
```

The frontend will be available at `http://localhost:3000`

## API Endpoints

### Authentication
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - Login user
- `GET /api/auth/profile` - Get user profile
- `PUT /api/auth/profile` - Update profile

### Content
- `POST /api/content/upload` - Upload content
- `GET /api/content/:id` - Get content details
- `GET /api/content/user/contents` - Get all user contents
- `PUT /api/content/:id` - Update content
- `DELETE /api/content/:id` - Delete content
- `POST /api/content/:id/apply-template` - Apply template

### Templates
- `GET /api/templates/capcut` - Fetch CapCut templates
- `GET /api/templates/canva` - Fetch Canva templates
- `GET /api/templates/saved` - Get saved templates
- `POST /api/templates/save` - Save template
- `GET /api/templates/:id` - Get template details
- `PUT /api/templates/:id/edit` - Edit template
- `DELETE /api/templates/:id` - Delete template

### Scheduling
- `POST /api/schedule/create` - Create scheduled post for Instagram
- `GET /api/schedule/user` - Get scheduled posts
- `GET /api/schedule/:id` - Get scheduled post details
- `PUT /api/schedule/:id` - Update scheduled post
- `POST /api/schedule/:id/cancel` - Cancel scheduled post

## Database Schema

### Users Table
- id, username, email, password_hash, full_name, profile_picture, bio
- Social media tokens (Instagram, TikTok, YouTube, Twitter)
- CapCut and Canva API tokens

### Contents Table
- id, user_id, title, description, content_type, file_path, thumbnail_path
- Template configuration and editing parameters
- Status tracking (draft, processing, ready, published)

### Templates Table
- id, creator_id, name, description, category
- Source (CapCut, Canva, custom), external_id, template_url
- Configuration and preview images

### ScheduledPosts Table
- id, user_id, content_id, scheduled_time, timezone
- Instagram publication details (enabled by default)
- Caption, hashtags, and publishing status
- Instagram post ID and metrics

## Configuration

### API Keys Required
Get these from their respective platforms:
- **CapCut API**: Register at https://developers.capcut.com
- **Canva API**: Get API key from https://www.canva.com/developers/api

### Environment Variables
See `.env.example` for complete list

## Usage

### Basic Workflow
1. **Register/Login** - Create account or login
2. **Upload Content** - Upload images or videos
3. **Select Template** - Choose from CapCut or Canva templates
4. **Edit** - Customize template with simple instructions
5. **Schedule** - Set publishing time and platforms
6. **Auto-Publish** - Content publishes automatically at scheduled time

### Advanced Features
- Save custom templates for reuse
- Batch scheduling multiple posts
- Track post performance metrics
- Manage multiple social media accounts

## Deployment

### Using Docker (Optional)

**Backend Dockerfile**
```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["python", "run.py"]
```

**Frontend Dockerfile**
```dockerfile
FROM node:18-alpine
WORKDIR /app
COPY package*.json .
RUN npm install
COPY . .
RUN npm run build
EXPOSE 3000
CMD ["npm", "start"]
```

### Docker Compose (Optional)
```yaml
version: '3.8'
services:
  db:
    image: postgres:15
    environment:
      POSTGRES_DB: content_platform
      POSTGRES_PASSWORD: password
    
  backend:
    build: ./backend
    ports:
      - "5000:5000"
    depends_on:
      - db
    environment:
      DATABASE_URL: postgresql://postgres:password@db:5432/content_platform
  
  frontend:
    build: ./frontend
    ports:
      - "3000:3000"
    depends_on:
      - backend
```

## Future Enhancements

- [ ] Advanced video editing capabilities
- [ ] AI-powered content suggestions
- [ ] Batch processing for multiple files
- [ ] Instagram analytics dashboard
- [ ] Collaboration features
- [ ] Mobile app (React Native)
- [ ] Advanced scheduling with recurring posts
- [ ] Content library versioning
- [ ] Watermarking and branding options
- [ ] Integration with other Instagram features

## Troubleshooting

### Database connection issues
- Ensure PostgreSQL is running
- Check DATABASE_URL in .env
- Verify database credentials

### Upload failures
- Check file size limits (500MB max)
- Ensure UPLOAD_FOLDER exists and has permissions
- Verify supported file formats

### Template API errors
- Verify API keys are correct
- Check network connectivity
- Review API rate limits

## Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open Pull Request

## License

This project is licensed under the MIT License - see LICENSE file for details.

## Support

For issues and questions:
1. Check existing issues on GitHub
2. Create detailed issue report
3. Include error logs and reproduction steps

## Contact

For more information, visit our website or contact support@contentplatform.com
#   L i n k e k e r  
 #   L i n k e k e r  
 #   L i n k e k e r  
 #   L i n k e k e r  
 #   L i n k e k e r  
 #   L i n k e k e r  
 #   L i n k e k e r  
 #   L i n k e k e r  
 