import React, { useEffect, useState } from 'react';
import { Card, Row, Col, Statistic, Table, Tag } from 'antd';
import {
  FileTextOutlined,
  WarningOutlined,
  ClockCircleOutlined,
  CheckCircleOutlined,
} from '@ant-design/icons';
import type { ColumnsType } from 'antd/es/table';
import dayjs from 'dayjs';
import api from '../services/api';

interface RecentOrder {
  key: string;
  businessNo: string;
  customerId: number;
  businessType: string;
  status: string;
  currentNode: string;
  createdAt: string;
}

const statusColorMap: Record<string, string> = {
  PENDING: 'blue',
  IN_PROGRESS: 'processing',
  ANOMALY: 'error',
  COMPLETED: 'success',
};

const statusLabelMap: Record<string, string> = {
  PENDING: '待处理',
  IN_PROGRESS: '进行中',
  ANOMALY: '异常',
  COMPLETED: '已完成',
  CREATED: '已创建',
};

const typeLabelMap: Record<string, string> = {
  IMPORT: '进口',
  EXPORT: '出口',
  AGENT_PURCHASE: '代采',
  WAREHOUSE: '仓储',
  CERTIFICATE: '办证',
};

const Dashboard: React.FC = () => {
  const [stats, setStats] = useState({ todayCount: 0, anomaly: 0, pending: 0, completed: 0 });
  const [orders, setOrders] = useState<RecentOrder[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchData = async () => {
      try {
        const res: any = await api.get('/analytics/dashboard-stats');
        const d = res.data;
        setStats({
          todayCount: d.todayCount || 0,
          anomaly: d.anomaly || 0,
          pending: d.pending || 0,
          completed: d.completed || 0,
        });
        setOrders(
          (d.recentOrders || []).map((o: any, i: number) => ({
            key: String(i),
            businessNo: o.business_no,
            customerId: o.customer_id,
            businessType: o.business_type || '',
            status: o.status || '',
            currentNode: o.current_node || '',
            createdAt: o.created_at || '',
          }))
        );
      } catch (e) {
        console.error('Failed to load dashboard data', e);
      } finally {
        setLoading(false);
      }
    };
    fetchData();
  }, []);

  const columns: ColumnsType<RecentOrder> = [
    { title: '业务编号', dataIndex: 'businessNo', key: 'businessNo', width: 180 },
    {
      title: '业务类型',
      dataIndex: 'businessType',
      key: 'businessType',
      width: 80,
      render: (type: string) => (
        <Tag color={type === 'IMPORT' ? 'blue' : 'green'}>{typeLabelMap[type] || type}</Tag>
      ),
    },
    {
      title: '状态',
      dataIndex: 'status',
      key: 'status',
      width: 90,
      render: (status: string) => (
        <Tag color={statusColorMap[status] || 'default'}>{statusLabelMap[status] || status}</Tag>
      ),
    },
    { title: '当前节点', dataIndex: 'currentNode', key: 'currentNode', width: 100 },
    {
      title: '创建时间',
      dataIndex: 'createdAt',
      key: 'createdAt',
      width: 180,
      render: (val: string) => (val ? dayjs(val).format('YYYY-MM-DD HH:mm') : '-'),
    },
  ];

  return (
    <div>
      <Row gutter={[16, 16]}>
        <Col xs={24} sm={12} lg={6}>
          <Card hoverable loading={loading}>
            <Statistic
              title="今日业务单"
              value={stats.todayCount}
              prefix={<FileTextOutlined />}
              valueStyle={{ color: '#1890ff' }}
            />
          </Card>
        </Col>
        <Col xs={24} sm={12} lg={6}>
          <Card hoverable loading={loading}>
            <Statistic
              title="异常单"
              value={stats.anomaly}
              prefix={<WarningOutlined />}
              valueStyle={{ color: '#ff4d4f' }}
            />
          </Card>
        </Col>
        <Col xs={24} sm={12} lg={6}>
          <Card hoverable loading={loading}>
            <Statistic
              title="待处理"
              value={stats.pending}
              prefix={<ClockCircleOutlined />}
              valueStyle={{ color: '#faad14' }}
            />
          </Card>
        </Col>
        <Col xs={24} sm={12} lg={6}>
          <Card hoverable loading={loading}>
            <Statistic
              title="已完成"
              value={stats.completed}
              prefix={<CheckCircleOutlined />}
              valueStyle={{ color: '#52c41a' }}
            />
          </Card>
        </Col>
      </Row>

      <Card title="最近业务单" style={{ marginTop: 16 }} loading={loading}>
        <Table
          columns={columns}
          dataSource={orders}
          pagination={false}
          scroll={{ x: 900 }}
          size="middle"
        />
      </Card>
    </div>
  );
};

export default Dashboard;
