import React from 'react';
import {
  Card,
  Row,
  Col,
  Statistic,
  Table,
  DatePicker,
  Typography,
} from 'antd';
import {
  FileTextOutlined,
  DollarOutlined,
  FallOutlined,
  RiseOutlined,
} from '@ant-design/icons';

const { RangePicker } = DatePicker;
const { Title, Text } = Typography;

interface BarData {
  month: string;
  value: number;
  color: string;
}

interface TransportDist {
  mode: string;
  value: number;
  color: string;
}

interface OperatorStats {
  key: string;
  operatorName: string;
  processed: number;
  completed: number;
  abnormal: number;
  onTimeRate: string;
}

const monthlyData: BarData[] = [
  { month: '1月',  value: 28, color: '#1890ff' },
  { month: '2月',  value: 22, color: '#1890ff' },
  { month: '3月',  value: 35, color: '#1890ff' },
  { month: '4月',  value: 30, color: '#1890ff' },
  { month: '5月',  value: 42, color: '#1890ff' },
  { month: '6月',  value: 56, color: '#1890ff' },
  { month: '7月',  value: 48, color: '#1890ff' },
  { month: '8月',  value: 52, color: '#1890ff' },
  { month: '9月',  value: 45, color: '#1890ff' },
  { month: '10月', value: 38, color: '#1890ff' },
  { month: '11月', value: 44, color: '#1890ff' },
  { month: '12月', value: 35, color: '#1890ff' },
];

const transportData: TransportDist[] = [
  { mode: '海运', value: 48, color: '#1890ff' },
  { mode: '空运', value: 22, color: '#13c2c2' },
  { mode: '陆运', value: 18, color: '#52c41a' },
  { mode: '铁路', value: 8,  color: '#faad14' },
  { mode: '快递', value: 4,  color: '#722ed1' },
];

const operatorStats: OperatorStats[] = [
  { key: '1', operatorName: '张三', processed: 85, completed: 78, abnormal: 4, onTimeRate: '95.3%' },
  { key: '2', operatorName: '李四', processed: 72, completed: 68, abnormal: 3, onTimeRate: '94.1%' },
  { key: '3', operatorName: '王五', processed: 65, completed: 60, abnormal: 8, onTimeRate: '87.7%' },
  { key: '4', operatorName: '赵六', processed: 58, completed: 55, abnormal: 2, onTimeRate: '96.6%' },
  { key: '5', operatorName: '陈七', processed: 45, completed: 42, abnormal: 5, onTimeRate: '88.9%' },
  { key: '6', operatorName: '周八', processed: 31, completed: 30, abnormal: 1, onTimeRate: '96.8%' },
];

const maxMonthlyValue = Math.max(...monthlyData.map((d) => d.value));
const maxTransportValue = Math.max(...transportData.map((d) => d.value));

const opColumns = [
  { title: '操作员', dataIndex: 'operatorName', key: 'operatorName', width: 100 },
  { title: '处理单量', dataIndex: 'processed', key: 'processed', width: 100, sorter: (a: OperatorStats, b: OperatorStats) => a.processed - b.processed },
  { title: '完成单量', dataIndex: 'completed', key: 'completed', width: 100 },
  { title: '异常单量', dataIndex: 'abnormal', key: 'abnormal', width: 100 },
  {
    title: '准时率',
    dataIndex: 'onTimeRate',
    key: 'onTimeRate',
    width: 100,
    render: (v: string) => (
      <span style={{ color: parseFloat(v) >= 95 ? '#52c41a' : '#faad14' }}>
        {v}
      </span>
    ),
  },
];

