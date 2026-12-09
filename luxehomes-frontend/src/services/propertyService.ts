import api from './api';

export interface Property {
  id: string;
  title: string;
  price_crore: number;
  price_display: string;
  description?: string;
  city: string;
  city_area: string;
  bedrooms: number;
  bathrooms: number;
  area_sqft: number;
  area_marla?: number;
  property_type: string;
  purpose: string;
  status: string;
  images: string[];
  amenities: string[];
}

export const propertyService = {
  getAll: async (params?: Record<string, string | number | boolean | undefined>) => {
    const response = await api.get('/properties', { params });
    return response.data;
  },
  getById: async (id: string) => {
    const response = await api.get(`/properties/${id}`);
    return response.data;
  },
  create: async (data: Partial<Property>) => {
    const response = await api.post('/admin/properties', data);
    return response.data;
  },
  update: async (id: string, data: Partial<Property>) => {
    const response = await api.patch(`/admin/properties/${id}`, data);
    return response.data;
  },
};
