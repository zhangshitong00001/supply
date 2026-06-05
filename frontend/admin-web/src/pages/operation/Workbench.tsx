import React, { useState, useRef } from 'react';
import ProTable, { ProColumns, ActionType } from '@ant-design/pro-table';
import {
  Card,
  Row,
  Col,
  Statistic,
  Tag,
  Space,
  Button,
  Select,
  DatePicker,
  Input,
  message,
  Tabs,
} from 'antd';
import {
  ClockCircleOutlined,
  SyncOutlined,
  WarningOutlined,
  CheckCircleOutlined,
  SearchOutlined,
  PlusOutlined,
} from '@ant-design/icons';
import dayjs from 'dayjs';

const { RangePicker } = DatePicker;

interface BusinessOrder {
  id: number;
  businessNo: string;
  customerName: string;
  businessType: string;
  currentNode: string;
  status: string;
  operatorName: string;
  createdAt: string;
  urgencyLevel: string;
}

const mockOrders: BusinessOrder[] = [
  { id: 1, businessNo: 'BO20260601001', customerName: '深圳锐科电子科技有限公司', businessType: '进口', currentNode: '国际运输', status: '进行中', operatorName: '张操作', createdAt: '2026-06-01 09:30:00', urgencyLevel: '普通' },
  { id: 2, businessNo: 'BO20260601002', customerName: '广州鑫达贸易有限公司', businessType: '出口', currentNode: '报价阶段', status: '待处理', operatorName: '李操作', createdAt: '2026-06-01 10:15:00', urgencyLevel: '加急' },
  { id: 3, businessNo: 'BO20260531001', customerName: '上海华仪电子有限公司', businessType: '进口', currentNode: '报关', status: '异常', operatorName: '王操作', createdAt: '2026-05-31 14:20:00', urgencyLevel: '普通' },
  { id: 4, businessNo: 'BO20260531002', customerName: '北京中科创新科技有限公司', businessType: '出口', currentNode: '已完成', status: '已完成', operatorName: '赵操作', createdAt: '2026-05-31 11:00:00', urgencyLevel: '普通' },
  { id: 5, businessNo: 'BO20260530001', customerName: '东莞伟创塑胶制品有限公司', businessType: '进口', currentNode: '仓储', status: '进行中', operatorName: '张操作', createdAt: '2026-05-30 08:45:00', urgencyLevel: '普通' },
  { id: 6, businessNo: 'BO20260530002', customerName: '成都天马微电子有限公司', businessType: '进口', currentNode: '国内运输', status: '进行中', operatorName: '李操作', createdAt: '2026-05-30 09:30:00', urgencyLevel: '加急' },
  { id: 7, businessNo: 'BO20260529001', customerName: '杭州海康威视数字技术股份有限公司', businessType: '出口', currentNode: '已完成', status: '已完成', operatorName: '王操作', createdAt: '2026-05-29 16:00:00', urgencyLevel: '普通' },
  { id: 8, businessNo: 'BO20260529002', customerName: '武汉烽火通信科技有限公司', businessType: '进口', currentNode: '办证', status: '异常', operatorName: '赵操作', createdAt: '2026-05-29 13:30:00', urgencyLevel: '加急' },
  { id: 9, businessNo: 'BO20260528001', customerName: '南京熊猫电子股份有限公司', businessType: '出口', currentNode: '制作单证', status: '进行中', operatorName: '张操作', createdAt: '2026-05-28 10:00:00', urgencyLevel: '普通' },
  { id: 10, businessNo: 'BO20260528002', customerName: '宁波舜宇光电信息有限公司', businessType: '进口', currentNode: '客户确认', status: '待处理', operatorName: '李操作', createdAt: '2026-05-28 14:45:00', urgencyLevel: '普通' },
  { id: 11, businessNo: 'BO20260527001', customerName: '深圳大疆创新科技有限公司', businessType: '出口', currentNode: '订舱', status: '进行中', operatorName: '王操作', createdAt: '2026-05-27 08:30:00', urgencyLevel: '普通' },
  { id: 12, businessNo: 'BO20260527002', customerName: '华为终端有限公司', businessType: '出口', currentNode: '国际运输', status: '进行中', operatorName: '赵操作', createdAt: '2026-05-27 11:00:00', urgencyLevel: '加急' },
  { id: 13, businessNo: 'BO20260526001', customerName: '中兴通讯股份有限公司', businessType: '进口', currentNode: '报关', status: '进行中', operatorName: '张操作', createdAt: '2026-05-26 15:00:00', urgencyLevel: '普通' },
  { id: 14, businessNo: 'BO20260526002', customerName: '比亚迪股份有限公司', businessType: '进口', currentNode: '已完成', status: '已完成', operatorName: '李操作', createdAt: '2026-05-26 09:15:00', urgencyLevel: '普通' },
  { id: 15, businessNo: 'BO20260525001', customerName: '宁德时代新能源科技有限公司', businessType: '出口', currentNode: '办证', status: '进行中', operatorName: '王操作', createdAt: '2026-05-25 13:45:00', urgencyLevel: '加急' },
  { id: 16, businessNo: 'BO20260525002', customerName: '美的集团股份有限公司', businessType: '进口', currentNode: '仓储', status: '待处理', operatorName: '赵操作', createdAt: '2026-05-25 10:30:00', urgencyLevel: '普通' },
];

