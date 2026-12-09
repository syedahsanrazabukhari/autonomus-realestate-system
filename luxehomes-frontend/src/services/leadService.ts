import api from './api';

export interface Lead {
  id: string;
  name: string;
  email: string;
  phone: string;
  budget: string;
  location: string;
  property_type: string;
  timeline: string;
  status: string;
  score: number;
  category: string;
  source: string;
  created_at: string;
}

export const leadService = {
  create: async (data: Partial<Lead>) => {
    const response = await api.post('/leads', data);
    return response.data;
  },
  getAll: async () => {
    const response = await api.get('/admin/leads');
    return response.data;
  },
  getById: async (id: string) => {
    const response = await api.get(`/admin/leads/${id}`);
    return response.data;
  },
  updateStatus: async (id: string, data: { status: string; notes?: string }) => {
    const response = await api.patch(`/admin/leads/${id}`, data);
    return response.data;
  },
  getAnalytics: async () => {
    const response = await api.get('/admin/analytics');
    return response.data;
  }
};
