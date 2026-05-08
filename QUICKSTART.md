# Content Platform - Quick Start Guide

## 🚀 Getting Started

This is a complete social media content management platform with scheduling, editing, and multi-platform publishing.

### Option 1: Docker (Recommended)

**Prerequisites**: Docker and Docker Compose

1. **Clone/Navigate to project directory**
```bash
cd idea
```

2. **Create .env file**
```bash
cp backend/.env.example backend/.env
# Edit backend/.env with your API keys
```

3. **Start all services**
```bash
docker-compose up --build
```

4. **Access the application**
- Frontend: http://localhost:3000
- Backend API: http://localhost:5000
- Database: localhost:5432

### Option 2: Manual Setup

#### Backend Setup

1. **Navigate to backend**
```bash
cd backend
```

2. **Create virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Configure database**
```bash
# Create PostgreSQL database
createdb content_platform

# Or use your GUI database tool
```

5. **Setup environment**
```bash
cp .env.example .env
# Edit .env with your configuration
```

6. **Run backend**
```bash
python run.py
```

Backend runs on: http://localhost:5000

#### Frontend Setup

1. **Navigate to frontend (new terminal)**
```bash
cd frontend
```

2. **Install dependencies**
```bash
npm install
```

3. **Start frontend**
```bash
npm start
```

Frontend runs on: http://localhost:3000

## 📋 Features

### ✅ Implemented
- User authentication (register/login)
- Instagram integration & token management
- Content upload (images & videos)
- Template integration (CapCut & Canva APIs)
- Instagram scheduling & auto-publishing
- User dashboard with multiple tabs
- Content management and gallery
- Schedule management interface

### 🔄 Coming Soon
- Advanced video editing tools
- Real-time editing with templates
- Analytics dashboard
- Batch processing
- Content collaboration
- Mobile app

## 🔑 API Keys Required

Get these from their respective platforms:

### CapCut API
1. Visit https://developers.capcut.com
2. Register as developer
3. Get API key
4. Add to `.env` file: `CAPCUT_API_KEY=your-key`

### Canva API
1. Visit https://www.canva.com/developers/api
2. Create application
3. Get API key
4. Add to `.env` file: `CANVA_API_KEY=your-key`

### Social Media Integration
Users will connect their social media accounts through the app dashboard

## 📁 Project Structure

```
idea/
├── backend/              # Flask API server
│   ├── app/
│   │   ├── models/       # Database models
│   │   ├── routes/       # API endpoints
│   │   └── services/     # Business logic
│   ├── requirements.txt
│   └── run.py            # Start point
├── frontend/             # React web app
│   ├── src/
│   │   ├── components/   # React components
│   │   ├── pages/        # Page components
│   │   ├── services/     # API & state
│   │   └── App.jsx       # Main app
│   └── package.json
├── docker-compose.yml    # Docker setup
└── README.md
```

## 🎯 Workflow

1. **Create Account** - Register with email/password
2. **Connect Instagram** - Add your Instagram Business Account token
3. **Upload Content** - Drag & drop images/videos
4. **Select Template** - Choose from CapCut or Canva
5. **Customize** - Apply templates and edits
6. **Schedule** - Set publishing date/time for Instagram
7. **Auto-Publish** - Content publishes to Instagram automatically
8. **Track** - View metrics and engagement

## 🔐 Security

- JWT token-based authentication
- Passwords hashed with Werkzeug
- CORS enabled for development
- Environment variables for secrets
- Database access control

## 📊 Database

PostgreSQL with these main tables:
- **users** - User accounts and credentials
- **contents** - Uploaded media files
- **templates** - Saved templates from CapCut/Canva
- **scheduled_posts** - Scheduled publications

## 🛠 Available Scripts

### Backend
```bash
python run.py              # Start development server
python -m pytest           # Run tests
```

### Frontend
```bash
npm start                  # Start dev server
npm run build              # Build for production
npm test                   # Run tests
```

## 📝 API Endpoints

### Auth
- `POST /api/auth/register` - Create account
- `POST /api/auth/login` - Login
- `GET /api/auth/profile` - Get profile
- `PUT /api/auth/profile` - Update profile

### Content
- `POST /api/content/upload` - Upload file
- `GET /api/content/user/contents` - Get all contents
- `DELETE /api/content/<id>` - Delete content

### Templates
- `GET /api/templates/capcut` - CapCut templates
- `GET /api/templates/canva` - Canva templates
- `POST /api/templates/save` - Save template

### Schedule
- `POST /api/schedule/create` - Schedule post for Instagram
- `GET /api/schedule/user` - Get schedules
- `POST /api/schedule/<id>/cancel` - Cancel schedule

## 🐛 Troubleshooting

### Database Connection Error
```
Check DATABASE_URL in .env:
postgresql://user:password@localhost:5432/content_platform
```

### Port Already in Use
```bash
# Change port in backend/run.py line 59
app.run(port=5001)
```

### Module Not Found
```bash
# Reinstall dependencies
pip install -r requirements.txt  # Backend
npm install                       # Frontend
```

### CORS Errors
- Ensure backend is running
- Check correct API_URL in frontend
- Backend already has CORS enabled

## 📚 Documentation

- [Backend README](./backend/README.md) - Detailed backend docs
- [Frontend README](./frontend/README.md) - Frontend development guide
- [API Documentation](#api-endpoints) - API endpoint reference

## 🚀 Production Deployment

### Using Docker
```bash
docker-compose -f docker-compose.yml up -d
```

### Environment Setup
```bash
# Set production environment variables
export FLASK_ENV=production
export JWT_SECRET_KEY=<secure-random-key>
export DATABASE_URL=<production-db-url>
```

### Database Migrations
```bash
# Tables are created automatically
# For future versions, use Alembic for migrations
```

## 💡 Tips

1. **Large Files**: Split videos into smaller chunks for faster upload
2. **Templates**: Pre-browse templates to know what's available
3. **Scheduling**: Consider timezone when scheduling posts
4. **Backup**: Regularly export your content library
5. **Security**: Change JWT secret key in production

## 📞 Support

For issues:
1. Check [Troubleshooting](#-troubleshooting) section
2. Review [Backend README](./backend/README.md)
3. Review [Frontend README](./frontend/README.md)
4. Check terminal/console for error messages

## 📄 License

MIT License - See LICENSE file for details

## 🤝 Contributing

Want to improve this project?
1. Fork the repository
2. Create feature branch
3. Make your changes
4. Submit pull request

## ✨ Key Features Summary

| Feature | Status | Details |
|---------|--------|---------|
| User Auth | ✅ | JWT-based authentication |
| File Upload | ✅ | Images & videos, up to 500MB |
| Templates | ✅ | CapCut & Canva integration |
| Instagram Integration | ✅ | Business Account support |
| Scheduling | ✅ | Auto-publish to Instagram |
| Analytics | 🔄 | Coming soon |
| Advanced Editor | 🔄 | Coming soon |
| Mobile App | 🔄 | Coming soon |

---

**Happy content creating! 🎬**