const AnalyticsDashboard: React.FC = () => {
  return (
    <div>
      {/* Date Filter */}
      <Card style={{ marginBottom: 16 }} bodyStyle={{ padding: '12px 24px' }}>
        <Row justify="space-between" align="middle">
          <Col>
            <Title level={5} style={{ margin: 0 }}>分析看板</Title>
          </Col>
          <Col>
            <RangePicker />
          </Col>
        </Row>
      </Card>

      {/* Statistic Cards */}
      <Row gutter={[16, 16]} style={{ marginBottom: 16 }}>
        <Col xs={24} sm={12} lg={6}>
          <Card hoverable>
            <Statistic
              title="总业务量"
              value={356}
              prefix={<FileTextOutlined />}
              valueStyle={{ color: '#1890ff' }}
              suffix="单"
            />
          </Card>
        </Col>
        <Col xs={24} sm={12} lg={6}>
          <Card hoverable>
            <Statistic
              title="总收入"
              value={8562000}
              precision={0}
              prefix={<DollarOutlined />}
              valueStyle={{ color: '#52c41a' }}
              suffix=""
            />
            <div style={{ fontSize: 12, color: '#999', marginTop: 4 }}>¥8,562,000</div>
          </Card>
        </Col>
        <Col xs={24} sm={12} lg={6}>
          <Card hoverable>
            <Statistic
              title="总成本"
              value={6234000}
              precision={0}
              prefix={<FallOutlined />}
              valueStyle={{ color: '#ff4d4f' }}
              suffix=""
            />
            <div style={{ fontSize: 12, color: '#999', marginTop: 4 }}>¥6,234,000</div>
          </Card>
        </Col>
        <Col xs={24} sm={12} lg={6}>
          <Card hoverable>
            <Statistic
              title="毛利"
              value={2328000}
              precision={0}
              prefix={<RiseOutlined />}
              valueStyle={{ color: '#722ed1' }}
              suffix=""
            />
            <div style={{ fontSize: 12, color: '#999', marginTop: 4 }}>
              ¥2,328,000 · 毛利率 27.2%
            </div>
          </Card>
        </Col>
      </Row>

      {/* Charts Row */}
      <Row gutter={[16, 16]} style={{ marginBottom: 16 }}>
        {/* Monthly Trend Bar Chart */}
        <Col xs={24} lg={14}>
          <Card title="月度业务量趋势" bodyStyle={{ padding: '24px' }}>
            <div style={{ display: 'flex', alignItems: 'flex-end', height: 220, gap: 4 }}>
              {monthlyData.map((item, idx) => {
                const barHeight = Math.max(4, (item.value / maxMonthlyValue) * 200);
                return (
                  <div
                    key={idx}
                    style={{
                      flex: 1,
                      display: 'flex',
                      flexDirection: 'column',
                      alignItems: 'center',
                      justifyContent: 'flex-end',
                      height: '100%',
                    }}
                  >
                    <Text style={{ fontSize: 10, marginBottom: 2, color: '#333' }}>
                      {item.value}
                    </Text>
                    <div
                      style={{
                        width: '85%',
                        height: barHeight,
                        background: `linear-gradient(180deg, ${item.color}, ${item.color}88)`,
                        borderRadius: '4px 4px 0 0',
                        transition: 'height 0.3s',
                        minHeight: 4,
                      }}
                    />
                    <Text style={{ fontSize: 10, marginTop: 4, color: '#666' }}>
                      {item.month}
                    </Text>
                  </div>
                );
              })}
            </div>
          </Card>
        </Col>

        {/* Transport Mode Distribution */}
        <Col xs={24} lg={10}>
          <Card title="运输方式分布" bodyStyle={{ padding: '24px' }}>
            <div style={{ display: 'flex', flexDirection: 'column', gap: 12 }}>
              {transportData.map((item, idx) => {
                const barWidth = Math.max(10, (item.value / maxTransportValue) * 100);
                return (
                  <div key={idx}>
                    <Row justify="space-between" style={{ marginBottom: 4 }}>
                      <Col>
                        <Text style={{ fontSize: 13 }}>{item.mode}</Text>
                      </Col>
                      <Col>
                        <Text strong style={{ fontSize: 13 }}>
                          {item.value}%
                        </Text>
                      </Col>
                    </Row>
                    <div
                      style={{
                        width: '100%',
                        height: 22,
                        background: '#f0f0f0',
                        borderRadius: 11,
                        overflow: 'hidden',
                      }}
                    >
                      <div
                        style={{
                          width: `${barWidth}%`,
                          height: '100%',
                          background: item.color,
                          borderRadius: 11,
                          display: 'flex',
                          alignItems: 'center',
                          paddingLeft: 8,
                          transition: 'width 0.6s',
                        }}
                      />
                    </div>
                  </div>
                );
              })}
            </div>
          </Card>
        </Col>
      </Row>

      {/* Operator Stats Table */}
      <Card title="操作员工作量统计">
        <Table
          columns={opColumns}
          dataSource={operatorStats}
          pagination={false}
          size="middle"
          scroll={{ x: 500 }}
        />
      </Card>
    </div>
  );
};

export default AnalyticsDashboard;
