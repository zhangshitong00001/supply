import api from './api';

export interface CustomerParams {
  keyword?: string;
  level?: string;
  page?: number;
  pageSize?: number;
}

export const customerService = {
  getCustomers(params: CustomerParams) {
    return api.get('/customers', { params });
  },
  getCustomer(no: string) {
    return api.get(`/customers/${no}`);
  },
  createCustomer(data: any) {
    return api.post('/customers', data);
  },
  updateCustomer(id: number, data: any) {
    return api.put(`/customers/${id}`, data);
  },
  getCustomerAddresses(no: string) {
    return api.get(`/customers/${no}/addresses`);
  },
};
