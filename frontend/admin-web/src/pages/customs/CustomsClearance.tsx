import React, { useRef, useState } from 'react';
import ProTable, { ProColumns, ActionType } from '@ant-design/pro-table';
import { Button, Tag, Space, message, Modal, Form, Input, InputNumber, Select, DatePicker } from 'antd';
import { PlusOutlined, SyncOutlined, DollarOutlined } from '@ant-design/icons';
import dayjs from 'dayjs';
import api from '../../services/api';

interface CItem { id: number; declaration_no: string; business_no: string; customs_type: string; declaration_type: string; customs_port: string; status: string; submit_time: string; release_time: string; amount: number; tax_amount: number; }

const sMap: Record<string, string> = { PENDING: 'default', SUBMITTED: 'processing', UNDER_REVIEW: 'processing', RELEASED: 'success', ABNORMAL: 'error' };
const sName: Record<string, string> = { PENDING: '待申报', SUBMITTED: '已申报', UNDER_REVIEW: '审核中', RELEASED: '已放行', ABNORMAL: '异常' };

const CustomsClearance: React.FC = () => {
  const actionRef = useRef<ActionType>();
  const [modalOpen, setModalOpen] = useState(false);
  const [saveLoading, setSaveLoading] = useState(false);
  const [form] = Form.useForm();

  const columns: ProColumns<CItem>[] = [
    { title: '报关编号', dataIndex: 'declaration_no', key: 'declaration_no', width: 170, search: false },
    { title: '业务编号', dataIndex: 'business_no', key: 'business_no', width: 160 },
    { title: '报关类型', dataIndex: 'customs_type', key: 'customs_type', width: 100, search: false,
      render: (v) => <Tag>{v === 'IMPORT' ? '进口' : v === 'EXPORT' ? '出口' : v}</Tag> },
    { title: '口岸', dataIndex: 'customs_port', key: 'customs_port', width: 110 },
    { title: '状态', dataIndex: 'status', key: 'status', width: 90,
      render: (_, r) => <Tag color={sMap[r.status]||'default'}>{sName[r.status]||r.status}</Tag> },
    { title: '金额', dataIndex: 'amount', key: 'amount', width: 110, search: false,
      render: (_, r) => r.amount > 0 ? `¥${Number(r.amount).toLocaleString()}` : '-' },
    { title: '税金', dataIndex: 'tax_amount', key: 'tax_amount', width: 100, search: false,
      render: (_, r) => r.tax_amount > 0 ? <Tag color="orange">¥{Number(r.tax_amount).toLocaleString()}</Tag> : '-' },
    { title: '操作', key: 'action', width: 180, search: false,
      render: (_, r) => <Space size="small">
        {['PENDING','SUBMITTED','UNDER_REVIEW'].includes(r.status) && <a onClick={async () => { await api.post(`/customs/declarations/${r.id}/sync`); message.success('同步成功'); actionRef.current?.reload(); }}><SyncOutlined /> 同步</a>}
        {r.status === 'RELEASED' && <a onClick={async () => { await api.post(`/customs/declarations/${r.id}/send-tax-confirmation`); message.success('发送成功'); actionRef.current?.reload(); }}><DollarOutlined /> 缴税确认</a>}
      </Space> },
  ];

  const handleCreate = async () => {
    try { const v = await form.validateFields(); setSaveLoading(true); await api.post('/customs/declarations', v); message.success('创建成功'); setModalOpen(false); form.resetFields(); actionRef.current?.reload(); }
    catch (err: any) { if (!err?.errorFields) message.error(err?.response?.data?.message || '创建失败'); } finally { setSaveLoading(false); }
  };

  return (
    <>
      <ProTable<CItem> headerTitle="报关管理" actionRef={actionRef} rowKey="id" search={{ labelWidth: 'auto' }}
        toolBarRender={() => [<Button key="new" type="primary" icon={<PlusOutlined />} onClick={() => { form.resetFields(); setModalOpen(true); }}>新增报关单</Button>]}
        request={async (params) => {
          try {
            const query: any = { page: (params.current||1)-1, size: params.pageSize||10 };
            if (params.business_no) query.business_no = params.business_no;
            const res: any = await api.get('/customs/declarations', { params: query });
            return { data: res.data?.content || [], total: res.data?.total_elements || 0, success: true };
          } catch { return { data:[], total:0, success:false }; }
        }} columns={columns} pagination={{ pageSize: 10, showSizeChanger: true, showQuickJumper: true, showTotal: (total: number) => `共 ${total} 条`, pageSizeOptions: ["10","20","50","100"] }} />
      <Modal title="新增报关单" open={modalOpen} onCancel={() => setModalOpen(false)} onOk={handleCreate} confirmLoading={saveLoading} width={500} destroyOnClose>
        <Form form={form} layout="vertical">
          <Form.Item name="business_no" label="业务编号" rules={[{ required: true }]}><Input /></Form.Item>
          <Form.Item name="customs_type" label="报关类型"><Select options={[{value:'IMPORT',label:'进口'},{value:'EXPORT',label:'出口'}]} /></Form.Item>
          <Form.Item name="port" label="口岸"><Input placeholder="如：蛇口海关" /></Form.Item>
          <Form.Item name="declared_amount" label="申报金额"><InputNumber min={0} style={{ width: '100%' }} /></Form.Item>
        </Form>
      </Modal>
    </>
  );
};
export default CustomsClearance;
