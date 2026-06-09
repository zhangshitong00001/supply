import React, { useRef, useState, useEffect } from 'react';
import ProTable, { ProColumns, ActionType } from '@ant-design/pro-table';
import { Button, Tag, Space, message, Modal, Form, Input, Select, DatePicker, InputNumber } from 'antd';
import { PlusOutlined, SendOutlined, RetweetOutlined } from '@ant-design/icons';
import dayjs from 'dayjs';
import api from '../../services/api';

interface InquiryItem { id: number; inquiry_no: string; subject: string; customer_name: string; status: string; deadline: string; created_at: string; }

const statusMap: Record<string, { color: string; text: string }> = {
  DRAFT: { color: 'default', text: '草稿' }, SUBMITTED: { color: 'blue', text: '待回复' },
  QUOTING: { color: 'processing', text: '报价中' }, REPLIED: { color: 'success', text: '已回复' },
  CONVERTED: { color: 'purple', text: '已转报价' }, CANCELLED: { color: 'default', text: '已取消' },
};

const InquiryList: React.FC = () => {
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

  const columns: ProColumns<InquiryItem>[] = [
    { title: '询价编号', dataIndex: 'inquiry_no', key: 'inquiry_no', width: 170, search: false },
    { title: '主题', dataIndex: 'subject', key: 'subject', ellipsis: true, fieldProps: { placeholder: '搜索' } },
    { title: '客户', dataIndex: 'customer_name', key: 'customer_name', width: 180, search: false },
    { title: '状态', dataIndex: 'status', key: 'status', width: 100,
      render: (_, r) => <Tag color={statusMap[r.status]?.color || 'default'}>{statusMap[r.status]?.text || r.status}</Tag> },
    { title: '截止日期', dataIndex: 'deadline', key: 'deadline', width: 120, search: false,
      render: (_, r) => r.deadline ? dayjs(r.deadline).format('YYYY-MM-DD') : '-' },
    { title: '创建时间', dataIndex: 'created_at', key: 'created_at', width: 170, search: false,
      render: (_, r) => r.created_at ? dayjs(r.created_at).format('YYYY-MM-DD HH:mm') : '-' },
    { title: '操作', key: 'action', width: 200, search: false,
      render: (_, r) => <Space size="small">
        {['DRAFT','SUBMITTED'].includes(r.status) && <a onClick={() => { Modal.confirm({ title: '回复询价', content: <Input.TextArea id="replyContent" rows={3} placeholder="输入回复内容" />, onOk: async () => { const c = (document.getElementById('replyContent') as HTMLTextAreaElement)?.value; await api.post(`/inquiries/${r.inquiry_no}/reply`, { content: c }); message.success('回复成功'); actionRef.current?.reload(); } }); }}><SendOutlined /> 回复</a>}
        {['REPLIED','SUBMITTED'].includes(r.status) && <a onClick={async () => { await api.post(`/inquiries/${r.inquiry_no}/convert-to-quotation`); message.success('已转报价'); actionRef.current?.reload(); }}><RetweetOutlined /> 转报价</a>}
      </Space> },
  ];

  const handleCreate = async () => {
    try {
      const values = await form.validateFields();
      setCreateLoading(true);
      await api.post('/inquiries', values);
      message.success('询价单创建成功'); setCreateOpen(false); form.resetFields(); actionRef.current?.reload();
    } catch (err: any) { if (!err?.errorFields) message.error(err?.response?.data?.message || '创建失败'); }
    finally { setCreateLoading(false); }
  };

  return (
    <>
      <ProTable<InquiryItem> headerTitle="询价列表" actionRef={actionRef} rowKey="id" search={{ labelWidth: 'auto' }}
        toolBarRender={() => [<Button key="create" type="primary" icon={<PlusOutlined />} onClick={() => { form.resetFields(); setCreateOpen(true); }}>新建询价</Button>]}
        request={async (params) => {
          try { const res: any = await api.get('/inquiries', { params: { keyword: params.subject || undefined, page: (params.current||1)-1, size: params.pageSize||10 } }); return { data: res.data?.content||[], total: res.data?.total_elements||0, success: true }; }
          catch { return { data:[], total:0, success:false }; }
        }} columns={columns} pagination={{ pageSize: 10, showSizeChanger: true, showQuickJumper: true, showTotal: (total: number) => `共 ${total} 条`, pageSizeOptions: ["10","20","50","100"] }} />
      <Modal title="新建询价" open={createOpen} onCancel={() => setCreateOpen(false)} onOk={handleCreate} confirmLoading={createLoading} width={600} destroyOnClose>
        <Form form={form} layout="vertical">
          <Form.Item name="customer_id" label="客户" rules={[{ required: true, message: '请选择客户' }]}>
            <Select showSearch optionFilterProp="label" placeholder="选择客户" options={customers} />
          </Form.Item>
          <Form.Item name="product_name" label="产品名称"><Input /></Form.Item>
          <Form.Item name="quantity" label="数量"><InputNumber min={1} style={{ width: '100%' }} /></Form.Item>
          <Form.Item name="transport_mode" label="运输方式"><Select options={['SEA','AIR','LAND','RAIL'].map(v=>({value:v,label:v}))} /></Form.Item>
          <Form.Item name="origin_country" label="原产国"><Input /></Form.Item>
          <Form.Item name="port_of_loading" label="起运港"><Input /></Form.Item>
          <Form.Item name="port_of_discharge" label="目的港"><Input /></Form.Item>
          <Form.Item name="remark" label="备注"><Input.TextArea rows={2} /></Form.Item>
        </Form>
      </Modal>
    </>
  );
};
export default InquiryList;
