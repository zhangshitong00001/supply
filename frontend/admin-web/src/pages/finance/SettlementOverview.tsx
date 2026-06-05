import React, { useState } from 'react';
import {
  Card,
  Row,
  Col,
  Statistic,
  Table,
  Input,
  Button,
  Tag,
  Space,
  Typography,
} from 'antd';
import {
  SearchOutlined,
  ArrowUpOutlined,
  ArrowDownOutlined,
} from '@ant-design/icons';

const { Title, Text } = Typography;

interface ArItem {
  key: string;
  arNo: string;
  feeType: string;
  amount: number;
  contractPrice: number;
  status: string;
  dueDate: string;
}

interface ApItem {
  key: string;
  apNo: string;
  feeType: string;
  amount: number;
  contractPrice: number;
  status: string;
  dueDate: string;
}

interface SettlementData {
  businessNo: string;
  customerName: string;
  totalAR: number;
  totalAP: number;
  balance: number;
  arList: ArItem[];
  apList: ApItem[];
}

const mockSettlement: SettlementData = {
  businessNo: 'CL2024060100001IM',
  customerName: '深圳市ABC科技有限公司',
  totalAR: 168000.0,
  totalAP: 145000.0,
  balance: 23000.0,
  arList: [
    {
      key: '1',
      arNo: 'AR202406010001',
      feeType: '服务费',
      amount: 45000.0,
      contractPrice: 48000.0,
      status: '已收款',
      dueDate: '2024-06-15',
    },
    {
      key: '2',
      arNo: 'AR202406010002',
      feeType: '报关费',
      amount: 3500.0,
      contractPrice: 4000.0,
      status: '待收款',
      dueDate: '2024-06-20',
    },
    {
      key: '3',
      arNo: 'AR202406010003',
      feeType: '运输费',
      amount: 28000.0,
      contractPrice: 30000.0,
      status: '已开票',
      dueDate: '2024-06-25',
    },
    {
      key: '4',
      arNo: 'AR202406010004',
      feeType: '代理费',
      amount: 15000.0,
      contractPrice: 15000.0,
      status: '已收款',
      dueDate: '2024-06-10',
    },
    {
      key: '5',
      arNo: 'AR202406010005',
      feeType: '仓储费',
      amount: 8000.0,
      contractPrice: 9000.0,
      status: '待审核',
      dueDate: '2024-06-30',
    },
  ],
  apList: [
    {
      key: '1',
      apNo: 'AP202406010001',
      feeType: '国际运费',
      amount: 2850.0,
      contractPrice: 3000.0,
      status: '已付款',
      dueDate: '2024-06-05',
    },
    {
      key: '2',
      apNo: 'AP202406010002',
      feeType: '关税',
      amount: 19760.0,
      contractPrice: 19760.0,
      status: '已付款',
      dueDate: '2024-06-05',
    },
    {
      key: '3',
      apNo: 'AP202406010003',
      feeType: '国内运费',
      amount: 1800.0,
      contractPrice: 2000.0,
      status: '待付款',
      dueDate: '2024-06-12',
    },
    {
      key: '4',
      apNo: 'AP202406010004',
      feeType: '港口操作费',
      amount: 3200.0,
      contractPrice: 3500.0,
      status: '已付款',
      dueDate: '2024-06-03',
    },
  ],
};

const arColumns = [
  { title: '应收编号', dataIndex: 'arNo', key: 'arNo', width: 160 },
  { title: '费用类型', dataIndex: 'feeType', key: 'feeType', width: 100 },
  {
    title: '金额',
    dataIndex: 'amount',
    key: 'amount',
    width: 120,
    render: (v: number) =>
      `¥${v.toLocaleString('zh-CN', { minimumFractionDigits: 2 })}`,
  },
  {
    title: '合同价',
    dataIndex: 'contractPrice',
    key: 'contractPrice',
    width: 120,
    render: (v: number) =>
      `¥${v.toLocaleString('zh-CN', { minimumFractionDigits: 2 })}`,
  },
  {
    title: '状态',
    dataIndex: 'status',
    key: 'status',
    width: 90,
    render: (s: string) => {
      const colorMap: Record<string, string> = {
        '已收款': 'success',
        '待收款': 'orange',
        '已开票': 'blue',
        '待审核': 'processing',
      };
      return <Tag color={colorMap[s] || 'default'}>{s}</Tag>;
    },
  },
  { title: '到期日', dataIndex: 'dueDate', key: 'dueDate', width: 100 },
];

const apColumns = [
  { title: '应付编号', dataIndex: 'apNo', key: 'apNo', width: 160 },
  { title: '费用类型', dataIndex: 'feeType', key: 'feeType', width: 100 },
  {
    title: '金额',
    dataIndex: 'amount',
    key: 'amount',
    width: 120,
    render: (v: number) =>
      `¥${v.toLocaleString('zh-CN', { minimumFractionDigits: 2 })}`,
  },
  {
    title: '合同价',
    dataIndex: 'contractPrice',
    key: 'contractPrice',
    width: 120,
    render: (v: number) =>
      `¥${v.toLocaleString('zh-CN', { minimumFractionDigits: 2 })}`,
  },
  {
    title: '状态',
    dataIndex: 'status',
    key: 'status',
    width: 90,
    render: (s: string) => {
      const colorMap: Record<string, string> = {
        '已付款': 'success',
        '待付款': 'orange',
      };
      return <Tag color={colorMap[s] || 'default'}>{s}</Tag>;
    },
  },
  { title: '到期日', dataIndex: 'dueDate', key: 'dueDate', width: 100 },
];

