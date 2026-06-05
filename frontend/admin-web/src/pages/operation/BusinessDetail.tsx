import React, { useState } from 'react';
import {
  Card,
  Tabs,
  Descriptions,
  Tag,
  Badge,
  Button,
  Space,
  Row,
  Col,
  Table,
  Timeline,
  Statistic,
  List,
  Typography,
  Dropdown,
  Empty,
  Divider,
  message,
} from 'antd';
import {
  FilePdfOutlined,
  DownloadOutlined,
  EyeOutlined,
  ArrowUpOutlined,
  ArrowDownOutlined,
} from '@ant-design/icons';
import { useParams, useNavigate } from 'react-router-dom';
import dayjs from 'dayjs';

const { Title, Text } = Typography;

// Mock Business Order data
const mockBusinessOrder = {
  businessNo: 'CL2024060100001IM',
  customerName: '深圳市ABC科技有限公司',
  businessType: '进口',
  status: 'IN_PROGRESS',
  productName: '集成电路芯片 IC-Chips A100',
  hsCode: '8542.3100',
  quantity: 5000,
  unit: '个',
  grossWeight: 125.5,
  netWeight: 100.2,
  volume: 2.35,
  packageCount: 5,
  packageType: '纸箱',
  originCountry: '韩国',
  destinationCountry: '中国',
  portOfLoading: '釜山',
  portOfDischarge: '深圳',
  operatorName: '张三',
  remark: '客户要求加急处理，15个工作日内完成清关',
  createdAt: '2024-06-01 10:30:00',
  updatedAt: '2024-06-04 09:15:00',
};

// Mock international transport data
const mockInternationalTransport = {
  transportNo: 'IT20240602001',
  vesselName: 'EVER FORTUNE',
  voyageNo: 'EF2406E',
  carrier: '长荣海运',
  pol: '釜山',
  pod: '深圳蛇口',
  etd: '2024-06-05',
  eta: '2024-06-10',
  containerNo: 'EOLU1234567',
  containerType: '40HQ',
  freightCharge: 2850.0,
  freightCurrency: 'USD',
  bolNumber: 'BOL2406020001',
};

// Mock domestic transport data
const mockDomesticTransport = {
  transportNo: 'DT20240610001',
  vehiclePlate: '粤B 12345',
  driverName: '李师傅',
  driverPhone: '13900139001',
  pickupLocation: '深圳蛇口港',
  deliveryLocation: '深圳市南山区科技园南路18号',
  pickupTime: '2024-06-11 08:00:00',
  deliveryTime: '2024-06-11 12:00:00',
  freightCharge: 1800.0,
  status: '已完成',
};

// Mock customs declarations
const mockCustomsDeclarations = [
  {
    id: 1,
    customsNo: 'CD2406030001',
    customsType: '进口报关',
    declarationType: '一般贸易',
    customsPort: '蛇口海关',
    status: '已放行',
    amount: 152000.0,
    taxAmount: 19760.0,
    submitTime: '2024-06-03 10:00:00',
    releaseTime: '2024-06-03 16:00:00',
  },
  {
    id: 2,
    customsNo: 'CD2406030002',
    customsType: '进口检验检疫',
    declarationType: '法检',
    customsPort: '蛇口海关',
    status: '审核中',
    amount: 0,
    taxAmount: 0,
    submitTime: '2024-06-03 14:00:00',
  },
];

// Mock warehouse records
const mockWarehouseRecords = [
  {
    id: 1,
    warehouseName: '深圳前海仓',
    operationType: '入库',
    quantity: 5000,
    status: '已完成',
    operatedBy: '赵六',
    operatedAt: '2024-06-03 18:00:00',
  },
  {
    id: 2,
    warehouseName: '深圳前海仓',
    operationType: '出库',
    quantity: 5000,
    status: '已完成',
    operatedBy: '赵六',
    operatedAt: '2024-06-04 08:00:00',
  },
];

// Mock certificates
const mockCertificates = [
  {
    id: 1,
    certNo: 'CERT2406040001',
    certType: '原产地证(CO)',
    issuingAuthority: '大韩商会',
    issueDate: '2024-06-02',
    status: '已取得',
  },
  {
    id: 2,
    certNo: 'CERT2406040002',
    certType: '熏蒸证明',
    issuingAuthority: '韩国检验检疫',
    issueDate: '2024-06-03',
    status: '已取得',
  },
];

