import api from './api';

export const inquiryService = {
  getInquiries(params: any) {
    return api.get('/inquiries', { params });
  },
  createInquiry(data: any) {
    return api.post('/inquiries', data);
  },
  replyInquiry(no: string, data: any) {
    return api.post(`/inquiries/${no}/reply`, data);
  },
  convertToQuotation(no: string) {
    return api.post(`/inquiries/${no}/convert-to-quotation`);
  },
};
