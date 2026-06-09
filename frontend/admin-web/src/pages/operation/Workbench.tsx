import React, { useEffect, useState, useRef } from 'react';
import ProTable, { ProColumns, ActionType } from '@ant-design/pro-table';
import { Card, Row, Col, Statistic, Tag, Space, Button, message, Tabs } from 'antd';
import { ClockCircleOutlined, SyncOutlined, WarningOutlined, CheckCircleOutlined, PlusOutlined } from '@ant-design/icons';
import { useNavigate } from 'react-router-dom';
import dayjs from 'dayjs';
import api from '../../services/api';

interface BusinessOrder {
  id: number;
  business_no: string;
  customer_name: string;
  business_type: string;
  status: string;
  urgency_level: string;
  created_at: string;
}

const statusColorMap: Record<string, string> = {
  CREATED: 'default', IN_PROGRESS: 'processing', PENDING_CONFIRMATION: 'blue', ABNORMAL: 'error', COMPLETED: 'success', CANCELLED: 'default', ARCHIVED: 'default',
};
const statusNameMap: Record<string, string> = {
  CREATED: '已创建', IN_PROGRESS: '进行中', PENDING_CONFIRMATION: '待确认', ABNORMAL: '异常', COMPLETED: '已完成', CANCELLED: '已取消', ARCHIVED: '已归档',
};

const OperationWorkbench: React.FC = () => {
  const actionRef = useRef<ActionType>();
  const navigate = useNavigate();
  const [activeTab, setActiveTab] = useState('all');
  const [stats, setStats] = useState({ pending: 0, inProgress: 0, abnormal: 0, completed: 0 });

  useEffect(() => {
    (async () => {
      try {
        const res: any = await api.get('/business-orders/workbench');
        const d = res.data || {};
        setStats({
          pending: d.pending_count || 0,
          inProgress: d.in_progress_count || 0,
          abnormal: d.abnormal_count || 0,
          completed: d.completed_count || 0,
        });
      } catch { /* keep defaults */ }
    })();
  }, []);

  const columns: ProColumns<BusinessOrder>[] = [
    { title: '业务编号', dataIndex: 'business_no', key: 'business_no', width: 170, search: false },
    { title: '客户ID', dataIndex: 'customer_id', key: 'customer_id', width: 80, ellipsis: true },
    { title: '业务类型', dataIndex: 'business_type', key: 'business_type', width: 80,
      render: (_, r) => <Tag color={r.business_type === 'IMPORT' ? 'blue' : 'green'}>{r.business_type === 'IMPORT' ? '进口' : r.business_type === 'EXPORT' ? '出口' : r.business_type}</Tag> },
    { title: '产品名称', dataIndex: 'product_name', key: 'product_name', ellipsis: true, search: false },
    { title: '状态', dataIndex: 'status', key: 'status', width: 80,
      render: (_, r) => <Tag color={statusColorMap[r.status] || 'default'}>{statusNameMap[r.status] || r.status}</Tag> },
    { title: '创建时间', dataIndex: 'created_at', key: 'created_at', width: 170, search: false,
      render: (_, r) => r.created_at ? dayjs(r.created_at).format('YYYY-MM-DD HH:mm') : '-' },
    {
      title: '操作', key: 'action', width: 120, search: false,
      render: (_, r) => <Space>
        <a onClick={() => navigate(`/operation/business/${r.business_no}`)}>查看</a>
      </Space>,
    },
  ];

  const statusTabMap: Record<string, string> = {
    all: '', CREATED: 'CREATED', IN_PROGRESS: 'IN_PROGRESS', ABNORMAL: 'ABNORMAL', COMPLETED: 'COMPLETED',
  };

  return (
    <div>
      <Row gutter={[16, 16]} style={{ marginBottom: 16 }}>
        <Col xs={24} sm={12} lg={6}>
          <Card><Statistic title="待处理" value={stats.pending} prefix={<ClockCircleOutlined />} valueStyle={{ color: '#ff4d4f' }} /></Card>
        </Col>
        <Col xs={24} sm={12} lg={6}>
          <Card><Statistic title="进行中" value={stats.inProgress} prefix={<SyncOutlined spin />} valueStyle={{ color: '#1890ff' }} /></Card>
        </Col>
        <Col xs={24} sm={12} lg={6}>
          <Card><Statistic title="异常" value={stats.abnormal} prefix={<WarningOutlined />} valueStyle={{ color: '#faad14' }} /></Card>
        </Col>
        <Col xs={24} sm={12} lg={6}>
          <Card><Statistic title="已完成" value={stats.completed} prefix={<CheckCircleOutlined />} valueStyle={{ color: '#52c41a' }} /></Card>
        </Col>
      </Row>

      <Card>
        <Tabs activeKey={activeTab} onChange={key => { setActiveTab(key); actionRef.current?.reload(); }}
          items={[
            { key: 'all', label: '全部' }, { key: 'CREATED', label: '已创建' },
            { key: 'IN_PROGRESS', label: '进行中' }, { key: 'ABNORMAL', label: '异常' }, { key: 'COMPLETED', label: '已完成' },
          ]} />
        <ProTable<BusinessOrder>
          actionRef={actionRef} rowKey="id" search={false}
          toolBarRender={() => [
            <Button key="create" type="primary" icon={<PlusOutlined />} onClick={() => navigate('/operation/order-creation')}>新建业务单</Button>,
          ]}
          request={async (params) => {
            try {
              const res: any = await api.get('/business-orders', { params: {
                status: statusTabMap[activeTab] || undefined,
                page: (params.current || 1) - 1,
                size: params.pageSize || 10,
              }});
              return { data: res.data?.content || [], total: res.data?.total_elements || 0, success: true };
            } catch { return { data: [], total: 0, success: false }; }
          }}
          columns={columns} pagination={{ pageSize: 10, showSizeChanger: true, showQuickJumper: true, showTotal: (total: number) => `共 ${total} 条`, pageSizeOptions: ["10","20","50","100"] }} options={false}
        />
      </Card>
    </div>
  );
};

export default OperationWorkbench;