// Mock finance data
const mockFinanceData = {
  totalAR: 168000.0,
  totalAP: 145000.0,
  balance: 23000.0,
  arItems: [
    { no: 'AR2406010001', feeType: '服务费', amount: 12000.0, status: '已收款' },
    { no: 'AR2406010002', feeType: '报关费', amount: 3500.0, status: '待收款' },
    { no: 'AR2406010003', feeType: '运输费', amount: 8000.0, status: '已开票' },
  ],
  apItems: [
    { no: 'AP2406010001', feeType: '国际运费', amount: 20520.0, status: '已付款' },
    { no: 'AP2406010002', feeType: '关税', amount: 19760.0, status: '已付款' },
  ],
};

// Mock files
const mockFiles = [
  { name: '采购合同.pdf', size: '1.2MB', uploadTime: '2024-06-01 11:00:00' },
  { name: '商业发票.pdf', size: '856KB', uploadTime: '2024-06-02 09:30:00' },
  { name: '装箱单.pdf', size: '420KB', uploadTime: '2024-06-02 09:35:00' },
  { name: '提单.pdf', size: '1.8MB', uploadTime: '2024-06-03 14:00:00' },
  { name: '报关单.pdf', size: '630KB', uploadTime: '2024-06-03 16:30:00' },
  { name: '原产地证.pdf', size: '380KB', uploadTime: '2024-06-04 08:00:00' },
];

