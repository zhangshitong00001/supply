import api from './api';

export const financeService = {
  getAccountsReceivable(params: any) {
    return api.get('/finance/accounts-receivable', { params });
  },
  createReceivable(data: any) {
    return api.post('/finance/accounts-receivable', data);
  },
  getAccountsPayable(params: any) {
    return api.get('/finance/accounts-payable', { params });
  },
  copyPayableToReceivable(id: number) {
    return api.post(`/finance/accounts-payable/${id}/copy-to-receivable`);
  },
  getSettlement(businessNo: string) {
    return api.get(`/finance/settlement/${businessNo}`);
  },
};
