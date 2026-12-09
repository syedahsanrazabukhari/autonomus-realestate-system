import api from './api';

export interface AdminUser {
  id: string;
  email: string;
  name: string;
  role: string;
}

export const authService = {
  login: async (credentials: { email: string; password: string }) => {
    // Backend uses OAuth2PasswordRequestForm — needs URL-encoded form data
    // with field name "username" (not email), at endpoint /auth/login
    const formData = new URLSearchParams();
    formData.append('username', credentials.email); // email used as username
    formData.append('password', credentials.password);

    const response = await api.post('/auth/login', formData.toString(), {
      headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
    });

    if (response.data.access_token) {
      localStorage.setItem('token', response.data.access_token);
      localStorage.setItem('user', JSON.stringify(response.data.user || {}));
    }
    return response.data;
  },

  logout: () => {
    localStorage.removeItem('token');
    localStorage.removeItem('user');
    window.location.href = '/admin/login';
  },

  getCurrentUser: (): AdminUser | null => {
    if (typeof window === 'undefined') return null;
    const user = localStorage.getItem('user');
    return user ? JSON.parse(user) : null;
  },

  isAuthenticated: (): boolean => {
    if (typeof window === 'undefined') return false;
    return !!localStorage.getItem('token');
  }
};
