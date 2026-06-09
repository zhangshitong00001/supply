import React, { useState, useRef } from 'react';
import ProTable, { ProColumns, ActionType } from '@ant-design/pro-table';
import {
  Button,
  Tag,
  Modal,
  Form,
  Input,
  Select,
  message,
  Space,
} from 'antd';
import { PlusOutlined } from '@ant-design/icons';
import { useNavigate } from 'react-router-dom';
import dayjs from 'dayjs';
import { customerService } from '../../services/customerService';

interface CustomerItem {
  id: number;
  customer_no: string;
  name_cn: string;
  name_en: string;
  contact_person: string;
  contact_phone: string;
  contact_email: string;
  customer_level: string;
  business_scope: any;
  is_active: boolean;
  created_at: string;
  address: string;
}

const levelColorMap: Record<string, string> = {
  A: 'red',
  B: 'blue',
  C: 'green',
  D: 'default',
};

const CustomerList: React.FC = () => {
  const actionRef = useRef<ActionType>();
  const navigate = useNavigate();
  const [modalOpen, setModalOpen] = useState(false);
  const [createLoading, setCreateLoading] = useState(false);
  const [form] = Form.useForm();

  const columns: ProColumns<CustomerItem>[] = [
    {
      title: '客户编号',
      dataIndex: 'customer_no',
      key: 'customer_no',
      width: 150,
      search: false,
    },
    {
      title: '客户名称',
      dataIndex: 'name_cn',
      key: 'name_cn',
      ellipsis: true,
      fieldProps: { placeholder: '输入客户名称搜索' },
    },
    {
      title: '英文名称',
      dataIndex: 'name_en',
      key: 'name_en',
      ellipsis: true,
      width: 180,
      search: false,
    },
    {
      title: '联系人',
      dataIndex: 'contact_person',
      key: 'contact_person',
      width: 100,
      search: false,
    },
    {
      title: '联系电话',
      dataIndex: 'contact_phone',
      key: 'contact_phone',
      width: 130,
      search: false,
    },
    {
      title: '邮箱',
      dataIndex: 'contact_email',
      key: 'contact_email',
      width: 180,
      search: false,
    },
    {
      title: '客户等级',
      dataIndex: 'customer_level',
      key: 'customer_level',
      width: 90,
      valueType: 'select',
      valueEnum: { A: 'A级', B: 'B级', C: 'C级', D: 'D级' },
      render: (_, record) => (
        <Tag color={levelColorMap[record.customer_level] || 'default'}>
          {record.customer_level}级
        </Tag>
      ),
    },
    {
      title: '状态',
      dataIndex: 'is_active',
      key: 'is_active',
      width: 80,
      valueType: 'select',
      valueEnum: { true: '活跃', false: '非活跃' },
      render: (_, record) => (
        <Tag color={record.is_active ? 'success' : 'default'}>
          {record.is_active ? '活跃' : '非活跃'}
        </Tag>
      ),
    },
    {
      title: '创建时间',
      dataIndex: 'created_at',
      key: 'created_at',
      width: 170,
      search: false,
      render: (_, record) =>
        record.created_at ? dayjs(record.created_at).format('YYYY-MM-DD HH:mm') : '-',
    },
    {
      title: '操作',
      key: 'action',
      width: 120,
      search: false,
      render: (_, record) => (
        <Space>
          <a onClick={() => navigate(`/data/customers/${record.customer_no}`)}>查看</a>
        </Space>
      ),
    },
  ];

  const handleCreate = async () => {
    try {
      const values = await form.validateFields();
      setCreateLoading(true);
      await customerService.createCustomer(values);
      message.success('客户创建成功');
      setModalOpen(false);
      form.resetFields();
      actionRef.current?.reload();
    } catch (err: any) {
      if (err?.errorFields) return; // form validation error
      message.error(err?.response?.data?.message || '创建失败');
    } finally {
      setCreateLoading(false);
    }
  };

  return (
    <>
      <ProTable<CustomerItem>
        headerTitle="客户列表"
        actionRef={actionRef}
        rowKey="id"
        search={{ labelWidth: 'auto' }}
        toolBarRender={() => [
          <Button
            key="create"
            type="primary"
            icon={<PlusOutlined />}
            onClick={() => setModalOpen(true)}
          >
            新建客户
          </Button>,
        ]}
        request={async (params) => {
          try {
            const res: any = await customerService.getCustomers({
              keyword: (params.name_cn as string) || undefined,
              level: (params.customer_level as string) || undefined,
              is_active: params.is_active !== undefined ? params.is_active : undefined,
              page: (params.current || 1) - 1,
              pageSize: params.pageSize || 10,
            });
            // customerService.getCustomers 已返回 { data, total, success } 格式
            return res;
          } catch {
            return { data: [], total: 0, success: false };
          }
        }}
        columns={columns}
        pagination={{ pageSize: 10, showSizeChanger: true, showQuickJumper: true, showTotal: (total: number) => `共 ${total} 条`, pageSizeOptions: ["10","20","50","100"] }}
      />

      <Modal
        title="新建客户"
        open={modalOpen}
        onCancel={() => setModalOpen(false)}
        onOk={handleCreate}
        confirmLoading={createLoading}
        width={600}
        destroyOnClose
      >
        <Form form={form} layout="vertical">
          <Form.Item
            name="name_cn"
            label="客户名称（中文）"
            rules={[{ required: true, message: '请输入客户名称' }]}
          >
            <Input placeholder="请输入中文名称" />
          </Form.Item>
          <Form.Item name="name_en" label="客户名称（英文）">
            <Input placeholder="请输入英文名称" />
          </Form.Item>
          <Form.Item
            name="contact_person"
            label="联系人"
            rules={[{ required: true, message: '请输入联系人' }]}
          >
            <Input placeholder="请输入联系人" />
          </Form.Item>
          <Form.Item
            name="contact_phone"
            label="联系电话"
            rules={[{ required: true, message: '请输入联系电话' }]}
          >
            <Input placeholder="请输入联系电话" />
          </Form.Item>
          <Form.Item name="contact_email" label="邮箱">
            <Input placeholder="请输入邮箱" />
          </Form.Item>
          <Form.Item name="customer_level" label="客户等级" initialValue="C">
            <Select placeholder="选择客户等级">
              <Select.Option value="A">A级</Select.Option>
              <Select.Option value="B">B级</Select.Option>
              <Select.Option value="C">C级</Select.Option>
              <Select.Option value="D">D级</Select.Option>
            </Select>
          </Form.Item>
          <Form.Item name="address" label="地址">
            <Input.TextArea rows={2} placeholder="请输入地址" />
          </Form.Item>
        </Form>
      </Modal>
    </>
  );
};

export default CustomerList;
