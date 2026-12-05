import axios from 'axios';
import type {
  SignalGenerateRequest,
  SignalResponse,
  SignalListItem,
  AnalysisRequest,
  AnalysisResponse,
  ExportResponse,
  LoginResponse,
  MeResponse,
} from '../types/api';

const api = axios.create({
  baseURL: '/api',
  headers: {
    'Content-Type': 'application/json',
  },
});

// Add auth interceptor to include session cookie
api.interceptors.request.use(
  (config) => {
    const cookies = document.cookie.split(';').reduce((acc, cookie) => {
      const [name, value] = cookie.trim().split('=');
      if (name === 'signal_lab_session') {
        acc.token = value;
      }
      return acc;
    }, {} as { token?: string });
    if (cookies.token && config.headers) {
      config.headers.Authorization = `Bearer ${cookies.token}`;
    }
    return config;
  },
  (error) => Promise.reject(error),
);

export const signalApi = {
  generate: (request: SignalGenerateRequest): Promise<SignalResponse> =>
    api.post('/signals/generate', request).then((res) => res.data),

  list: (params?: { skip?: number; limit?: number; signal_type?: string }): Promise<SignalListItem[]> =>
    api.get('/signals', { params }).then((res) => res.data),

  get: (id: number): Promise<SignalResponse> =>
    api.get(`/signals/${id}`).then((res) => res.data),

  delete: (id: number): Promise<void> =>
    api.delete(`/signals/${id}`).then((res) => res.data),

  analyze: (request: AnalysisRequest): Promise<AnalysisResponse> =>
    api.post('/signals/analyze', request).then((res) => res.data),

  listAnalyses: (signalId: number): Promise<AnalysisResponse[]> =>
    api.get(`/signals/${signalId}/analyses`).then((res) => res.data),

  export: (signalId: number, format: 'json' | 'csv' | 'wav' = 'json', includeAnalysis = false): Promise<ExportResponse> =>
    api.get(`/signals/${signalId}/export`, { params: { format, include_analysis: includeAnalysis } }).then((res) => res.data),
};

export const authApi = {
  login: (): Promise<LoginResponse> => api.get('/auth/login'),

  callback: (code: string): Promise<MeResponse> => api.get('/auth/callback?code=' + code),

  logout: (): Promise<LoginResponse> => api.get('/auth/logout'),

  me: (): Promise<MeResponse> => api.get('/auth/me'),
};

export default api;
