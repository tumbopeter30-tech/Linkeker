# Frontend README

## Prerequisites
- Node.js 16+
- npm or yarn

## Local Development Setup

### 1. Install Dependencies
```bash
npm install
```

### 2. Environment Configuration
```bash
# Create .env.local file
echo "REACT_APP_API_URL=http://localhost:5000/api" > .env.local
```

### 3. Start Development Server
```bash
npm start
```

The app will open at `http://localhost:3000`

## Project Structure

```
src/
├── components/          # Reusable React components
│   ├── ContentUpload.jsx       # File upload component
│   ├── ContentGallery.jsx      # Content display gallery
│   └── ScheduleView.jsx        # Scheduling interface
├── pages/              # Page components
│   ├── LoginPage.jsx           # Authentication
│   ├── RegisterPage.jsx        # User registration
│   └── Dashboard.jsx           # Main dashboard
├── services/           # API and state management
│   ├── api.js                  # Axios API client
│   └── authStore.js            # Zustand auth state
├── App.jsx             # Main app with routing
├── index.jsx           # Entry point
└── index.css           # Global styles
```

## Key Technologies

### State Management (Zustand)
```javascript
import useAuthStore from './services/authStore';

const user = useAuthStore((state) => state.user);
const login = useAuthStore((state) => state.login);
```

### API Calls (Axios)
```javascript
import { contentService } from './services/api';

const response = await contentService.uploadContent(formData);
```

### Styling (Tailwind CSS)
Utility-first CSS framework for rapid UI development

### File Upload (React Dropzone)
Drag-and-drop file upload with validation

## Components Overview

### LoginPage / RegisterPage
- User authentication forms
- JWT token management
- Error handling

### Dashboard
- Main application interface
- Tab-based navigation
- Content, Schedule, and Template management

### ContentUpload
- Drag-and-drop file upload
- Form for title and description
- File validation
- Upload progress tracking

### ContentGallery
- Grid display of uploaded content
- Delete functionality
- Status indicators

### ScheduleView
- Calendar/list of scheduled posts
- Form to create new scheduled posts
- Multi-platform selection
- Hashtag management
- Cancel scheduled posts

## Working with the API

### Authentication Flow
1. User registers/logs in
2. Receive JWT token
3. Token stored in localStorage
4. Token included in all API requests

### Content Upload Flow
1. User selects file
2. File uploaded via multipart/form-data
3. Server validates and stores
4. Thumbnail generated for videos
5. Content added to user's gallery

### Scheduling Flow
1. User selects content
2. Sets scheduled time and timezone
3. Selects target platforms
4. Adds caption and hashtags
5. APScheduler handles automatic publishing

## Building for Production

### 1. Build Optimized Bundle
```bash
npm run build
```

This creates an optimized production build in the `build/` directory.

### 2. Serve Static Files
```bash
# Using serve package
npm install -g serve
serve -s build
```

### 3. Docker Build
```bash
docker build -t content-platform-frontend .
docker run -p 3000:3000 content-platform-frontend
```

## Environment Variables

### Development (.env.local)
```
REACT_APP_API_URL=http://localhost:5000/api
```

### Production (.env.production)
```
REACT_APP_API_URL=https://api.yourdomain.com
```

## State Management with Zustand

### Auth Store Features
- User login/registration
- Profile management
- Token persistence
- Error handling

### Example Usage
```javascript
const useAuthStore = create((set) => ({
  user: null,
  token: null,
  
  setUser: (user) => set({ user }),
  setToken: (token) => set({ token }),
  
  login: async (email, password) => {
    // Implementation
  },
  
  logout: () => set({ user: null, token: null })
}));
```

## Error Handling

### Automatic Token Refresh
The API client automatically:
- Removes expired tokens
- Redirects to login on 401
- Passes tokens in all requests

### User-Friendly Error Messages
```javascript
try {
  await contentService.uploadContent(data);
} catch (error) {
  const message = error.response?.data?.error || 'Operation failed';
}
```

## Performance Optimization

### Code Splitting
Routes are lazy-loaded for faster initial load

### Image Optimization
- Thumbnails for video previews
- Responsive image sizing
- Lazy loading

### Caching
- Local state management
- API response caching
- Token caching in localStorage

## Styling Guide

### Tailwind Classes Used
- Spacing: `p-4`, `m-6`, `gap-4`
- Colors: `bg-purple-600`, `text-gray-700`
- Layout: `flex`, `grid`, `max-w-7xl`
- Responsive: `md:`, `lg:` prefixes
- States: `hover:`, `focus:`, `active:`

### Custom Colors
Define custom colors in `tailwind.config.js`

## Component Examples

### Upload Component
```jsx
<div
  {...getRootProps()}
  className={`border-2 border-dashed rounded-lg p-8 ${
    isDragActive ? 'border-purple-600' : 'border-gray-300'
  }`}
>
  <input {...getInputProps()} />
  <p>Drag and drop or click to select</p>
</div>
```

### Schedule Form
```jsx
<form onSubmit={handleSubmit}>
  <input type="datetime-local" required />
  <textarea placeholder="Caption" />
  <div>
    {['instagram', 'tiktok', 'youtube'].map(platform => (
      <label key={platform}>
        <input type="checkbox" name={platform} />
        {platform}
      </label>
    ))}
  </div>
  <button type="submit">Schedule</button>
</form>
```

## Troubleshooting

### CORS Errors
- Ensure backend is running
- Check API_URL matches backend address
- Backend has CORS enabled

### Authentication Fails
- Check network tab for login response
- Verify credentials are correct
- Clear localStorage and retry

### File Upload Fails
- Check file size (500MB max)
- Verify file format is supported
- Check upload folder exists on server

### Styling Issues
- Rebuild Tailwind CSS
- Clear browser cache
- Restart development server

## Browser Support

- Chrome (latest)
- Firefox (latest)
- Safari (latest)
- Edge (latest)

## Testing

```bash
# Run tests
npm test

# Run tests with coverage
npm test -- --coverage
```

## Deployment Checklist

- [ ] Build production bundle: `npm run build`
- [ ] Test build locally: `serve -s build`
- [ ] Set production API URL
- [ ] Enable HTTPS
- [ ] Configure CORS for production domain
- [ ] Set secure cookie flags
- [ ] Enable caching headers
- [ ] Test all functionality
- [ ] Check performance metrics
- [ ] Set up monitoring/logging

## Contributing

1. Create feature branch: `git checkout -b feature/name`
2. Make changes and commit
3. Submit pull request
4. Ensure all tests pass

## Performance Metrics

Monitor these metrics:
- Lighthouse Score (Aim for 90+)
- Core Web Vitals
- Bundle Size
- Time to Interactive

## Future Enhancements

- [ ] Advanced video editor UI
- [ ] Real-time collaboration
- [ ] Content analytics dashboard
- [ ] Mobile responsive improvements
- [ ] PWA support
- [ ] Offline mode
- [ ] Advanced search/filtering
- [ ] Custom workspace themes
