import axios from 'axios';

const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:5000/api';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Add token to requests
api.interceptors.request.use((config) => {
  const token = localStorage.getItem('access_token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

// Handle errors
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      localStorage.removeItem('access_token');
      window.location.href = '/login';
    }
    return Promise.reject(error);
  }
);

export const authService = {
  register: (data) => api.post('/auth/register', data),
  login: (data) => api.post('/auth/login', data),
  getProfile: () => api.get('/auth/profile'),
  updateProfile: (data) => api.put('/auth/profile', data),
};

export const contentService = {
  uploadContent: (formData) =>
    api.post('/content/upload', formData, {
      headers: { 'Content-Type': 'multipart/form-data' },
    }),
  getContent: (contentId) => api.get(`/content/${contentId}`),
  getUserContents: () => api.get('/content/user/contents'),
  updateContent: (contentId, data) => api.put(`/content/${contentId}`, data),
  deleteContent: (contentId) => api.delete(`/content/${contentId}`),
  applyTemplate: (contentId, data) => api.post(`/content/${contentId}/apply-template`, data),
};

export const templateService = {
  getCapCutTemplates: (category) =>
    api.get('/templates/capcut', { params: { category } }),
  getCanvaTemplates: (category) =>
    api.get('/templates/canva', { params: { category } }),
  getSavedTemplates: () => api.get('/templates/saved'),
  saveTemplate: (data) => api.post('/templates/save', data),
  getTemplate: (templateId) => api.get(`/templates/${templateId}`),
  editTemplate: (templateId, data) => api.put(`/templates/${templateId}/edit`, data),
  deleteTemplate: (templateId) => api.delete(`/templates/${templateId}`),
};

export const scheduleService = {
  createScheduledPost: (data) => api.post('/schedule/create', data),
  getUserScheduledPosts: (status) =>
    api.get('/schedule/user', { params: { status } }),
  getScheduledPost: (postId) => api.get(`/schedule/${postId}`),
  updateScheduledPost: (postId, data) => api.put(`/schedule/${postId}`, data),
  cancelScheduledPost: (postId) => api.post(`/schedule/${postId}/cancel`),
};

export default api;
