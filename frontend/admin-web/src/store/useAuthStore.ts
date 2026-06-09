import { create } from 'zustand';
import api from '../services/api';

interface User {
  id: number;
  username: string;
  displayName: string;
  role: string;
}

interface RegisterParams {
  username: string;
  password: string;
  display_name: string;
  email?: string;
  phone?: string;
}

interface AuthState {
  user: User | null;
  token: string | null;
  isAuthenticated: boolean;
  login: (username: string, password: string) => Promise<void>;
  register: (params: RegisterParams) => Promise<void>;
  logout: () => void;
  fetchUser: () => Promise<void>;
}

export const useAuthStore = create<AuthState>((set) => ({
  user: null,
  token: localStorage.getItem('token'),
  isAuthenticated: !!localStorage.getItem('token'),

  login: async (username: string, password: string) => {
    const response: any = await api.post('/auth/login', {
      username,
      password,
    });
    const token = response.data.access_token;
    localStorage.setItem('token', token);
    // Fetch user info
    const userResponse: any = await api.get('/auth/me', {
      headers: { Authorization: `Bearer ${token}` },
    });
    const userData = userResponse.data;
    set({
      user: {
        id: userData.id,
        username: userData.username,
        displayName: userData.display_name,
        role: userData.role_type,
      },
      token,
      isAuthenticated: true,
    });
  },

  register: async (params: RegisterParams) => {
    await api.post('/auth/register', params);
  },

  fetchUser: async () => {
    const token = localStorage.getItem('token');
    if (!token) return;
    try {
      const response: any = await api.get('/auth/me');
      const userData = response.data;
      set({
        user: {
          id: userData.id,
          username: userData.username,
          displayName: userData.display_name,
          role: userData.role_type,
        },
        token,
        isAuthenticated: true,
      });
    } catch {
      localStorage.removeItem('token');
      set({ user: null, token: null, isAuthenticated: false });
    }
  },

  logout: () => {
    localStorage.removeItem('token');
    set({
      user: null,
      token: null,
      isAuthenticated: false,
    });
  },
}));
