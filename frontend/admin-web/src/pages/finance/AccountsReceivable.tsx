import React, { useState } from 'react';
import {
  Card,
  Table,
  Tag,
  Button,
  Space,
  Input,
  Select,
  Modal,
  Form,
  InputNumber,
  DatePicker,
  message,
  Row,
  Col,
  Statistic,
  Dropdown,
} from 'antd';
import {
  PlusOutlined,
  SearchOutlined,
  ArrowUpOutlined,
  ArrowDownOutlined,
} from '@ant-design/icons';
import { Link } from 'react-router-dom';
import dayjs from 'dayjs';

const { Option } = Select;

interface AccountsReceivableItem {
  id: number;
  arNo: string;
  businessNo: string;
  customerName: string;
  feeType: string;
  amount: number;
  contractPrice: number;
  quotationPrice: number;
  status: string;
  createdAt: string;
}

const statusConfig: Record<string, { color: string; text: string }> = {
  PENDING: { color: 'default', text: '待录入' },
  REVIEWING: { color: 'processing', text: '待审核' },
  APPROVED: { color: 'cyan', text: '审核完成' },
  INVOICED: { color: 'blue', text: '已开票' },
  RECEIVED: { color: 'orange', text: '已收款' },
  CLOSED: { color: 'success', text: '已完结' },
};

const mockData: AccountsReceivableItem[] = [
  {
    id: 1,
    arNo: 'AR202406010001',
    businessNo: 'CL2024060100001IM',
    customerName: '深圳市ABC科技有限公司',
    feeType: '服务费',
    amount: 45000,
    contractPrice: 48000,
    quotationPrice: 50000,
    status: 'REVIEWING',
    createdAt: '2024-06-01 10:30:00',
  },
  {
    id: 2,
    arNo: 'AR202406010002',
    businessNo: 'CL2024060100002EX',
    customerName: '广州鑫达贸易有限公司',
    feeType: '报关费',
    amount: 3500,
    contractPrice: 4000,
    quotationPrice: 3800,
    status: 'APPROVED',
    createdAt: '2024-06-01 11:00:00',
  },
  {
    id: 3,
    arNo: 'AR202405310003',
    businessNo: 'CL2024053100003IM',
    customerName: '上海华仪电子有限公司',
    feeType: '运输费',
    amount: 28000,
    contractPrice: 30000,
    quotationPrice: 32000,
    status: 'INVOICED',
    createdAt: '2024-05-31 14:20:00',
  },
  {
    id: 4,
    arNo: 'AR202405310004',
    businessNo: 'CL2024053100004EX',
    customerName: '北京中科创新科技有限公司',
    feeType: '代理费',
    amount: 15000,
    contractPrice: 15000,
    quotationPrice: 15000,
    status: 'RECEIVED',
    createdAt: '2024-05-31 09:00:00',
  },
  {
    id: 5,
    arNo: 'AR202405300005',
    businessNo: 'CL2024053000005IM',
    customerName: '东莞伟创塑胶制品有限公司',
    feeType: '仓储费',
    amount: 8000,
    contractPrice: 9000,
    quotationPrice: 8500,
    status: 'CLOSED',
    createdAt: '2024-05-30 08:45:00',
  },
  {
    id: 6,
    arNo: 'AR202405300006',
    businessNo: 'CL2024053000006IM',
    customerName: '成都天马微电子有限公司',
    feeType: '国际运费',
    amount: 22000,
    contractPrice: 25000,
    quotationPrice: 26000,
    status: 'RECEIVED',
    createdAt: '2024-05-30 09:30:00',
  },
  {
    id: 7,
    arNo: 'AR202405290007',
    businessNo: 'CL2024052900007EX',
    customerName: '杭州海康威视数字技术股份有限公司',
    feeType: '服务费',
    amount: 120000,
    contractPrice: 115000,
    quotationPrice: 110000,
    status: 'CLOSED',
    createdAt: '2024-05-29 16:00:00',
  },
  {
    id: 8,
    arNo: 'AR202405290008',
    businessNo: 'CL2024052900008IM',
    customerName: '武汉烽火通信科技有限公司',
    feeType: '办证费',
    amount: 4500,
    contractPrice: 5000,
    quotationPrice: 5500,
    status: 'REVIEWING',
    createdAt: '2024-05-29 13:30:00',
  },
  {
    id: 9,
    arNo: 'AR202405280009',
    businessNo: 'CL2024052800009EX',
    customerName: '南京熊猫电子股份有限公司',
    feeType: '运输费',
    amount: 18000,
    contractPrice: 20000,
    quotationPrice: 19000,
    status: 'APPROVED',
    createdAt: '2024-05-28 10:00:00',
  },
  {
    id: 10,
    arNo: 'AR202405280010',
    businessNo: 'CL2024052800010IM',
    customerName: '宁波舜宇光电信息有限公司',
    feeType: '服务费',
    amount: 32000,
    contractPrice: 32000,
    quotationPrice: 34000,
    status: 'PENDING',
    createdAt: '2024-05-28 14:45:00',
  },
  {
    id: 11,
    arNo: 'AR202405270011',
    businessNo: 'CL2024052700011EX',
    customerName: '厦门建发股份有限公司',
    feeType: '报关费',
    amount: 2500,
    contractPrice: 3000,
    quotationPrice: 2800,
    status: 'INVOICED',
    createdAt: '2024-05-27 08:30:00',
  },
  {
    id: 12,
    arNo: 'AR202405270012',
    businessNo: 'CL2024052700012IM',
    customerName: '重庆长安汽车股份有限公司',
    feeType: '代理费',
    amount: 55000,
    contractPrice: 60000,
    quotationPrice: 58000,
    status: 'RECEIVED',
    createdAt: '2024-05-27 11:15:00',
  },
];

