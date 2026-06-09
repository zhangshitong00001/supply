import React, { useRef, useState, useEffect } from 'react';
import ProTable, { ProColumns, ActionType } from '@ant-design/pro-table';
import { Button, Tag, Space, message, Modal, Form, Input, Select, DatePicker, InputNumber } from 'antd';
import { PlusOutlined, SendOutlined, FileTextOutlined } from '@ant-design/icons';
import dayjs from 'dayjs';
import api from '../../services/api';

interface QuotationItem { id: number; quotation_no: string; customer_name: string; status: string; valid_until: string; created_at: string; }

const statusMap: Record<string, { color: string; text: string }> = {
  DRAFT: { color: 'default', text: '草稿' }, SUBMITTED: { color: 'blue', text: '待确认' },
  ACCEPTED: { color: 'success', text: '已确认' }, EXPIRED: { color: 'default', text: '已过期' }, CONVERTED: { color: 'purple', text: '已转合同' },
};

const QuotationList: React.FC = () => {
  const actionRef = useRef<ActionType>();
  const [createOpen, setCreateOpen] = useState(false);
  const [createLoading, setCreateLoading] = useState(false);
  const [customers, setCustomers] = useState<any[]>([]);
  const [form] = Form.useForm();

  useEffect(() => {
    api.get('/customers', { params: { size: 200 } }).then((res: any) => {
      setCustomers((res.data?.content || []).map((c: any) => ({ value: c.id, label: c.name_cn })));
    }).catch(() => {});
  }, []);

  const columns: ProColumns<QuotationItem>[] = [
    { title: '报价编号', dataIndex: 'quotation_no', key: 'quotation_no', width: 170, search: false },
    { title: '客户', dataIndex: 'customer_name', key: 'customer_name', width: 180, ellipsis: true },
    { title: '有效期', dataIndex: 'valid_until', key: 'valid_until', width: 120, search: false,
      render: (_, r) => r.valid_until ? dayjs(r.valid_until).format('YYYY-MM-DD') : '-' },
    { title: '状态', dataIndex: 'status', key: 'status', width: 90,
      render: (_, r) => <Tag color={statusMap[r.status]?.color || 'default'}>{statusMap[r.status]?.text || r.status}</Tag> },
    { title: '创建时间', dataIndex: 'created_at', key: 'created_at', width: 170, search: false,
      render: (_, r) => r.created_at ? dayjs(r.created_at).format('YYYY-MM-DD HH:mm') : '-' },
    { title: '操作', key: 'action', width: 180, search: false,
      render: (_, r) => <Space size="small">
        {r.status === 'SUBMITTED' && <a onClick={async () => { await api.post(`/quotations/${r.quotation_no}/send-to-customer`); message.success('已发送'); actionRef.current?.reload(); }}><SendOutlined /> 发送</a>}
        {['SUBMITTED','ACCEPTED'].includes(r.status) && <a onClick={async () => { await api.post(`/quotations/${r.quotation_no}/convert-to-contract`); message.success('已转合同'); actionRef.current?.reload(); }}><FileTextOutlined /> 转合同</a>}
      </Space> },
  ];

  const handleCreate = async () => {
    try {
      const values = await form.validateFields();
      setCreateLoading(true);
      await api.post('/quotations', values);
      message.success('报价单创建成功'); setCreateOpen(false); form.resetFields(); actionRef.current?.reload();
    } catch (err: any) { if (!err?.errorFields) message.error(err?.response?.data?.message || '创建失败'); }
    finally { setCreateLoading(false); }
  };

  return (
    <>
      <ProTable<QuotationItem> headerTitle="报价列表" actionRef={actionRef} rowKey="id" search={{ labelWidth: 'auto' }}
        toolBarRender={() => [<Button key="create" type="primary" icon={<PlusOutlined />} onClick={() => { form.resetFields(); setCreateOpen(true); }}>新建报价</Button>]}
        request={async (params) => {
          try { const res: any = await api.get('/quotations', { params: { keyword: params.customer_name || undefined, page: (params.current||1)-1, size: params.pageSize||10 } }); return { data: res.data?.content||[], total: res.data?.total_elements||0, success: true }; }
          catch { return { data:[], total:0, success:false }; }
        }} columns={columns} pagination={{ pageSize: 10, showSizeChanger: true, showQuickJumper: true, showTotal: (total: number) => `共 ${total} 条`, pageSizeOptions: ["10","20","50","100"] }} />
      <Modal title="新建报价" open={createOpen} onCancel={() => setCreateOpen(false)} onOk={handleCreate} confirmLoading={createLoading} width={600} destroyOnClose>
        <Form form={form} layout="vertical">
          <Form.Item name="customer_id" label="客户" rules={[{ required: true, message: '请选择客户' }]}>
            <Select showSearch optionFilterProp="label" placeholder="选择客户" options={customers} />
          </Form.Item>
          <Form.Item name="total_amount" label="总金额"><InputNumber min={0} style={{ width: '100%' }} /></Form.Item>
          <Form.Item name="currency" label="币种" initialValue="CNY"><Select options={['CNY','USD','EUR'].map(v=>({value:v,label:v}))} /></Form.Item>
          <Form.Item name="valid_until" label="有效期至"><DatePicker style={{ width: '100%' }} /></Form.Item>
        </Form>
      </Modal>
    </>
  );
};
export default QuotationList;