const SettlementOverview: React.FC = () => {
  const [searchNo, setSearchNo] = useState('');
  const [showResult, setShowResult] = useState(false);
  const [settlement, setSettlement] = useState<SettlementData | null>(null);

  const handleSearch = () => {
    if (!searchNo.trim()) return;
    // For demo, always show mock data for the default business
    if (searchNo === mockSettlement.businessNo || searchNo === '1' || true) {
      setSettlement(mockSettlement);
      setShowResult(true);
    }
  };

  return (
    <div>
      <Card style={{ marginBottom: 16 }}>
        <Title level={5} style={{ marginBottom: 16 }}>
          结算总览查询
        </Title>
        <Space>
          <Input
            placeholder="请输入业务编号 (如 CL2024060100001IM)"
            prefix={<SearchOutlined />}
            value={searchNo}
            onChange={(e) => setSearchNo(e.target.value)}
            onPressEnter={handleSearch}
            style={{ width: 400 }}
            allowClear
          />
          <Button type="primary" onClick={handleSearch}>
            查询
          </Button>
        </Space>
      </Card>

      {showResult && settlement && (
        <>
          {/* Summary Cards */}
          <Row gutter={[16, 16]} style={{ marginBottom: 16 }}>
            <Col xs={24} sm={8}>
              <Card>
                <Statistic
                  title="应收账款总计"
                  value={settlement.totalAR}
                  precision={2}
                  prefix="¥"
                  valueStyle={{ color: '#cf1322' }}
                />
              </Card>
            </Col>
            <Col xs={24} sm={8}>
              <Card>
                <Statistic
                  title="应付账款总计"
                  value={settlement.totalAP}
                  precision={2}
                  prefix="¥"
                  valueStyle={{ color: '#3f8600' }}
                />
              </Card>
            </Col>
            <Col xs={24} sm={8}>
              <Card>
                <Statistic
                  title="余额"
                  value={settlement.balance}
                  precision={2}
                  prefix="¥"
                  valueStyle={{
                    color: settlement.balance >= 0 ? '#3f8600' : '#cf1322',
                  }}
                  suffix={
                    settlement.balance >= 0 ? (
                      <ArrowUpOutlined />
                    ) : (
                      <ArrowDownOutlined />
                    )
                  }
                />
                <div style={{ marginTop: 4 }}>
                  <Text type="secondary" style={{ fontSize: 12 }}>
                    业务编号：{settlement.businessNo}
                  </Text>
                  <br />
                  <Text type="secondary" style={{ fontSize: 12 }}>
                    客户：{settlement.customerName}
                  </Text>
                </div>
              </Card>
            </Col>
          </Row>

          {/* Dual Tables */}
          <Row gutter={16}>
            <Col xs={24} lg={12}>
              <Card title="应收明细" style={{ marginBottom: 16 }}>
                <Table
                  columns={arColumns}
                  dataSource={settlement.arList}
                  pagination={false}
                  size="small"
                  scroll={{ x: 700 }}
                  summary={() => (
                    <Table.Summary.Row>
                      <Table.Summary.Cell index={0} colSpan={2}>
                        <strong>应收合计</strong>
                      </Table.Summary.Cell>
                      <Table.Summary.Cell index={2}>
                        <strong>
                          ¥{settlement.totalAR.toLocaleString('zh-CN', {
                            minimumFractionDigits: 2,
                          })}
                        </strong>
                      </Table.Summary.Cell>
                      <Table.Summary.Cell index={3} colSpan={4} />
                    </Table.Summary.Row>
                  )}
                />
              </Card>
            </Col>
            <Col xs={24} lg={12}>
              <Card title="应付明细" style={{ marginBottom: 16 }}>
                <Table
                  columns={apColumns}
                  dataSource={settlement.apList}
                  pagination={false}
                  size="small"
                  scroll={{ x: 700 }}
                  summary={() => (
                    <Table.Summary.Row>
                      <Table.Summary.Cell index={0} colSpan={2}>
                        <strong>应付合计</strong>
                      </Table.Summary.Cell>
                      <Table.Summary.Cell index={2}>
                        <strong>
                          ¥{settlement.totalAP.toLocaleString('zh-CN', {
                            minimumFractionDigits: 2,
                          })}
                        </strong>
                      </Table.Summary.Cell>
                      <Table.Summary.Cell index={3} colSpan={4} />
                    </Table.Summary.Row>
                  )}
                />
              </Card>
            </Col>
          </Row>
        </>
      )}

      {!showResult && (
        <Card>
          <div style={{ textAlign: 'center', padding: '80px 0', color: '#999' }}>
            <Text type="secondary" style={{ fontSize: 16 }}>
              输入业务编号查询结算信息
            </Text>
          </div>
        </Card>
      )}
    </div>
  );
};

export default SettlementOverview;
