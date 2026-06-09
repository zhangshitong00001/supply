import React, { useRef, useState } from 'react';
import ProTable, { ProColumns, ActionType } from '@ant-design/pro-table';
import { Button, Tag, Space, message, Modal, Form, Input, Select, Switch } from 'antd';
import { PlusOutlined } from '@ant-design/icons';
import dayjs from 'dayjs';
import api from '../../services/api';

interface UserItem {
  id: number;
  user_no: string;
  username: string;
  display_name: string;
  role_type: string;
  department: string;
  phone: string;
  email: string;
  is_active: boolean;
  last_login_at: string;
  created_at: string;
}

const roleColorMap: Record<string, string> = {
  ADMIN: 'red',
  MANAGER: 'purple',
  OPERATOR: 'blue',
  FINANCE: 'orange',
  SALES: 'green',
};

const roleNameMap: Record<string, string> = {
  ADMIN: '管理员',
  MANAGER: '经理',
  OPERATOR: '操作员',
  FINANCE: '财务',
  SALES: '销售',
};

const UserManagement: React.FC = () => {
  const actionRef = useRef<ActionType>();
  const [modalOpen, setModalOpen] = useState(false);
  const [editMode, setEditMode] = useState(false);
  const [editUserId, setEditUserId] = useState<number | null>(null);
  const [saveLoading, setSaveLoading] = useState(false);
  const [form] = Form.useForm();

  const columns: ProColumns<UserItem>[] = [
    { title: '用户名', dataIndex: 'username', key: 'username', width: 110,
      fieldProps: { placeholder: '搜索用户名' } },
    { title: '姓名', dataIndex: 'display_name', key: 'display_name', width: 100 },
    { title: '邮箱', dataIndex: 'email', key: 'email', width: 200, search: false },
    { title: '电话', dataIndex: 'phone', key: 'phone', width: 130, search: false },
    {
      title: '角色', dataIndex: 'role_type', key: 'role_type', width: 90,
      valueType: 'select',
      valueEnum: { ADMIN: '管理员', MANAGER: '经理', OPERATOR: '操作员', FINANCE: '财务', SALES: '销售' },
      render: (_, r) => <Tag color={roleColorMap[r.role_type] || 'default'}>{roleNameMap[r.role_type] || r.role_type}</Tag>,
    },
    { title: '部门', dataIndex: 'department', key: 'department', width: 90, search: false },
    {
      title: '状态', dataIndex: 'is_active', key: 'is_active', width: 80,
      valueType: 'select', valueEnum: { true: '启用', false: '禁用' },
      render: (_, r) => r.is_active ? <Tag color="success">启用</Tag> : <Tag color="default">禁用</Tag>,
    },
    { title: '最后登录', dataIndex: 'last_login_at', key: 'last_login_at', width: 160, search: false,
      render: (_, r) => r.last_login_at ? dayjs(r.last_login_at).format('YYYY-MM-DD HH:mm') : '-' },
    { title: '创建时间', dataIndex: 'created_at', key: 'created_at', width: 170, search: false,
      render: (_, r) => r.created_at ? dayjs(r.created_at).format('YYYY-MM-DD HH:mm') : '-' },
    {
      title: '操作', key: 'action', width: 160, search: false,
      render: (_, record) => (
        <Space>
          <a onClick={() => { setEditMode(true); setEditUserId(record.id); form.setFieldsValue(record); setModalOpen(true); }}>
            编辑
          </a>
          <a onClick={() => handleToggleStatus(record)}>
            {record.is_active ? '禁用' : '启用'}
          </a>
        </Space>
      ),
    },
  ];

  const handleToggleStatus = async (user: UserItem) => {
    try {
      await api.put(`/auth/users/${user.id}/status`, { is_active: !user.is_active });
      message.success(user.is_active ? '已禁用' : '已启用');
      actionRef.current?.reload();
    } catch (err: any) {
      message.error(err?.response?.data?.message || '操作失败');
    }
  };

  const handleSave = async () => {
    try {
      const values = await form.validateFields();
      setSaveLoading(true);

      if (editMode && editUserId) {
        const updateData: any = {
          display_name: values.display_name,
          role_type: values.role_type,
          department: values.department,
          phone: values.phone,
          email: values.email,
          is_active: values.is_active,
        };
        await api.put(`/auth/users/${editUserId}`, updateData);
        message.success('用户更新成功');
      } else {
        await api.post('/auth/users', {
          username: values.username,
          password: values.password,
          display_name: values.display_name,
          role_type: values.role_type,
          department: values.department,
          phone: values.phone,
          email: values.email,
          is_active: values.is_active !== false,
        });
        message.success('用户创建成功');
      }

      setModalOpen(false);
      form.resetFields();
      setEditMode(false);
      setEditUserId(null);
      actionRef.current?.reload();
    } catch (err: any) {
      if (err?.errorFields) return;
      message.error(err?.response?.data?.message || '保存失败');
    } finally {
      setSaveLoading(false);
    }
  };

  return (
    <>
      <ProTable<UserItem>
        headerTitle="用户管理"
        actionRef={actionRef}
        rowKey="id"
        search={{ labelWidth: 'auto' }}
        toolBarRender={() => [
          <Button key="create" type="primary" icon={<PlusOutlined />}
            onClick={() => { setEditMode(false); setEditUserId(null); form.resetFields(); setModalOpen(true); }}>
            新建用户
          </Button>,
        ]}
        request={async (params) => {
          try {
            const res: any = await api.get('/auth/users', { params: {
              keyword: (params.username || params.display_name) as string || undefined,
              role: params.role_type || undefined,
              page: (params.current || 1) - 1,
              size: params.pageSize || 10,
            }});
            return { data: res.data?.content || [], total: res.data?.total_elements || 0, success: true };
          } catch { return { data: [], total: 0, success: false }; }
        }}
        columns={columns}
        pagination={{ pageSize: 10, showSizeChanger: true, showQuickJumper: true, showTotal: (total: number) => `共 ${total} 条`, pageSizeOptions: ["10","20","50","100"] }}
      />

      <Modal
        title={editMode ? '编辑用户' : '新建用户'}
        open={modalOpen}
        onCancel={() => { setModalOpen(false); setEditMode(false); setEditUserId(null); }}
        onOk={handleSave}
        confirmLoading={saveLoading}
        width={500}
        destroyOnClose
      >
        <Form form={form} layout="vertical">
          <Form.Item name="username" label="用户名" rules={[{ required: !editMode, message: '请输入用户名' }]}>
            <Input placeholder="请输入用户名" disabled={editMode} />
          </Form.Item>
          {!editMode && (
            <Form.Item name="password" label="密码" rules={[{ required: true, message: '请输入密码' }]}>
              <Input.Password placeholder="请输入密码" />
            </Form.Item>
          )}
          <Form.Item name="display_name" label="姓名" rules={[{ required: true, message: '请输入姓名' }]}>
            <Input placeholder="请输入姓名" />
          </Form.Item>
          <Form.Item name="email" label="邮箱" rules={[{ type: 'email', message: '邮箱格式不正确' }]}>
            <Input placeholder="请输入邮箱" />
          </Form.Item>
          <Form.Item name="phone" label="电话">
            <Input placeholder="请输入电话" />
          </Form.Item>
          <Form.Item name="role_type" label="角色" rules={[{ required: true }]} initialValue="OPERATOR">
            <Select placeholder="选择角色">
              <Select.Option value="ADMIN">管理员</Select.Option>
              <Select.Option value="MANAGER">经理</Select.Option>
              <Select.Option value="OPERATOR">操作员</Select.Option>
              <Select.Option value="FINANCE">财务</Select.Option>
              <Select.Option value="SALES">销售</Select.Option>
            </Select>
          </Form.Item>
          <Form.Item name="department" label="部门">
            <Input placeholder="请输入部门" />
          </Form.Item>
          <Form.Item name="is_active" label="启用状态" valuePropName="checked" initialValue={true}>
            <Switch />
          </Form.Item>
        </Form>
      </Modal>
    </>
  );
};

export default UserManagement;
