import React, { useState, useRef, useEffect } from 'react';
import ProTable, { ProColumns, ActionType } from '@ant-design/pro-table';
import { Button, Tag, Space, Modal, Form, Input, InputNumber, Select, message } from 'antd';
import { PlusOutlined, CopyOutlined } from '@ant-design/icons';
import dayjs from 'dayjs';
import api from '../../services/api';

interface APItem {
  id: number;
  ap_no: string;
  business_no: string;
  supplier_name: string;
  fee_type: string;
  amount: number;
  contract_price: number;
  status: string;
  created_at: string;
}

const statusConfig: Record<string, { color: string; text: string }> = {
  PENDING_ENTRY: { color: 'default', text: '待录入' }, PENDING_REVIEW: { color: 'processing', text: '待审核' },
  REVIEWED: { color: 'cyan', text: '审核完成' }, INVOICED: { color: 'blue', text: '已开票' },
  PAID: { color: 'success', text: '已付款' }, COMPLETED: { color: 'success', text: '已完结' },
  CANCELLED: { color: 'default', text: '已取消' },
};

const AccountsPayable: React.FC = () => {
  const actionRef = useRef<ActionType>();
  const [modalOpen, setModalOpen] = useState(false);
  const [loading, setLoading] = useState(false);
  const [suppliers, setSuppliers] = useState<any[]>([]);
  const [form] = Form.useForm();

  useEffect(() => {
    api.get('/suppliers', { params: { size: 200 } }).then((res: any) => {
      setSuppliers((res.data?.content || []).map((s: any) => ({ value: s.id, label: s.name_cn })));
    }).catch(() => {});
  }, []);

  const columns: ProColumns<APItem>[] = [
    { title: '应付编号', dataIndex: 'ap_no', key: 'ap_no', width: 160, search: false },
    { title: '业务编号', dataIndex: 'business_no', key: 'business_no', width: 160, search: false },
    { title: '供应商', dataIndex: 'supplier_name', key: 'supplier_name', ellipsis: true,
      fieldProps: { placeholder: '搜索供应商' } },
    { title: '费用类型', dataIndex: 'fee_type', key: 'fee_type', width: 100, search: false },
    { title: '金额', dataIndex: 'amount', key: 'amount', width: 120, search: false,
      render: (_, r) => `¥${Number(r.amount).toLocaleString()}` },
    { title: '合同价', dataIndex: 'contract_price', key: 'contract_price', width: 110, search: false,
      render: (_, r) => r.contract_price ? `¥${Number(r.contract_price).toLocaleString()}` : '-' },
    { title: '状态', dataIndex: 'status', key: 'status', width: 90,
      valueType: 'select',
      valueEnum: Object.fromEntries(Object.entries(statusConfig).map(([k, v]) => [k, v.text])),
      render: (_, r) => <Tag color={statusConfig[r.status]?.color || 'default'}>{statusConfig[r.status]?.text || r.status}</Tag> },
    { title: '创建时间', dataIndex: 'created_at', key: 'created_at', width: 170, search: false,
      render: (_, r) => r.created_at ? dayjs(r.created_at).format('YYYY-MM-DD HH:mm') : '-' },
    { title: '操作', key: 'action', width: 120, search: false,
      render: (_, r) => <Space>
        <a onClick={async () => { try { await api.post(`/finance/accounts-payable/${r.id}/copy-to-receivable`); message.success('已复制为应收'); actionRef.current?.reload(); } catch { message.error('操作失败'); } }}><CopyOutlined /> 转应收</a>
      </Space> },
  ];

  const handleCreate = async () => {
    try {
      const values = await form.validateFields();
      setLoading(true);
      await api.post('/finance/accounts-payable', values);
      message.success('应付账款创建成功');
      setModalOpen(false); form.resetFields(); actionRef.current?.reload();
    } catch (err: any) { if (!err?.errorFields) message.error(err?.response?.data?.message || '创建失败'); }
    finally { setLoading(false); }
  };

  return (
    <>
      <ProTable<APItem>
        headerTitle="应付账款" actionRef={actionRef} rowKey="id" search={{ labelWidth: 'auto' }}
        toolBarRender={() => [
          <Button key="create" type="primary" icon={<PlusOutlined />} onClick={() => { form.resetFields(); setModalOpen(true); }}>新建应付</Button>,
        ]}
        request={async (params) => {
          try {
            const res: any = await api.get('/finance/accounts-payable', { params: {
              keyword: params.supplier_name || undefined,
              status: params.status || undefined,
              page: (params.current || 1) - 1,
              size: params.pageSize || 10,
            }});
            return { data: res.data?.content || [], total: res.data?.total_elements || 0, success: true };
          } catch { return { data: [], total: 0, success: false }; }
        }}
        columns={columns} pagination={{ pageSize: 10, showSizeChanger: true, showQuickJumper: true, showTotal: (total: number) => `共 ${total} 条`, pageSizeOptions: ["10","20","50","100"] }}
      />
      <Modal title="新建应付账款" open={modalOpen} onCancel={() => setModalOpen(false)} onOk={handleCreate} confirmLoading={loading} width={500} destroyOnClose>
        <Form form={form} layout="vertical">
          <Form.Item name="business_no" label="业务编号" rules={[{ required: true }]}><Input /></Form.Item>
          <Form.Item name="supplier_id" label="供应商"><Select showSearch optionFilterProp="label" placeholder="选择供应商" options={suppliers} allowClear /></Form.Item>
          <Form.Item name="fee_type" label="费用类型" rules={[{ required: true }]}><Input placeholder="如：国际运费、报关费" /></Form.Item>
          <Form.Item name="amount" label="金额" rules={[{ required: true }]}><InputNumber min={0} style={{ width: '100%' }} /></Form.Item>
          <Form.Item name="contract_price" label="合同价格"><InputNumber min={0} style={{ width: '100%' }} /></Form.Item>
        </Form>
      </Modal>
    </>
  );
};

export default AccountsPayable;
