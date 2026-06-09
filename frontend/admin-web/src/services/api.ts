import axios from 'axios';
import { message } from 'antd';

const api = axios.create({
  baseURL: '/supply/api/v1',
  timeout: 30000,
});

// Request interceptor: add Authorization token
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('token');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => {
    return Promise.reject(error);
  },
);

// Response interceptor: extract data field, handle 401
api.interceptors.response.use(
  (response) => {
    return response.data;
  },
  (error) => {
    if (error.response?.status === 401) {
      localStorage.removeItem('token');
      window.location.href = '/supply/login';
      return Promise.reject(error);
    }
    return Promise.reject(error);
  },
);

export default api;
