import React, { useRef, useState, useEffect } from 'react';
import ProTable, { ProColumns, ActionType } from '@ant-design/pro-table';
import { Button, Tag, Space, message, Modal, Form, Input, Select, DatePicker, InputNumber } from 'antd';
import { PlusOutlined, FormOutlined } from '@ant-design/icons';
import dayjs from 'dayjs';
import api from '../../services/api';

interface ContractItem { id: number; contract_no: string; customer_name: string; status: string; total_amount: number; signed_at: string; created_at: string; }

const statusMap: Record<string, { color: string; text: string }> = {
  DRAFT: { color: 'default', text: '草稿' }, SIGNED: { color: 'success', text: '已签署' },
  EXECUTING: { color: 'processing', text: '执行中' }, COMPLETED: { color: 'success', text: '已完成' }, TERMINATED: { color: 'default', text: '已终止' },
};

const ContractList: React.FC = () => {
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

  const columns: ProColumns<ContractItem>[] = [
    { title: '合同编号', dataIndex: 'contract_no', key: 'contract_no', width: 170, search: false },
    { title: '客户', dataIndex: 'customer_name', key: 'customer_name', width: 200, ellipsis: true, fieldProps: { placeholder: '搜索' } },
    { title: '总金额', dataIndex: 'total_amount', key: 'total_amount', width: 130, search: false,
      render: (_, r) => r.total_amount ? `CNY ${Number(r.total_amount).toLocaleString()}` : '-' },
    { title: '状态', dataIndex: 'status', key: 'status', width: 90,
      render: (_, r) => <Tag color={statusMap[r.status]?.color || 'default'}>{statusMap[r.status]?.text || r.status}</Tag> },
    { title: '创建时间', dataIndex: 'created_at', key: 'created_at', width: 170, search: false,
      render: (_, r) => r.created_at ? dayjs(r.created_at).format('YYYY-MM-DD HH:mm') : '-' },
    { title: '操作', key: 'action', width: 140, search: false,
      render: (_, r) => <Space size="small">
        {r.status === 'DRAFT' && <a onClick={() => { Modal.confirm({ title: '签署合同', content: `确认签署合同 ${r.contract_no}？`, onOk: async () => { await api.put(`/contracts/${r.contract_no}/status`, { status: 'SIGNED' }); message.success('已签署'); actionRef.current?.reload(); } }); }}><FormOutlined /> 签署</a>}
        {r.status === 'SIGNED' && <a onClick={async () => { await api.put(`/contracts/${r.contract_no}/status`, { status: 'EXECUTING' }); message.success('开始执行'); actionRef.current?.reload(); }}>执行</a>}
        {r.status === 'EXECUTING' && <a onClick={async () => { await api.put(`/contracts/${r.contract_no}/status`, { status: 'COMPLETED' }); message.success('已完成'); actionRef.current?.reload(); }}>完成</a>}
      </Space> },
  ];

  const handleCreate = async () => {
    try {
      const values = await form.validateFields();
      setCreateLoading(true);
      await api.post('/contracts', values);
      message.success('合同创建成功'); setCreateOpen(false); form.resetFields(); actionRef.current?.reload();
    } catch (err: any) { if (!err?.errorFields) message.error(err?.response?.data?.message || '创建失败'); }
    finally { setCreateLoading(false); }
  };

  return (
    <>
      <ProTable<ContractItem> headerTitle="合同列表" actionRef={actionRef} rowKey="id" search={{ labelWidth: 'auto' }}
        toolBarRender={() => [<Button key="create" type="primary" icon={<PlusOutlined />} onClick={() => { form.resetFields(); setCreateOpen(true); }}>新建合同</Button>]}
        request={async (params) => {
          try { const res: any = await api.get('/contracts', { params: { keyword: params.customer_name || undefined, page: (params.current||1)-1, size: params.pageSize||10 } }); return { data: res.data?.content||[], total: res.data?.total_elements||0, success: true }; }
          catch { return { data:[], total:0, success:false }; }
        }} columns={columns} pagination={{ pageSize: 10, showSizeChanger: true, showQuickJumper: true, showTotal: (total: number) => `共 ${total} 条`, pageSizeOptions: ["10","20","50","100"] }} />
      <Modal title="新建合同" open={createOpen} onCancel={() => setCreateOpen(false)} onOk={handleCreate} confirmLoading={createLoading} width={600} destroyOnClose>
        <Form form={form} layout="vertical">
          <Form.Item name="customer_id" label="客户" rules={[{ required: true, message: '请选择客户' }]}>
            <Select showSearch optionFilterProp="label" placeholder="选择客户" options={customers} />
          </Form.Item>
          <Form.Item name="contract_amount" label="合同金额"><InputNumber min={0} style={{ width: '100%' }} /></Form.Item>
          <Form.Item name="currency" label="币种" initialValue="CNY"><Select options={['CNY','USD','EUR'].map(v=>({value:v,label:v}))} /></Form.Item>
          <Form.Item name="effective_date" label="生效日期"><DatePicker style={{ width: '100%' }} /></Form.Item>
          <Form.Item name="expiry_date" label="到期日期"><DatePicker style={{ width: '100%' }} /></Form.Item>
          <Form.Item name="remark" label="备注"><Input.TextArea rows={2} /></Form.Item>
        </Form>
      </Modal>
    </>
  );
};
export default ContractList;