const statusTransitions: Record<string, string[]> = {
  PENDING: ['REVIEWING'],
  REVIEWING: ['APPROVED', 'PENDING'],
  APPROVED: ['INVOICED', 'REVIEWING'],
  INVOICED: ['RECEIVED', 'APPROVED'],
  RECEIVED: ['CLOSED', 'INVOICED'],
  CLOSED: [],
};

const feeTypeOptions = ['服务费', '报关费', '运输费', '代理费', '仓储费', '国际运费', '办证费', '加工费', '配送费'];

const AccountsReceivable: React.FC = () => {
  const [statusFilter, setStatusFilter] = useState<string>('全部');
  const [searchText, setSearchText] = useState('');
  const [modalOpen, setModalOpen] = useState(false);
  const [form] = Form.useForm();
  const [data, setData] = useState(mockData);

  const filterData = () => {
    return data.filter((item) => {
      if (statusFilter !== '全部') {
        const statusText = statusConfig[item.status]?.text;
        if (statusText !== statusFilter) return false;
      }
      if (searchText && !item.businessNo.includes(searchText) && !item.arNo.includes(searchText)) {
        return false;
      }
      return true;
    });
  };

  const handleStatusChange = (id: number, newStatus: string) => {
    setData((prev) =>
      prev.map((item) => (item.id === id ? { ...item, status: newStatus } : item)),
    );
    const statusText = statusConfig[newStatus]?.text || newStatus;
    message.success(`状态已变更为：${statusText}`);
  };

  const handleCreate = () => {
    form.validateFields().then((values) => {
      const newItem: AccountsReceivableItem = {
        id: Date.now(),
        arNo: `AR${dayjs().format('YYYYMMDD')}${String(data.length + 1).padStart(3, '0')}`,
        businessNo: values.businessNo,
        customerName: values.customerName,
        feeType: values.feeType,
        amount: values.amount,
        contractPrice: values.contractPrice || values.amount,
        quotationPrice: values.quotationPrice || values.amount,
        status: 'PENDING',
        createdAt: dayjs().format('YYYY-MM-DD HH:mm:ss'),
      };
      setData((prev) => [newItem, ...prev]);
      message.success('应收款创建成功');
      setModalOpen(false);
      form.resetFields();
    });
  };

  const formatCurrency = (val: number) =>
    `¥${val.toLocaleString('zh-CN', { minimumFractionDigits: 2, maximumFractionDigits: 2 })}`;

  const columns = [
    {
      title: '应收编号',
      dataIndex: 'arNo',
      key: 'arNo',
      width: 160,
    },
    {
      title: '业务编号',
      dataIndex: 'businessNo',
      key: 'businessNo',
      width: 200,
      render: (val: string) => <Link to={`/operation/business/${val}`}>{val}</Link>,
    },
    {
      title: '客户名称',
      dataIndex: 'customerName',
      key: 'customerName',
      ellipsis: true,
    },
    {
      title: '费用类型',
      dataIndex: 'feeType',
      key: 'feeType',
      width: 100,
      render: (val: string) => <Tag color="blue">{val}</Tag>,
    },
    {
      title: '应收金额',
      dataIndex: 'amount',
      key: 'amount',
      width: 130,
      render: (val: number) => (
        <span style={{ fontWeight: 600 }}>{formatCurrency(val)}</span>
      ),
    },
    {
      title: '合同价',
      dataIndex: 'contractPrice',
      key: 'contractPrice',
      width: 110,
      render: (val: number, record: AccountsReceivableItem) => {
        const diff = record.amount - val;
        return (
          <Space size={4}>
            <span>{formatCurrency(val)}</span>
            {diff !== 0 && (
              <span style={{ color: diff > 0 ? '#cf1322' : '#3f8600' }}>
                {diff > 0 ? <ArrowUpOutlined /> : <ArrowDownOutlined />}
              </span>
            )}
          </Space>
        );
      },
    },
    {
      title: '报价价',
      dataIndex: 'quotationPrice',
      key: 'quotationPrice',
      width: 110,
      render: (val: number, record: AccountsReceivableItem) => {
        const diff = record.amount - val;
        return (
          <Space size={4}>
            <span>{formatCurrency(val)}</span>
            {diff !== 0 && (
              <span style={{ color: diff > 0 ? '#cf1322' : '#3f8600' }}>
                {diff > 0 ? <ArrowUpOutlined /> : <ArrowDownOutlined />}
              </span>
            )}
          </Space>
        );
      },
    },
    {
      title: '状态',
      dataIndex: 'status',
      key: 'status',
      width: 100,
      render: (status: string) => {
        const config = statusConfig[status] || { color: 'default', text: status };
        return <Tag color={config.color}>{config.text}</Tag>;
      },
    },
    {
      title: '创建时间',
      dataIndex: 'createdAt',
      key: 'createdAt',
      width: 170,
      render: (val: string) => dayjs(val).format('YYYY-MM-DD HH:mm'),
    },
    {
      title: '操作',
      key: 'action',
      width: 140,
      render: (_: any, record: AccountsReceivableItem) => {
        const availableStatuses = statusTransitions[record.status] || [];
        if (availableStatuses.length === 0) return <span>-</span>;
        const menuItems = availableStatuses.map((s) => ({
          key: s,
          label: statusConfig[s]?.text || s,
        }));
        return (
          <Dropdown
            menu={{
              items: menuItems,
              onClick: ({ key }) => handleStatusChange(record.id, key),
            }}
          >
            <Button size="small">状态流转</Button>
          </Dropdown>
        );
      },
    },
  ];

  const statusTabs = ['全部', '待录入', '待审核', '审核完成', '已开票', '已收款', '已完结'];

  // Stats
  const filteredData = filterData();
  const totalAmount = filteredData.reduce((sum, item) => sum + item.amount, 0);

  return (
    <div>
      <Row gutter={[16, 16]} style={{ marginBottom: 16 }}>
        <Col span={6}>
          <Card>
            <Statistic
              title="应收总额"
              value={totalAmount}
              precision={2}
              prefix="¥"
              valueStyle={{ color: '#cf1322' }}
            />
          </Card>
        </Col>
        <Col span={6}>
          <Card>
            <Statistic
              title="应收笔数"
              value={filteredData.length}
              suffix="笔"
            />
          </Card>
        </Col>
      </Row>

      <Card
        title="应收账款"
        extra={
          <Button
            type="primary"
            icon={<PlusOutlined />}
            onClick={() => setModalOpen(true)}
          >
            新建应收
          </Button>
        }
      >
        <Space style={{ marginBottom: 16 }} wrap>
          {statusTabs.map((tab) => (
            <Button
              key={tab}
              type={statusFilter === tab ? 'primary' : 'default'}
              size="small"
              onClick={() => setStatusFilter(tab)}
            >
              {tab}
            </Button>
          ))}
        </Space>

        <div style={{ marginBottom: 16 }}>
          <Input
            placeholder="搜索业务编号 / 应收编号"
            prefix={<SearchOutlined />}
            value={searchText}
            onChange={(e) => setSearchText(e.target.value)}
            allowClear
            style={{ width: 320 }}
          />
        </div>

        <Table
          columns={columns}
          dataSource={filteredData}
          rowKey="id"
          pagination={{
            pageSize: 10,
            showSizeChanger: true,
            showTotal: (total) => `共 ${total} 条`,
          }}
          scroll={{ x: 1300 }}
          size="middle"
          rowClassName={(record: AccountsReceivableItem) => {
            if (record.amount < record.quotationPrice) return 'row-warning-red';
            if (record.amount < record.contractPrice) return 'row-warning-yellow';
            return '';
          }}
        />
      </Card>

      <Modal
        title="新建应收账款"
        open={modalOpen}
        onCancel={() => setModalOpen(false)}
        onOk={handleCreate}
        width={520}
        destroyOnClose
      >
        <Form form={form} layout="vertical">
          <Form.Item
            name="businessNo"
            label="关联业务单号"
            rules={[{ required: true, message: '请输入业务单号' }]}
          >
            <Input placeholder="请输入业务单号" />
          </Form.Item>
          <Form.Item
            name="customerName"
            label="客户名称"
            rules={[{ required: true, message: '请输入客户名称' }]}
          >
            <Input placeholder="请输入客户名称" />
          </Form.Item>
          <Form.Item
            name="feeType"
            label="费用类型"
            rules={[{ required: true, message: '请选择费用类型' }]}
          >
            <Select placeholder="选择费用类型">
              {feeTypeOptions.map((opt) => (
                <Option key={opt} value={opt}>
                  {opt}
                </Option>
              ))}
            </Select>
          </Form.Item>
          <Form.Item
            name="amount"
            label="应收金额"
            rules={[{ required: true, message: '请输入应收金额' }]}
          >
            <InputNumber
              placeholder="金额"
              style={{ width: '100%' }}
              min={0}
              precision={2}
              prefix="¥"
            />
          </Form.Item>
          <Row gutter={16}>
            <Col span={12}>
              <Form.Item name="contractPrice" label="合同价格">
                <InputNumber
                  placeholder="合同价格"
                  style={{ width: '100%' }}
                  min={0}
                  precision={2}
                  prefix="¥"
                />
              </Form.Item>
            </Col>
            <Col span={12}>
              <Form.Item name="quotationPrice" label="报价价格">
                <InputNumber
                  placeholder="报价价格"
                  style={{ width: '100%' }}
                  min={0}
                  precision={2}
                  prefix="¥"
                />
              </Form.Item>
            </Col>
          </Row>
        </Form>
      </Modal>
    </div>
  );
};

export default AccountsReceivable;
