import React, { useRef, useState } from 'react';
import ProTable, { ProColumns, ActionType } from '@ant-design/pro-table';
import { Button, Tag, Modal, Form, Input, Select, message, Space } from 'antd';
import { PlusOutlined } from '@ant-design/icons';
import dayjs from 'dayjs';
import api from '../../services/api';

interface SupplierItem {
  id: number;
  supplier_no: string;
  name_cn: string;
  name_en: string;
  supplier_type: string;
  contact_person: string;
  contact_phone: string;
  contact_email: string;
  service_scope: any;
  is_active: boolean;
  created_at: string;
}

const SupplierList: React.FC = () => {
  const actionRef = useRef<ActionType>();
  const [modalOpen, setModalOpen] = useState(false);
  const [createLoading, setCreateLoading] = useState(false);
  const [form] = Form.useForm();

  const columns: ProColumns<SupplierItem>[] = [
    { title: '供应商编号', dataIndex: 'supplier_no', key: 'supplier_no', width: 150, search: false },
    { title: '中文名称', dataIndex: 'name_cn', key: 'name_cn', ellipsis: true,
      fieldProps: { placeholder: '输入名称搜索' } },
    { title: '英文名称', dataIndex: 'name_en', key: 'name_en', ellipsis: true, width: 180, search: false },
    { title: '类型', dataIndex: 'supplier_type', key: 'supplier_type', width: 100, search: false },
    { title: '联系人', dataIndex: 'contact_person', key: 'contact_person', width: 100, search: false },
    { title: '联系电话', dataIndex: 'contact_phone', key: 'contact_phone', width: 130, search: false },
    {
      title: '状态', dataIndex: 'is_active', key: 'is_active', width: 80,
      valueType: 'select', valueEnum: { true: '活跃', false: '非活跃' },
      render: (_, r) => <Tag color={r.is_active ? 'success' : 'default'}>{r.is_active ? '合作中' : '已暂停'}</Tag>,
    },
    { title: '创建时间', dataIndex: 'created_at', key: 'created_at', width: 170, search: false,
      render: (_, r) => r.created_at ? dayjs(r.created_at).format('YYYY-MM-DD HH:mm') : '-' },
  ];

  const handleCreate = async () => {
    try {
      const values = await form.validateFields();
      setCreateLoading(true);
      await api.post('/suppliers', values);
      message.success('供应商创建成功');
      setModalOpen(false);
      form.resetFields();
      actionRef.current?.reload();
    } catch (err: any) {
      if (err?.errorFields) return;
      message.error(err?.response?.data?.message || '创建失败');
    } finally {
      setCreateLoading(false);
    }
  };

  return (
    <>
      <ProTable<SupplierItem>
        headerTitle="供应商列表"
        actionRef={actionRef}
        rowKey="id"
        search={{ labelWidth: 'auto' }}
        toolBarRender={() => [
          <Button key="create" type="primary" icon={<PlusOutlined />} onClick={() => { form.resetFields(); setModalOpen(true); }}>
            新建供应商
          </Button>,
        ]}
        request={async (params) => {
          try {
            const res: any = await api.get('/suppliers', { params: {
              keyword: params.name_cn || undefined,
              page: (params.current || 1) - 1,
              size: params.pageSize || 10,
            }});
            return { data: res.data?.content || [], total: res.data?.total_elements || 0, success: true };
          } catch { return { data: [], total: 0, success: false }; }
        }}
        columns={columns}
        pagination={{ pageSize: 10, showSizeChanger: true, showQuickJumper: true, showTotal: (total: number) => `共 ${total} 条`, pageSizeOptions: ["10","20","50","100"] }}
      />
      <Modal title="新建供应商" open={modalOpen} onCancel={() => setModalOpen(false)}
        onOk={handleCreate} confirmLoading={createLoading} width={600} destroyOnClose>
        <Form form={form} layout="vertical">
          <Form.Item name="name_cn" label="中文名称" rules={[{ required: true, message: '请输入' }]}>
            <Input placeholder="请输入中文名称" /></Form.Item>
          <Form.Item name="name_en" label="英文名称"><Input placeholder="请输入英文名称" /></Form.Item>
          <Form.Item name="supplier_type" label="供应商类型">
            <Select placeholder="选择类型">
              <Select.Option value="FREIGHT">货代</Select.Option>
              <Select.Option value="CUSTOMS">报关行</Select.Option>
              <Select.Option value="WAREHOUSE">仓储</Select.Option>
              <Select.Option value="TRANSPORT">运输</Select.Option>
            </Select>
          </Form.Item>
          <Form.Item name="contact_person" label="联系人" rules={[{ required: true }]}>
            <Input placeholder="请输入联系人" /></Form.Item>
          <Form.Item name="contact_phone" label="联系电话" rules={[{ required: true }]}>
            <Input placeholder="请输入联系电话" /></Form.Item>
          <Form.Item name="contact_email" label="邮箱"><Input placeholder="请输入邮箱" /></Form.Item>
          <Form.Item name="address" label="地址"><Input.TextArea rows={2} /></Form.Item>
        </Form>
      </Modal>
    </>
  );
};

export default SupplierList;
