import React from 'react';
import { Card, Row, Col, Statistic, Table, Tag, Space } from 'antd';
import {
  FileTextOutlined,
  WarningOutlined,
  ClockCircleOutlined,
  CheckCircleOutlined,
} from '@ant-design/icons';
import type { ColumnsType } from 'antd/es/table';
import dayjs from 'dayjs';

interface RecentOrder {
  key: string;
  businessNo: string;
  customerName: string;
  businessType: string;
  status: string;
  currentNode: string;
  createdAt: string;
}

const mockOrders: RecentOrder[] = [
  {
    key: '1',
    businessNo: 'BO20260601001',
    customerName: '深圳锐科电子科技有限公司',
    businessType: '进口',
    status: '进行中',
    currentNode: '国际运输',
    createdAt: '2026-06-01 09:30:00',
  },
  {
    key: '2',
    businessNo: 'BO20260601002',
    customerName: '广州鑫达贸易有限公司',
    businessType: '出口',
    status: '待处理',
    currentNode: '报价阶段',
    createdAt: '2026-06-01 10:15:00',
  },
  {
    key: '3',
    businessNo: 'BO20260531001',
    customerName: '上海华仪电子有限公司',
    businessType: '进口',
    status: '异常',
    currentNode: '报关',
    createdAt: '2026-05-31 14:20:00',
  },
  {
    key: '4',
    businessNo: 'BO20260531002',
    customerName: '北京中科创新科技有限公司',
    businessType: '出口',
    status: '已完成',
    currentNode: '已完成',
    createdAt: '2026-05-31 11:00:00',
  },
  {
    key: '5',
    businessNo: 'BO20260530001',
    customerName: '东莞伟创塑胶制品有限公司',
    businessType: '进口',
    status: '进行中',
    currentNode: '仓储',
    createdAt: '2026-05-30 08:45:00',
  },
  {
    key: '6',
    businessNo: 'BO20260530002',
    customerName: '成都天马微电子有限公司',
    businessType: '进口',
    status: '进行中',
    currentNode: '国内运输',
    createdAt: '2026-05-30 09:30:00',
  },
  {
    key: '7',
    businessNo: 'BO20260529001',
    customerName: '杭州海康威视数字技术股份有限公司',
    businessType: '出口',
    status: '已完成',
    currentNode: '已完成',
    createdAt: '2026-05-29 16:00:00',
  },
  {
    key: '8',
    businessNo: 'BO20260529002',
    customerName: '武汉烽火通信科技有限公司',
    businessType: '进口',
    status: '异常',
    currentNode: '办证',
    createdAt: '2026-05-29 13:30:00',
  },
  {
    key: '9',
    businessNo: 'BO20260528001',
    customerName: '南京熊猫电子股份有限公司',
    businessType: '出口',
    status: '进行中',
    currentNode: '制作单证',
    createdAt: '2026-05-28 10:00:00',
  },
  {
    key: '10',
    businessNo: 'BO20260528002',
    customerName: '宁波舜宇光电信息有限公司',
    businessType: '进口',
    status: '待处理',
    currentNode: '客户确认',
    createdAt: '2026-05-28 14:45:00',
  },
];

const statusColorMap: Record<string, string> = {
  '待处理': 'blue',
  '进行中': 'processing',
  '异常': 'error',
  '已完成': 'success',
};

const Dashboard: React.FC = () => {
  const columns: ColumnsType<RecentOrder> = [
    {
      title: '业务编号',
      dataIndex: 'businessNo',
      key: 'businessNo',
      width: 160,
    },
    {
      title: '客户',
      dataIndex: 'customerName',
      key: 'customerName',
      ellipsis: true,
    },
    {
      title: '业务类型',
      dataIndex: 'businessType',
      key: 'businessType',
      width: 80,
      render: (type: string) => (
        <Tag color={type === '进口' ? 'blue' : 'green'}>{type}</Tag>
      ),
    },
    {
      title: '状态',
      dataIndex: 'status',
      key: 'status',
      width: 80,
      render: (status: string) => (
        <Tag color={statusColorMap[status] || 'default'}>{status}</Tag>
      ),
    },
    {
      title: '当前节点',
      dataIndex: 'currentNode',
      key: 'currentNode',
      width: 100,
    },
    {
      title: '创建时间',
      dataIndex: 'createdAt',
      key: 'createdAt',
      width: 180,
      render: (val: string) => dayjs(val).format('YYYY-MM-DD HH:mm'),
    },
  ];

  return (
    <div>
      <Row gutter={[16, 16]}>
        <Col xs={24} sm={12} lg={6}>
          <Card hoverable>
            <Statistic
              title="今日业务单"
              value={28}
              prefix={<FileTextOutlined />}
              valueStyle={{ color: '#1890ff' }}
            />
          </Card>
        </Col>
        <Col xs={24} sm={12} lg={6}>
          <Card hoverable>
            <Statistic
              title="异常单"
              value={3}
              prefix={<WarningOutlined />}
              valueStyle={{ color: '#ff4d4f' }}
            />
          </Card>
        </Col>
        <Col xs={24} sm={12} lg={6}>
          <Card hoverable>
            <Statistic
              title="待处理"
              value={12}
              prefix={<ClockCircleOutlined />}
              valueStyle={{ color: '#faad14' }}
            />
          </Card>
        </Col>
        <Col xs={24} sm={12} lg={6}>
          <Card hoverable>
            <Statistic
              title="本月完成"
              value={156}
              prefix={<CheckCircleOutlined />}
              valueStyle={{ color: '#52c41a' }}
            />
          </Card>
        </Col>
      </Row>

      <Card
        title="最近业务单"
        style={{ marginTop: 16 }}
        extra={<a href="/operation/workbench">查看全部</a>}
      >
        <Table
          columns={columns}
          dataSource={mockOrders}
          pagination={false}
          scroll={{ x: 900 }}
          size="middle"
        />
      </Card>
    </div>
  );
};

export default Dashboard;
