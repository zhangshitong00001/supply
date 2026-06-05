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
  message,
  Row,
  Col,
  Statistic,
} from 'antd';
import { PlusOutlined, SearchOutlined, CopyOutlined } from '@ant-design/icons';
import { Link } from 'react-router-dom';
import dayjs from 'dayjs';

const { Option } = Select;

interface AccountsPayableItem {
  id: number;
  apNo: string;
  businessNo: string;
  supplierName: string;
  feeType: string;
  amount: number;
  contractPrice: number;
  status: string;
  createdAt: string;
}

const statusConfig: Record<string, { color: string; text: string }> = {
  PENDING: { color: 'default', text: '待录入' },
  REVIEWING: { color: 'processing', text: '待审核' },
  APPROVED: { color: 'cyan', text: '审核完成' },
  PAID: { color: 'success', text: '已付款' },
  CLOSED: { color: 'default', text: '已完结' },
};

const mockData: AccountsPayableItem[] = [
  {
    id: 1,
    apNo: 'AP202406010001',
    businessNo: 'CL2024060100001IM',
    supplierName: '韩国三星物流株式会社',
    feeType: '国际运费',
    amount: 2850,
    contractPrice: 3000,
    status: 'APPROVED',
    createdAt: '2024-06-01 10:30:00',
  },
  {
    id: 2,
    apNo: 'AP202406010002',
    businessNo: 'CL2024060100002EX',
    supplierName: '深圳外轮代理有限公司',
    feeType: '代理费',
    amount: 1500,
    contractPrice: 1500,
    status: 'PAID',
    createdAt: '2024-06-01 11:00:00',
  },
  {
    id: 3,
    apNo: 'AP202405310003',
    businessNo: 'CL2024053100003IM',
    supplierName: '广州集运供应链有限公司',
    feeType: '仓储费',
    amount: 4200,
    contractPrice: 4500,
    status: 'REVIEWING',
    createdAt: '2024-05-31 14:20:00',
  },
  {
    id: 4,
    apNo: 'AP202405310004',
    businessNo: 'CL2024053100004EX',
    supplierName: '中国外运股份有限公司',
    feeType: '报关费',
    amount: 1800,
    contractPrice: 2000,
    status: 'PAID',
    createdAt: '2024-05-31 09:00:00',
  },
  {
    id: 5,
    apNo: 'AP202405300005',
    businessNo: 'CL2024053000005IM',
    supplierName: '广州海程邦达物流有限公司',
    feeType: '运输费',
    amount: 3200,
    contractPrice: 3500,
    status: 'CLOSED',
    createdAt: '2024-05-30 08:45:00',
  },
  {
    id: 6,
    apNo: 'AP202405300006',
    businessNo: 'CL2024053000006IM',
    supplierName: '深圳顺丰速运有限公司',
    feeType: '国内运费',
    amount: 850,
    contractPrice: 900,
    status: 'PAID',
    createdAt: '2024-05-30 09:30:00',
  },
  {
    id: 7,
    apNo: 'AP202405290007',
    businessNo: 'CL2024052900007EX',
    supplierName: '马士基航运有限公司',
    feeType: '国际运费',
    amount: 12500,
    contractPrice: 13000,
    status: 'APPROVED',
    createdAt: '2024-05-29 16:00:00',
  },
  {
    id: 8,
    apNo: 'AP202405290008',
    businessNo: 'CL2024052900008IM',
    supplierName: '武汉报关行',
    feeType: '报关服务费',
    amount: 2500,
    contractPrice: 2500,
    status: 'PENDING',
    createdAt: '2024-05-29 13:30:00',
  },
  {
    id: 9,
    apNo: 'AP202405280009',
    businessNo: 'CL2024052800009EX',
    supplierName: '德迅物流有限公司',
    feeType: '国际运费',
    amount: 8900,
    contractPrice: 9200,
    status: 'PAID',
    createdAt: '2024-05-28 10:00:00',
  },
  {
    id: 10,
    apNo: 'AP202405280010',
    businessNo: 'CL2024052800010IM',
    supplierName: '宁波港国际物流有限公司',
    feeType: '港杂费',
    amount: 1200,
    contractPrice: 1200,
    status: 'REVIEWING',
    createdAt: '2024-05-28 14:45:00',
  },
];

