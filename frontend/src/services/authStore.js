import create from 'zustand';
import { authService } from './api';

const useAuthStore = create((set) => ({
  user: null,
  token: localStorage.getItem('access_token') || null,
  loading: false,
  error: null,

  setUser: (user) => set({ user }),
  setToken: (token) => {
    if (token) {
      localStorage.setItem('access_token', token);
    } else {
      localStorage.removeItem('access_token');
    }
    set({ token });
  },

  login: async (email, password) => {
    set({ loading: true, error: null });
    try {
      const response = await authService.login({ email, password });
      set({
        user: response.data.user,
        token: response.data.access_token,
        loading: false,
      });
      localStorage.setItem('access_token', response.data.access_token);
      return response.data;
    } catch (error) {
      set({
        error: error.response?.data?.error || 'Login failed',
        loading: false,
      });
      throw error;
    }
  },

  register: async (username, email, password, fullName = '') => {
    set({ loading: true, error: null });
    try {
      const response = await authService.register({
        username,
        email,
        password,
        full_name: fullName,
      });
      set({
        user: response.data.user,
        token: response.data.access_token,
        loading: false,
      });
      localStorage.setItem('access_token', response.data.access_token);
      return response.data;
    } catch (error) {
      set({
        error: error.response?.data?.error || 'Registration failed',
        loading: false,
      });
      throw error;
    }
  },

  logout: () => {
    localStorage.removeItem('access_token');
    set({ user: null, token: null });
  },

  updateProfile: async (data) => {
    set({ loading: true, error: null });
    try {
      const response = await authService.updateProfile(data);
      set({ user: response.data.user, loading: false });
      return response.data;
    } catch (error) {
      set({
        error: error.response?.data?.error || 'Update failed',
        loading: false,
      });
      throw error;
    }
  },
}));

export default useAuthStore;