const statusColorMap: Record<string, string> = {
  '待处理': 'blue',
  '进行中': 'processing',
  '异常': 'error',
  '已完成': 'success',
};

const OperationWorkbench: React.FC = () => {
  const actionRef = useRef<ActionType>();
  const [activeTab, setActiveTab] = useState<string>('all');
  const [statusFilter, setStatusFilter] = useState<string | undefined>(undefined);

  const columns: ProColumns<BusinessOrder>[] = [
    {
      title: '业务编号',
      dataIndex: 'businessNo',
      key: 'businessNo',
      width: 160,
      search: false,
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
      render: (_, record) => (
        <Tag color={record.businessType === '进口' ? 'blue' : 'green'}>{record.businessType}</Tag>
      ),
    },
    {
      title: '当前节点',
      dataIndex: 'currentNode',
      key: 'currentNode',
      width: 100,
      search: false,
    },
    {
      title: '状态',
      dataIndex: 'status',
      key: 'status',
      width: 80,
      render: (_, record) => (
        <Tag color={statusColorMap[record.status] || 'default'}>{record.status}</Tag>
      ),
    },
    {
      title: '操作员',
      dataIndex: 'operatorName',
      key: 'operatorName',
      width: 90,
      search: false,
    },
    {
      title: '紧急程度',
      dataIndex: 'urgencyLevel',
      key: 'urgencyLevel',
      width: 80,
      search: false,
      render: (_, record) => (
        <Tag color={record.urgencyLevel === '加急' ? 'red' : 'default'}>{record.urgencyLevel}</Tag>
      ),
    },
    {
      title: '创建时间',
      dataIndex: 'createdAt',
      key: 'createdAt',
      width: 170,
      search: false,
      render: (_, record) => dayjs(record.createdAt).format('YYYY-MM-DD HH:mm'),
    },
    {
      title: '操作',
      key: 'action',
      width: 120,
      search: false,
      render: (_, record) => (
        <Space>
          <a onClick={() => message.info(`处理业务单 ${record.businessNo}`)}>
            处理
          </a>
          <a
            onClick={() =>
              (window.location.href = `/operation/business/${record.businessNo}`)
            }
          >
            查看
          </a>
        </Space>
      ),
    },
  ];

  const tabItems = [
    { key: 'all', label: '全部' },
    { key: '待处理', label: '待处理' },
    { key: '进行中', label: '进行中' },
    { key: '异常', label: '异常' },
    { key: '已完成', label: '已完成' },
  ];

  return (
    <div>
      <Row gutter={[16, 16]} style={{ marginBottom: 16 }}>
        <Col xs={24} sm={12} lg={6}>
          <Card>
            <Statistic
              title="待处理"
              value={4}
              prefix={<ClockCircleOutlined />}
              valueStyle={{ color: '#ff4d4f' }}
            />
          </Card>
        </Col>
        <Col xs={24} sm={12} lg={6}>
          <Card>
            <Statistic
              title="进行中"
              value={8}
              prefix={<SyncOutlined spin />}
              valueStyle={{ color: '#1890ff' }}
            />
          </Card>
        </Col>
        <Col xs={24} sm={12} lg={6}>
          <Card>
            <Statistic
              title="异常"
              value={2}
              prefix={<WarningOutlined />}
              valueStyle={{ color: '#faad14' }}
            />
          </Card>
        </Col>
        <Col xs={24} sm={12} lg={6}>
          <Card>
            <Statistic
              title="已完成"
              value={3}
              prefix={<CheckCircleOutlined />}
              valueStyle={{ color: '#52c41a' }}
            />
          </Card>
        </Col>
      </Row>

      <Card>
        <Tabs
          activeKey={activeTab}
          onChange={(key) => {
            setActiveTab(key);
            actionRef.current?.reload();
          }}
          items={tabItems}
        />

        <ProTable<BusinessOrder>
          actionRef={actionRef}
          rowKey="id"
          search={false}
          toolBarRender={() => [
            <Select
              key="status"
              placeholder="状态筛选"
              allowClear
              style={{ width: 120 }}
              value={statusFilter}
              onChange={(val) => {
                setStatusFilter(val);
                actionRef.current?.reload();
              }}
              options={[
                { value: '待处理', label: '待处理' },
                { value: '进行中', label: '进行中' },
                { value: '异常', label: '异常' },
                { value: '已完成', label: '已完成' },
              ]}
            />,
            <RangePicker key="date" placeholder={['开始日期', '结束日期']} />,
            <Input
              key="search"
              placeholder="搜索业务编号/客户"
              prefix={<SearchOutlined />}
              style={{ width: 220 }}
            />,
            <Button key="create" type="primary" icon={<PlusOutlined />} onClick={() => window.location.href = '/operation/order-creation'}>
              新建业务单
            </Button>,
          ]}
          request={async (params) => {
            let data = [...mockOrders];
            if (activeTab !== 'all') {
              data = data.filter((item) => item.status === activeTab);
            }
            if (statusFilter) {
              data = data.filter((item) => item.status === statusFilter);
            }
            const page = (params.current || 1) - 1;
            const pageSize = params.pageSize || 10;
            return {
              data: data.slice(page * pageSize, (page + 1) * pageSize),
              total: data.length,
              success: true,
            };
          }}
          columns={columns}
          pagination={{ pageSize: 10 }}
          options={false}
        />
      </Card>
    </div>
  );
};

export default OperationWorkbench;
