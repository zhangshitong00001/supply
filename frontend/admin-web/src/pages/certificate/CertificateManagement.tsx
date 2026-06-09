import React, { useRef, useState } from 'react';
import ProTable, { ProColumns, ActionType } from '@ant-design/pro-table';
import { Button, Tag, message, Modal, Form, Input, Select, DatePicker } from 'antd';
import { PlusOutlined } from '@ant-design/icons';
import dayjs from 'dayjs';
import api from '../../services/api';

interface CertItem { id: number; cert_no: string; business_no: string; cert_type: string; issuing_authority: string; issue_date: string; expiry_date: string; status: string; }

const sMap: Record<string, string> = { PENDING: 'default', APPLIED: 'processing', ISSUED: 'success', VERIFIED: 'blue', EXPIRED: 'error' };
const sName: Record<string, string> = { PENDING: '待申请', APPLIED: '已申请', ISSUED: '已签发', VERIFIED: '已验证', EXPIRED: '已过期' };

const CertificateManagement: React.FC = () => {
  const actionRef = useRef<ActionType>();
  const [modalOpen, setModalOpen] = useState(false);
  const [saveLoading, setSaveLoading] = useState(false);
  const [form] = Form.useForm();

  const columns: ProColumns<CertItem>[] = [
    { title: '证件编号', dataIndex: 'cert_no', key: 'cert_no', width: 170, search: false },
    { title: '业务编号', dataIndex: 'business_no', key: 'business_no', width: 160 },
    { title: '证件类型', dataIndex: 'cert_type', key: 'cert_type', width: 140, fieldProps: { placeholder: '搜索' } },
    { title: '签发机构', dataIndex: 'issuing_authority', key: 'issuing_authority', width: 150, search: false },
    { title: '签发日期', dataIndex: 'issue_date', key: 'issue_date', width: 120,
      render: (_, r) => r.issue_date ? dayjs(r.issue_date).format('YYYY-MM-DD') : '-' },
    { title: '有效期', dataIndex: 'expiry_date', key: 'expiry_date', width: 120,
      render: (_, r) => r.expiry_date ? dayjs(r.expiry_date).format('YYYY-MM-DD') : '-' },
    { title: '状态', dataIndex: 'status', key: 'status', width: 90,
      render: (_, r) => <Tag color={sMap[r.status]||'default'}>{sName[r.status]||r.status}</Tag> },
  ];

  const handleCreate = async () => {
    try { const v = await form.validateFields(); setSaveLoading(true); await api.post('/certificates', v); message.success('创建成功'); setModalOpen(false); form.resetFields(); actionRef.current?.reload(); }
    catch (err: any) { if (!err?.errorFields) message.error(err?.response?.data?.message || '创建失败'); } finally { setSaveLoading(false); }
  };

  return (
    <>
      <ProTable<CertItem> headerTitle="办证管理" actionRef={actionRef} rowKey="id" search={{ labelWidth: 'auto' }}
        toolBarRender={() => [<Button key="new" type="primary" icon={<PlusOutlined />} onClick={() => { form.resetFields(); setModalOpen(true); }}>新增办证</Button>]}
        request={async (params) => {
          try {
            const query: any = { page: (params.current||1)-1, size: params.pageSize||10 };
            if (params.business_no) query.business_no = params.business_no;
            const res: any = await api.get('/certificates', { params: query });
            return { data: res.data?.content || [], total: res.data?.total_elements || 0, success: true };
          } catch { return { data:[], total:0, success:false }; }
        }} columns={columns} pagination={{ pageSize: 10, showSizeChanger: true, showQuickJumper: true, showTotal: (total: number) => `共 ${total} 条`, pageSizeOptions: ["10","20","50","100"] }} />
      <Modal title="新增办证" open={modalOpen} onCancel={() => setModalOpen(false)} onOk={handleCreate} confirmLoading={saveLoading} width={500} destroyOnClose>
        <Form form={form} layout="vertical">
          <Form.Item name="business_no" label="业务编号" rules={[{required:true}]}><Input /></Form.Item>
          <Form.Item name="certificate_type" label="证件类型"><Select options={['原产地证(CO)','FTA原产地证','熏蒸证明','3C认证','检验检疫证','进口许可证'].map(v=>({value:v,label:v}))} /></Form.Item>
          <Form.Item name="issuing_authority" label="签发机构"><Input /></Form.Item>
          <Form.Item name="issue_date" label="签发日期"><DatePicker style={{width:'100%'}} /></Form.Item>
          <Form.Item name="expiry_date" label="有效期至"><DatePicker style={{width:'100%'}} /></Form.Item>
        </Form>
      </Modal>
    </>
  );
};
export default CertificateManagement;