const BusinessDetail: React.FC = () => {
  const { businessNo } = useParams<{ businessNo: string }>();
  const navigate = useNavigate();

  const statusMap: Record<string, { color: string; text: string }> = {
    IN_PROGRESS: { color: 'processing', text: '进行中' },
    PENDING: { color: 'default', text: '待处理' },
    ABNORMAL: { color: 'error', text: '异常' },
    COMPLETED: { color: 'success', text: '已完成' },
  };

  const statusInfo = statusMap[mockBusinessOrder.status] || statusMap.PENDING;

  const formatCurrency = (val: number) =>
    `¥${val.toLocaleString('zh-CN', { minimumFractionDigits: 2, maximumFractionDigits: 2 })}`;

  const basicInfoTab = (
    <Descriptions bordered column={2} size="middle">
      <Descriptions.Item label="业务编号">{mockBusinessOrder.businessNo}</Descriptions.Item>
      <Descriptions.Item label="客户名称">{mockBusinessOrder.customerName}</Descriptions.Item>
      <Descriptions.Item label="业务类型">
        <Tag color="blue">{mockBusinessOrder.businessType}</Tag>
      </Descriptions.Item>
      <Descriptions.Item label="状态">
        <Badge status={statusInfo.color as any} text={statusInfo.text} />
      </Descriptions.Item>
      <Descriptions.Item label="产品名称">{mockBusinessOrder.productName}</Descriptions.Item>
      <Descriptions.Item label="HS编码">{mockBusinessOrder.hsCode}</Descriptions.Item>
      <Descriptions.Item label="数量">{mockBusinessOrder.quantity} {mockBusinessOrder.unit}</Descriptions.Item>
      <Descriptions.Item label="件数">{mockBusinessOrder.packageCount} {mockBusinessOrder.packageType}</Descriptions.Item>
      <Descriptions.Item label="毛重">{mockBusinessOrder.grossWeight} kg</Descriptions.Item>
      <Descriptions.Item label="净重">{mockBusinessOrder.netWeight} kg</Descriptions.Item>
      <Descriptions.Item label="体积">{mockBusinessOrder.volume} m³</Descriptions.Item>
      <Descriptions.Item label="包装类型">{mockBusinessOrder.packageType}</Descriptions.Item>
      <Descriptions.Item label="原产国">{mockBusinessOrder.originCountry}</Descriptions.Item>
      <Descriptions.Item label="目的国">{mockBusinessOrder.destinationCountry}</Descriptions.Item>
      <Descriptions.Item label="起运港">{mockBusinessOrder.portOfLoading}</Descriptions.Item>
      <Descriptions.Item label="目的港">{mockBusinessOrder.portOfDischarge}</Descriptions.Item>
      <Descriptions.Item label="操作员">{mockBusinessOrder.operatorName}</Descriptions.Item>
      <Descriptions.Item label="创建时间">{dayjs(mockBusinessOrder.createdAt).format('YYYY-MM-DD HH:mm:ss')}</Descriptions.Item>
      <Descriptions.Item label="更新时间">{dayjs(mockBusinessOrder.updatedAt).format('YYYY-MM-DD HH:mm:ss')}</Descriptions.Item>
      <Descriptions.Item label="备注" span={2}>{mockBusinessOrder.remark || '-'}</Descriptions.Item>
    </Descriptions>
  );

  const inquiryTab = (
    <Empty description="暂无关联询价单" style={{ padding: 60 }}>
      <Button type="primary" onClick={() => navigate('/business-development/inquiries')}>
        前往询价管理
      </Button>
    </Empty>
  );

  const internationalTab = (
    <Descriptions bordered column={2} size="middle">
      <Descriptions.Item label="运输编号">{mockInternationalTransport.transportNo}</Descriptions.Item>
      <Descriptions.Item label="船公司">{mockInternationalTransport.carrier}</Descriptions.Item>
      <Descriptions.Item label="船名">{mockInternationalTransport.vesselName}</Descriptions.Item>
      <Descriptions.Item label="航次">{mockInternationalTransport.voyageNo}</Descriptions.Item>
      <Descriptions.Item label="起运港">{mockInternationalTransport.pol}</Descriptions.Item>
      <Descriptions.Item label="目的港">{mockInternationalTransport.pod}</Descriptions.Item>
      <Descriptions.Item label="预计开船日">{mockInternationalTransport.etd}</Descriptions.Item>
      <Descriptions.Item label="预计到港日">{mockInternationalTransport.eta}</Descriptions.Item>
      <Descriptions.Item label="集装箱号">{mockInternationalTransport.containerNo}</Descriptions.Item>
      <Descriptions.Item label="箱型">{mockInternationalTransport.containerType}</Descriptions.Item>
      <Descriptions.Item label="运费">{mockInternationalTransport.freightCurrency} {mockInternationalTransport.freightCharge.toLocaleString()}</Descriptions.Item>
      <Descriptions.Item label="提单号">{mockInternationalTransport.bolNumber}</Descriptions.Item>
    </Descriptions>
  );

  const domesticTab = (
    <Descriptions bordered column={2} size="middle">
      <Descriptions.Item label="运输编号">{mockDomesticTransport.transportNo}</Descriptions.Item>
      <Descriptions.Item label="车牌号">{mockDomesticTransport.vehiclePlate}</Descriptions.Item>
      <Descriptions.Item label="司机姓名">{mockDomesticTransport.driverName}</Descriptions.Item>
      <Descriptions.Item label="司机电话">{mockDomesticTransport.driverPhone}</Descriptions.Item>
      <Descriptions.Item label="提货地点">{mockDomesticTransport.pickupLocation}</Descriptions.Item>
      <Descriptions.Item label="送达地点">{mockDomesticTransport.deliveryLocation}</Descriptions.Item>
      <Descriptions.Item label="提货时间">{dayjs(mockDomesticTransport.pickupTime).format('YYYY-MM-DD HH:mm')}</Descriptions.Item>
      <Descriptions.Item label="送达时间">{dayjs(mockDomesticTransport.deliveryTime).format('YYYY-MM-DD HH:mm')}</Descriptions.Item>
      <Descriptions.Item label="运费">{formatCurrency(mockDomesticTransport.freightCharge)}</Descriptions.Item>
      <Descriptions.Item label="状态">
        <Tag color="success">{mockDomesticTransport.status}</Tag>
      </Descriptions.Item>
    </Descriptions>
  );

  const customsColumns = [
    { title: '报关编号', dataIndex: 'customsNo', key: 'customsNo', width: 150 },
    { title: '报关类型', dataIndex: 'customsType', key: 'customsType', width: 130 },
    { title: '申报类型', dataIndex: 'declarationType', key: 'declarationType', width: 100 },
    { title: '口岸', dataIndex: 'customsPort', key: 'customsPort', width: 100 },
    {
      title: '状态',
      dataIndex: 'status',
      key: 'status',
      width: 90,
      render: (s: string) => (
        <Tag color={s === '已放行' ? 'success' : 'processing'}>{s}</Tag>
      ),
    },
    {
      title: '金额',
      dataIndex: 'amount',
      key: 'amount',
      width: 120,
      render: (v: number) => (v > 0 ? formatCurrency(v) : '-'),
    },
    {
      title: '税金',
      dataIndex: 'taxAmount',
      key: 'taxAmount',
      width: 120,
      render: (v: number) => (v > 0 ? formatCurrency(v) : '-'),
    },
  ];

  const customsTab = (
    <Table
      columns={customsColumns}
      dataSource={mockCustomsDeclarations}
      rowKey="id"
      pagination={false}
      size="middle"
    />
  );

  const warehouseColumns = [
    { title: '仓库', dataIndex: 'warehouseName', key: 'warehouseName' },
    { title: '操作类型', dataIndex: 'operationType', key: 'operationType' },
    { title: '数量', dataIndex: 'quantity', key: 'quantity' },
    {
      title: '状态',
      dataIndex: 'status',
      key: 'status',
      render: (s: string) => <Tag color="success">{s}</Tag>,
    },
    { title: '操作人', dataIndex: 'operatedBy', key: 'operatedBy' },
    {
      title: '操作时间',
      dataIndex: 'operatedAt',
      key: 'operatedAt',
      render: (v: string) => dayjs(v).format('YYYY-MM-DD HH:mm'),
    },
  ];

  const warehouseTab = (
    <Table
      columns={warehouseColumns}
      dataSource={mockWarehouseRecords}
      rowKey="id"
      pagination={false}
      size="middle"
    />
  );

  const certificateColumns = [
    { title: '证件编号', dataIndex: 'certNo', key: 'certNo' },
    { title: '证件类型', dataIndex: 'certType', key: 'certType' },
    { title: '签发机构', dataIndex: 'issuingAuthority', key: 'issuingAuthority' },
    { title: '签发日期', dataIndex: 'issueDate', key: 'issueDate' },
    {
      title: '状态',
      dataIndex: 'status',
      key: 'status',
      render: (s: string) => <Tag color="success">{s}</Tag>,
    },
  ];

  const certificateTab = (
    <Table
      columns={certificateColumns}
      dataSource={mockCertificates}
      rowKey="id"
      pagination={false}
      size="middle"
    />
  );

  const financeTab = (
    <div>
      <Row gutter={[16, 16]} style={{ marginBottom: 24 }}>
        <Col xs={24} sm={8}>
          <Card>
            <Statistic
              title="应收账款总计"
              value={mockFinanceData.totalAR}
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
              value={mockFinanceData.totalAP}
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
              value={mockFinanceData.balance}
              precision={2}
              prefix="¥"
              valueStyle={{ color: mockFinanceData.balance >= 0 ? '#3f8600' : '#cf1322' }}
              suffix={mockFinanceData.balance >= 0 ? <ArrowUpOutlined /> : <ArrowDownOutlined />}
            />
          </Card>
        </Col>
      </Row>

      <Title level={5} style={{ marginTop: 8 }}>应收明细</Title>
      <Table
        dataSource={mockFinanceData.arItems}
        rowKey="no"
        pagination={false}
        size="middle"
        columns={[
          { title: '编号', dataIndex: 'no', key: 'no' },
          { title: '费用类型', dataIndex: 'feeType', key: 'feeType' },
          {
            title: '金额',
            dataIndex: 'amount',
            key: 'amount',
            render: (v: number) => formatCurrency(v),
          },
          {
            title: '状态',
            dataIndex: 'status',
            key: 'status',
            render: (s: string) => <Tag color="blue">{s}</Tag>,
          },
        ]}
        style={{ marginBottom: 16 }}
      />

      <Title level={5}>应付明细</Title>
      <Table
        dataSource={mockFinanceData.apItems}
        rowKey="no"
        pagination={false}
        size="middle"
        columns={[
          { title: '编号', dataIndex: 'no', key: 'no' },
          { title: '费用类型', dataIndex: 'feeType', key: 'feeType' },
          {
            title: '金额',
            dataIndex: 'amount',
            key: 'amount',
            render: (v: number) => formatCurrency(v),
          },
          {
            title: '状态',
            dataIndex: 'status',
            key: 'status',
            render: (s: string) => <Tag color="orange">{s}</Tag>,
          },
        ]}
      />
    </div>
  );

  const documentsTab = (
    <List
      dataSource={mockFiles}
      renderItem={(item) => (
        <List.Item
          actions={[
            <Button type="link" icon={<EyeOutlined />} size="small">
              预览
            </Button>,
            <Button type="link" icon={<DownloadOutlined />} size="small">
              下载
            </Button>,
          ]}
        >
          <List.Item.Meta
            avatar={<FilePdfOutlined style={{ fontSize: 28, color: '#ff4d4f' }} />}
            title={item.name}
            description={`${item.size} · 上传于 ${item.uploadTime}`}
          />
        </List.Item>
      )}
    />
  );

  const timelineTab = (
    <Timeline
      style={{ padding: '20px 0' }}
      items={[
        {
          color: 'green',
          children: (
            <div>
              <div style={{ fontWeight: 500 }}>创建业务单</div>
              <div style={{ color: '#999', fontSize: 12 }}>2024-06-01 10:30</div>
              <div style={{ fontSize: 13 }}>操作员张三创建了进口业务单</div>
            </div>
          ),
        },
        {
          color: 'blue',
          children: (
            <div>
              <div style={{ fontWeight: 500 }}>询价已回复</div>
              <div style={{ color: '#999', fontSize: 12 }}>2024-06-01 14:20</div>
              <div style={{ fontSize: 13 }}>操作员李四完成询价回复，发往客户确认</div>
            </div>
          ),
        },
        {
          color: 'green',
          children: (
            <div>
              <div style={{ fontWeight: 500 }}>国际段运费已确认</div>
              <div style={{ color: '#999', fontSize: 12 }}>2024-06-02 09:15</div>
              <div style={{ fontSize: 13 }}>客户已确认国际运输方案及运费</div>
            </div>
          ),
        },
        {
          color: 'blue',
          children: (
            <div>
              <div style={{ fontWeight: 500 }}>报关单已申报</div>
              <div style={{ color: '#999', fontSize: 12 }}>2024-06-03 16:00</div>
              <div style={{ fontSize: 13 }}>系统自动传输报关数据至海关系统</div>
            </div>
          ),
        },
        {
          color: 'blue',
          children: (
            <div>
              <div style={{ fontWeight: 500 }}>付税确认已发送</div>
              <div style={{ color: '#999', fontSize: 12 }}>2024-06-04 11:00</div>
              <div style={{ fontSize: 13 }}>操作员王五发送关税确认函给客户</div>
            </div>
          ),
        },
        {
          color: 'gray',
          children: (
            <div>
              <div style={{ fontWeight: 500 }}>等待客户确认付款</div>
              <div style={{ color: '#999', fontSize: 12 }}>进行中...</div>
              <div style={{ fontSize: 13 }}>待客户完成关税支付后安排放行</div>
            </div>
          ),
        },
      ]}
    />
  );

  const tabItems = [
    { key: 'basic', label: '基本信息', children: basicInfoTab },
    { key: 'inquiry', label: '询价/报价', children: inquiryTab },
    { key: 'international', label: '国际段', children: internationalTab },
    { key: 'domestic', label: '国内运输', children: domesticTab },
    { key: 'customs', label: '报关', children: customsTab },
    { key: 'warehouse', label: '仓储', children: warehouseTab },
    { key: 'certificate', label: '办证', children: certificateTab },
    { key: 'finance', label: '财务', children: financeTab },
    { key: 'documents', label: '文档中心', children: documentsTab },
    { key: 'timeline', label: '时间线', children: timelineTab },
  ];

  const statusDropdownItems = [
    { key: 'PENDING', label: '待处理' },
    { key: 'IN_PROGRESS', label: '进行中' },
    { key: 'ABNORMAL', label: '异常' },
    { key: 'COMPLETED', label: '已完成' },
  ];

  return (
    <div>
      <Card style={{ marginBottom: 16 }}>
        <Row justify="space-between" align="middle">
          <Col>
            <Space size="middle">
              <Title level={4} style={{ margin: 0 }}>
                业务单详情 - {businessNo || mockBusinessOrder.businessNo}
              </Title>
              <Badge status={statusInfo.color as any} text={statusInfo.text} />
            </Space>
          </Col>
          <Col>
            <Space>
              <Button onClick={() => message.info('编辑功能')}>编辑</Button>
              <Dropdown
                menu={{
                  items: statusDropdownItems,
                  onClick: ({ key }) => message.success(`状态已变更为：${statusDropdownItems.find(i => i.key === key)?.label}`),
                }}
              >
                <Button>状态变更</Button>
              </Dropdown>
              <Button danger onClick={() => message.warning('已标记为异常')}>
                标记异常
              </Button>
            </Space>
          </Col>
        </Row>
      </Card>

      <Card>
        <Tabs
          tabPosition="left"
          items={tabItems}
          style={{ minHeight: 600 }}
        />
      </Card>
    </div>
  );
};

export default BusinessDetail;
