import api from './api';

export interface CustomerParams {
  keyword?: string;
  level?: string;
  is_active?: boolean;
  page?: number;
  pageSize?: number;
}

// ProTable 需要的分页响应格式
export interface PageResponse<T> {
  data: T[];
  total: number;
  success: boolean;
}

export const customerService = {
  // 客户列表（适配 ProTable request）
  async getCustomers(params: CustomerParams): Promise<PageResponse<any>> {
    const queryParams: any = {};
    if (params.keyword) queryParams.keyword = params.keyword;
    if (params.level) queryParams.level = params.level;
    if (params.is_active !== undefined) queryParams.is_active = params.is_active;
    if (params.page !== undefined) queryParams.page = params.page;
    if (params.pageSize !== undefined) queryParams.size = params.pageSize;

    const res: any = await api.get('/customers', { params: queryParams });
    return {
      data: res.data?.content || [],
      total: res.data?.total_elements || 0,
      success: res.code === 200,
    };
  },

  async getCustomer(no: string) {
    const res: any = await api.get(`/customers/${no}`);
    return res.data;
  },

  async createCustomer(data: any) {
    return api.post('/customers', data);
  },

  async updateCustomer(id: number, data: any) {
    return api.put(`/customers/${id}`, data);
  },

  async getCustomerFinance(no: string) {
    const res: any = await api.get(`/customers/${no}/finance`);
    return res.data;
  },

  async getCustomerAddresses(no: string) {
    const res: any = await api.get(`/customers/${no}/addresses`);
    return res.data;
  },

  async addCustomerAddress(no: string, data: any) {
    return api.post(`/customers/${no}/addresses`, data);
  },

  async getCustomerRequirements(no: string) {
    const res: any = await api.get(`/customers/${no}/requirements`);
    return res.data;
  },

  async addCustomerRequirement(no: string, data: any) {
    return api.post(`/customers/${no}/requirements`, data);
  },
};
