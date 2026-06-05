import api from './api';

export const operationService = {
  createBusinessOrder(data: any) {
    return api.post('/business-orders', data);
  },
  getBusinessOrders(params: any) {
    return api.get('/business-orders', { params });
  },
  getBusinessOrder(businessNo: string) {
    return api.get(`/business-orders/${businessNo}`);
  },
  getBusinessOrderDetail(businessNo: string) {
    return api.get(`/business-orders/${businessNo}/detail`);
  },
  getWorkbenchData() {
    return api.get('/business-orders/workbench');
  },
  updateOrderStatus(businessNo: string, status: string) {
    return api.put(`/business-orders/${businessNo}/status`, { status });
  },
};
