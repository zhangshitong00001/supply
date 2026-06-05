import React, { useRef, useState } from 'react';
import ProTable, { ProColumns, ActionType } from '@ant-design/pro-table';
import {
  Button,
  Tag,
  Space,
  message,
  Modal,
  Form,
  Input,
  Select,
  Switch,
} from 'antd';
import { PlusOutlined } from '@ant-design/icons';
import dayjs from 'dayjs';

interface UserItem {
  id: number;
  username: string;
  realName: string;
  email: string;
  phone: string;
  role: string;
  department: string;
  isActive: boolean;
  lastLoginAt: string;
  createdAt: string;
}

const mockUsers: UserItem[] = [
  { id: 1, username: 'admin', realName: '系统管理员', email: 'admin@chuanliang.com', phone: '13800000001', role: 'admin', department: 'IT部', isActive: true, lastLoginAt: '2026-06-04 08:30:00', createdAt: '2025-01-01 00:00:00' },
  { id: 2, username: 'zhangsan', realName: '张三', email: 'zhangsan@chuanliang.com', phone: '13800000002', role: 'operator', department: '运营部', isActive: true, lastLoginAt: '2026-06-04 09:15:00', createdAt: '2025-03-15 10:00:00' },
  { id: 3, username: 'lisi', realName: '李四', email: 'lisi@chuanliang.com', phone: '13800000003', role: 'operator', department: '运营部', isActive: true, lastLoginAt: '2026-06-03 17:45:00', createdAt: '2025-03-15 10:30:00' },
  { id: 4, username: 'wangwu', realName: '王五', email: 'wangwu@chuanliang.com', phone: '13800000004', role: 'manager', department: '运营部', isActive: true, lastLoginAt: '2026-06-04 10:00:00', createdAt: '2025-02-01 09:00:00' },
  { id: 5, username: 'zhaoliu', realName: '赵六', email: 'zhaoliu@chuanliang.com', phone: '13800000005', role: 'operator', department: '仓储部', isActive: true, lastLoginAt: '2026-06-04 07:30:00', createdAt: '2025-04-01 14:00:00' },
  { id: 6, username: 'sunqi', realName: '孙七', email: 'sunqi@chuanliang.com', phone: '13800000006', role: 'finance', department: '财务部', isActive: true, lastLoginAt: '2026-06-04 08:00:00', createdAt: '2025-01-15 13:00:00' },
  { id: 7, username: 'zhouba', realName: '周八', email: 'zhouba@chuanliang.com', phone: '13800000007', role: 'sales', department: '销售部', isActive: true, lastLoginAt: '2026-06-03 16:20:00', createdAt: '2025-05-01 11:00:00' },
  { id: 8, username: 'wujiu', realName: '吴九', email: 'wujiu@chuanliang.com', phone: '13800000008', role: 'operator', department: '运营部', isActive: false, lastLoginAt: '2026-05-20 10:00:00', createdAt: '2025-06-01 09:00:00' },
];

const roleColorMap: Record<string, string> = {
  admin: 'red',
  manager: 'purple',
  operator: 'blue',
  finance: 'orange',
  sales: 'green',
};

const roleNameMap: Record<string, string> = {
  admin: '管理员',
  manager: '经理',
  operator: '操作员',
  finance: '财务',
  sales: '销售',
};

