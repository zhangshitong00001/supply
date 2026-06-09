import React, { useEffect, useState, useRef } from 'react';
import ProTable, { ProColumns, ActionType } from '@ant-design/pro-table';
import { Button, Tag, Space, Badge, Card, Row, Col, Statistic, message, Modal, Input, Select, Form } from 'antd';
import { MailOutlined, BellOutlined, CheckOutlined, SendOutlined } from '@ant-design/icons';
import dayjs from 'dayjs';
import api from '../../services/api';

interface NotificationItem {
  id: number;
  title: string;
  content: string;
  type: string;
  is_read: boolean;
  recipient: string;
  created_at: string;
}

const typeColor: Record<string, string> = {
  SYSTEM: 'blue', ORDER: 'green', FINANCE: 'orange', ALERT: 'red', REMINDER: 'purple',
};
const typeName: Record<string, string> = {
  SYSTEM: '系统', ORDER: '订单', FINANCE: '财务', ALERT: '告警', REMINDER: '提醒',
};

const NotificationCenter: React.FC = () => {
  const actionRef = useRef<ActionType>();
  const [unreadCount, setUnreadCount] = useState(0);
  const [sendOpen, setSendOpen] = useState(false);
  const [sendLoading, setSendLoading] = useState(false);
  const [form] = Form.useForm();

  const fetchUnread = async () => {
    try {
      const res: any = await api.get('/notifications/unread-count');
      setUnreadCount(res.data?.count || res.data || 0);
    } catch { /* ignore */ }
  };

  useEffect(() => { fetchUnread(); }, []);

  const columns: ProColumns<NotificationItem>[] = [
    { title: '标题', dataIndex: 'title', key: 'title', width: 200, ellipsis: true },
    { title: '内容', dataIndex: 'content', key: 'content', ellipsis: true, search: false },
    {
      title: '类型', dataIndex: 'type', key: 'type', width: 80,
      valueType: 'select',
      valueEnum: Object.fromEntries(Object.entries(typeName).map(([k, v]) => [k, v])),
      render: (_, r) => <Tag color={typeColor[r.type] || 'default'}>{typeName[r.type] || r.type}</Tag>,
    },
    {
      title: '状态', dataIndex: 'is_read', key: 'is_read', width: 80,
      valueType: 'select', valueEnum: { false: '未读', true: '已读' },
      render: (_, r) => r.is_read ? <Tag color="default">已读</Tag> : <Badge status="processing" text="未读" />,
    },
    { title: '接收人', dataIndex: 'recipient', key: 'recipient', width: 100, search: false },
    { title: '时间', dataIndex: 'created_at', key: 'created_at', width: 170, search: false,
      render: (_, r) => r.created_at ? dayjs(r.created_at).format('YYYY-MM-DD HH:mm') : '-' },
    {
      title: '操作', key: 'action', width: 80, search: false,
      render: (_, r) => !r.is_read ? (
        <Button size="small" icon={<CheckOutlined />} onClick={async () => {
          await api.put(`/notifications/${r.id}/read`);
          message.success('已标记为已读');
          actionRef.current?.reload();
          fetchUnread();
        }}>已读</Button>
      ) : null,
    },
  ];

  const handleSend = async () => {
    try {
      const values = await form.validateFields();
      setSendLoading(true);
      await api.post('/notifications/send', values);
      message.success('通知已发送');
      setSendOpen(false); form.resetFields(); actionRef.current?.reload();
    } catch (err: any) { if (!err?.errorFields) message.error(err?.response?.data?.message || '发送失败'); }
    finally { setSendLoading(false); }
  };

  return (
    <>
      <Row gutter={16} style={{ marginBottom: 16 }}>
        <Col xs={6}>
          <Card><Statistic title="未读通知" value={unreadCount} prefix={<BellOutlined />} valueStyle={{ color: unreadCount > 0 ? '#ff4d4f' : '#52c41a' }} /></Card>
        </Col>
      </Row>

      <ProTable<NotificationItem>
        headerTitle="通知中心" actionRef={actionRef} rowKey="id" search={{ labelWidth: 'auto' }}
        toolBarRender={() => [
          <Button key="send" type="primary" icon={<SendOutlined />} onClick={() => { form.resetFields(); setSendOpen(true); }}>发送通知</Button>,
          <Button key="readAll" icon={<CheckOutlined />} onClick={async () => {
            await api.post('/notifications/read-all');
            message.success('全部已读');
            actionRef.current?.reload();
            fetchUnread();
          }}>全部已读</Button>,
        ]}
        request={async (params) => {
          try {
            const res: any = await api.get('/notifications', { params: {
              keyword: params.title || undefined,
              is_read: params.is_read !== undefined ? params.is_read : undefined,
              page: (params.current || 1) - 1,
              size: params.pageSize || 10,
            }});
            return { data: res.data?.content || [], total: res.data?.total_elements || 0, success: true };
          } catch { return { data: [], total: 0, success: false }; }
        }}
        columns={columns} pagination={{ pageSize: 10, showSizeChanger: true, showQuickJumper: true, showTotal: (total: number) => `共 ${total} 条`, pageSizeOptions: ["10","20","50","100"] }}
      />

      <Modal title="发送通知" open={sendOpen} onCancel={() => setSendOpen(false)} onOk={handleSend} confirmLoading={sendLoading} width={500} destroyOnClose>
        <Form form={form} layout="vertical">
          <Form.Item name="title" label="标题" rules={[{ required: true }]}><Input /></Form.Item>
          <Form.Item name="content" label="内容" rules={[{ required: true }]}><Input.TextArea rows={3} /></Form.Item>
          <Form.Item name="type" label="类型" initialValue="SYSTEM">
            <Select options={Object.entries(typeName).map(([k, v]) => ({ value: k, label: v }))} />
          </Form.Item>
          <Form.Item name="recipient" label="接收人"><Input placeholder="用户名，留空为全员" /></Form.Item>
        </Form>
      </Modal>
    </>
  );
};

export default NotificationCenter;