const feeTypeOptions = ['国际运费', '代理费', '仓储费', '报关费', '运输费', '国内运费', '报关服务费', '港杂费', '办证费'];

const AccountsPayable: React.FC = () => {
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
      if (searchText && !item.businessNo.includes(searchText) && !item.apNo.includes(searchText)) {
        return false;
      }
      return true;
    });
  };

  const handleCopyToReceivable = (record: AccountsPayableItem) => {
    message.success(`已将 ${record.apNo} 复制到应收账款 (模拟)`);
  };

  const handleCreate = () => {
    form.validateFields().then((values) => {
      const newItem: AccountsPayableItem = {
        id: Date.now(),
        apNo: `AP${dayjs().format('YYYYMMDD')}${String(data.length + 1).padStart(3, '0')}`,
        businessNo: values.businessNo,
        supplierName: values.supplierName,
        feeType: values.feeType,
        amount: values.amount,
        contractPrice: values.contractPrice || values.amount,
        status: 'PENDING',
        createdAt: dayjs().format('YYYY-MM-DD HH:mm:ss'),
      };
      setData((prev) => [newItem, ...prev]);
      message.success('应付账款创建成功');
      setModalOpen(false);
      form.resetFields();
    });
  };

  const formatCurrency = (val: number) =>
    `¥${val.toLocaleString('zh-CN', { minimumFractionDigits: 2, maximumFractionDigits: 2 })}`;

  const columns = [
    {
      title: '应付编号',
      dataIndex: 'apNo',
      key: 'apNo',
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
      title: '供应商',
      dataIndex: 'supplierName',
      key: 'supplierName',
      ellipsis: true,
    },
    {
      title: '费用类型',
      dataIndex: 'feeType',
      key: 'feeType',
      width: 110,
      render: (val: string) => <Tag color="orange">{val}</Tag>,
    },
    {
      title: '应付金额',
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
      render: (val: number) => formatCurrency(val),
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
      width: 160,
      render: (_: any, record: AccountsPayableItem) => (
        <Button
          size="small"
          type="primary"
          ghost
          icon={<CopyOutlined />}
          onClick={() => handleCopyToReceivable(record)}
        >
          一键复制到应收
        </Button>
      ),
    },
  ];

  const statusTabs = ['全部', '待录入', '待审核', '审核完成', '已付款', '已完结'];

  const filteredData = filterData();
  const totalAmount = filteredData.reduce((sum, item) => sum + item.amount, 0);

  return (
    <div>
      <Row gutter={[16, 16]} style={{ marginBottom: 16 }}>
        <Col span={6}>
          <Card>
            <Statistic
              title="应付总额"
              value={totalAmount}
              precision={2}
              prefix="¥"
              valueStyle={{ color: '#3f8600' }}
            />
          </Card>
        </Col>
        <Col span={6}>
          <Card>
            <Statistic
              title="应付笔数"
              value={filteredData.length}
              suffix="笔"
            />
          </Card>
        </Col>
      </Row>

      <Card
        title="应付账款"
        extra={
          <Button
            type="primary"
            icon={<PlusOutlined />}
            onClick={() => setModalOpen(true)}
          >
            新建应付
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
            placeholder="搜索业务编号 / 应付编号"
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
          scroll={{ x: 1200 }}
          size="middle"
        />
      </Card>

      <Modal
        title="新建应付账款"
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
            name="supplierName"
            label="供应商名称"
            rules={[{ required: true, message: '请输入供应商名称' }]}
          >
            <Input placeholder="请输入供应商名称" />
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
            label="应付金额"
            rules={[{ required: true, message: '请输入应付金额' }]}
          >
            <InputNumber
              placeholder="金额"
              style={{ width: '100%' }}
              min={0}
              precision={2}
              prefix="¥"
            />
          </Form.Item>
          <Form.Item name="contractPrice" label="合同价格">
            <InputNumber
              placeholder="合同价格"
              style={{ width: '100%' }}
              min={0}
              precision={2}
              prefix="¥"
            />
          </Form.Item>
        </Form>
      </Modal>
    </div>
  );
};

export default AccountsPayable;