const UserManagement: React.FC = () => {
  const actionRef = useRef<ActionType>();
  const [modalOpen, setModalOpen] = useState(false);
  const [form] = Form.useForm();

  const columns: ProColumns<UserItem>[] = [
    { title: '用户名', dataIndex: 'username', key: 'username', width: 110 },
    { title: '姓名', dataIndex: 'realName', key: 'realName', width: 100 },
    { title: '邮箱', dataIndex: 'email', key: 'email', width: 200, search: false },
    { title: '电话', dataIndex: 'phone', key: 'phone', width: 130, search: false },
    {
      title: '角色', dataIndex: 'role', key: 'role', width: 90,
      valueType: 'select',
      valueEnum: { admin: { text: '管理员' }, manager: { text: '经理' }, operator: { text: '操作员' }, finance: { text: '财务' }, sales: { text: '销售' } },
      render: (_, r) => <Tag color={roleColorMap[r.role]}>{roleNameMap[r.role]}</Tag>,
    },
    { title: '部门', dataIndex: 'department', key: 'department', width: 90, search: false },
    {
      title: '状态', dataIndex: 'isActive', key: 'isActive', width: 80,
      render: (_, r) => r.isActive ? <Tag color="success">启用</Tag> : <Tag color="default">禁用</Tag>,
    },
    { title: '最后登录', dataIndex: 'lastLoginAt', key: 'lastLoginAt', width: 160, search: false, render: (_, r) => dayjs(r.lastLoginAt).format('YYYY-MM-DD HH:mm') },
    { title: '创建时间', dataIndex: 'createdAt', key: 'createdAt', width: 170, search: false, render: (_, r) => dayjs(r.createdAt).format('YYYY-MM-DD HH:mm') },
    {
      title: '操作', key: 'action', width: 140, search: false,
      render: (_, record) => (
        <Space>
          <a onClick={() => { form.setFieldsValue(record); setModalOpen(true); }}>编辑</a>
          <a onClick={() => message.success(`${record.isActive ? '禁用' : '启用'}用户成功`)}>
            {record.isActive ? '禁用' : '启用'}
          </a>
        </Space>
      ),
    },
  ];

  return (
    <>
      <ProTable<UserItem>
        headerTitle="用户管理"
        actionRef={actionRef}
        rowKey="id"
        search={{ labelWidth: 'auto' }}
        toolBarRender={() => [
          <Button key="create" type="primary" icon={<PlusOutlined />} onClick={() => { form.resetFields(); setModalOpen(true); }}>
            新建用户
          </Button>,
        ]}
        request={async (params) => {
          let data = [...mockUsers];
          if (params.username) data = data.filter((i) => i.username.includes(params.username as string));
          if (params.realName) data = data.filter((i) => i.realName.includes(params.realName as string));
          if (params.role) data = data.filter((i) => i.role === params.role);
          const page = (params.current || 1) - 1;
          return { data: data.slice(page * (params.pageSize || 10), (page + 1) * (params.pageSize || 10)), total: data.length, success: true };
        }}
        columns={columns}
        pagination={{ pageSize: 10 }}
      />

      <Modal
        title="用户信息"
        open={modalOpen}
        onCancel={() => setModalOpen(false)}
        onOk={() => { message.success('保存成功'); setModalOpen(false); actionRef.current?.reload(); }}
        width={500}
        destroyOnClose
      >
        <Form form={form} layout="vertical">
          <Form.Item name="username" label="用户名" rules={[{ required: true, message: '请输入用户名' }]}>
            <Input placeholder="请输入用户名" />
          </Form.Item>
          <Form.Item name="realName" label="姓名" rules={[{ required: true, message: '请输入姓名' }]}>
            <Input placeholder="请输入姓名" />
          </Form.Item>
          <Form.Item name="email" label="邮箱" rules={[{ type: 'email', message: '邮箱格式不正确' }]}>
            <Input placeholder="请输入邮箱" />
          </Form.Item>
          <Form.Item name="phone" label="电话">
            <Input placeholder="请输入电话" />
          </Form.Item>
          <Form.Item name="role" label="角色" rules={[{ required: true }]}>
            <Select placeholder="选择角色">
              <Select.Option value="admin">管理员</Select.Option>
              <Select.Option value="manager">经理</Select.Option>
              <Select.Option value="operator">操作员</Select.Option>
              <Select.Option value="finance">财务</Select.Option>
              <Select.Option value="sales">销售</Select.Option>
            </Select>
          </Form.Item>
          <Form.Item name="department" label="部门">
            <Input placeholder="请输入部门" />
          </Form.Item>
          <Form.Item name="isActive" label="启用状态" valuePropName="checked">
            <Switch />
          </Form.Item>
        </Form>
      </Modal>
    </>
  );
};

export default UserManagement;
