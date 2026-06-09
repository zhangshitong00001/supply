import React, { useEffect, useState } from 'react';
import { Card, Row, Col, Statistic, Table, Typography, Spin } from 'antd';
import { FileTextOutlined, DollarOutlined, FallOutlined, RiseOutlined } from '@ant-design/icons';
import api from '../../services/api';

const { Title, Text } = Typography;

interface DashboardData {
  total_orders?: number;
  total_revenue?: number;
  total_cost?: number;
  total_profit?: number;
  gross_margin?: number;
  monthly_trend?: { month: string; value: number }[];
  transport_dist?: { mode: string; value: number }[];
}

const AnalyticsDashboard: React.FC = () => {
  const [loading, setLoading] = useState(true);
  const [data, setData] = useState<DashboardData | null>(null);

  useEffect(() => {
    (async () => {
      try {
        const res: any = await api.get('/analytics/dashboard-stats');
        setData(res.data || {});
      } catch { /* show defaults */ }
      finally { setLoading(false); }
    })();
  }, []);

  if (loading) return <div style={{ textAlign: 'center', padding: 100 }}><Spin size="large" /></div>;

  const monthNames = ['1月','2月','3月','4月','5月','6月','7月','8月','9月','10月','11月','12月'];
  const monthlyData = data?.monthly_trend || monthNames.map(m => ({ month: m, value: 0 }));
  const transportData = data?.transport_dist || [];
  const maxMonthly = Math.max(...monthlyData.map(d => d.value), 1);
  const revenue = data?.total_revenue || 0;
  const cost = data?.total_cost || 0;
  const profit = revenue - cost;
  const margin = revenue > 0 ? ((profit / revenue) * 100).toFixed(1) : '0.0';

  return (
    <div>
      <Card style={{ marginBottom: 16 }} bodyStyle={{ padding: '12px 24px' }}>
        <Title level={5} style={{ margin: 0 }}>分析看板</Title>
      </Card>

      <Row gutter={[16, 16]} style={{ marginBottom: 16 }}>
        <Col xs={24} sm={12} lg={6}>
          <Card hoverable>
            <Statistic title="总业务量" value={data?.total_orders || 0} prefix={<FileTextOutlined />} valueStyle={{ color: '#1890ff' }} suffix="单" />
          </Card>
        </Col>
        <Col xs={24} sm={12} lg={6}>
          <Card hoverable>
            <Statistic title="总收入" value={revenue} prefix={<DollarOutlined />} valueStyle={{ color: '#52c41a' }} />
            <div style={{ fontSize: 12, color: '#999', marginTop: 4 }}>¥{Number(revenue).toLocaleString()}</div>
          </Card>
        </Col>
        <Col xs={24} sm={12} lg={6}>
          <Card hoverable>
            <Statistic title="总成本" value={cost} prefix={<FallOutlined />} valueStyle={{ color: '#ff4d4f' }} />
            <div style={{ fontSize: 12, color: '#999', marginTop: 4 }}>¥{Number(cost).toLocaleString()}</div>
          </Card>
        </Col>
        <Col xs={24} sm={12} lg={6}>
          <Card hoverable>
            <Statistic title="毛利" value={profit} prefix={<RiseOutlined />} valueStyle={{ color: '#722ed1' }} />
            <div style={{ fontSize: 12, color: '#999', marginTop: 4 }}>¥{Number(profit).toLocaleString()} · 毛利率 {margin}%</div>
          </Card>
        </Col>
      </Row>

      <Row gutter={[16, 16]} style={{ marginBottom: 16 }}>
        <Col xs={24} lg={14}>
          <Card title="月度业务量趋势" bodyStyle={{ padding: '24px' }}>
            <div style={{ display: 'flex', alignItems: 'flex-end', height: 220, gap: 4 }}>
              {monthlyData.map((item, idx) => {
                const h = Math.max(4, (item.value / maxMonthly) * 200);
                return (
                  <div key={idx} style={{ flex: 1, display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'flex-end', height: '100%' }}>
                    <Text style={{ fontSize: 10, marginBottom: 2 }}>{item.value}</Text>
                    <div style={{ width: '85%', height: h, background: 'linear-gradient(180deg, #1890ff, #1890ff88)', borderRadius: '4px 4px 0 0', minHeight: 4 }} />
                    <Text style={{ fontSize: 10, marginTop: 4, color: '#666' }}>{item.month}</Text>
                  </div>
                );
              })}
            </div>
          </Card>
        </Col>
        <Col xs={24} lg={10}>
          <Card title="运输方式分布" bodyStyle={{ padding: '24px' }}>
            <div style={{ display: 'flex', flexDirection: 'column', gap: 12 }}>
              {(transportData.length > 0 ? transportData : [{ mode: '暂无数据', value: 0 }]).map((item, idx) => {
                const max = Math.max(...transportData.map(d => d.value), 1);
                const w = Math.max(10, (item.value / max) * 100);
                return (
                  <div key={idx}>
                    <Row justify="space-between" style={{ marginBottom: 4 }}>
                      <Col><Text style={{ fontSize: 13 }}>{item.mode}</Text></Col>
                      <Col><Text strong style={{ fontSize: 13 }}>{item.value}%</Text></Col>
                    </Row>
                    <div style={{ width: '100%', height: 22, background: '#f0f0f0', borderRadius: 11, overflow: 'hidden' }}>
                      <div style={{ width: `${w}%`, height: '100%', background: ['#1890ff','#13c2c2','#52c41a','#faad14','#722ed1'][idx % 5], borderRadius: 11 }} />
                    </div>
                  </div>
                );
              })}
            </div>
          </Card>
        </Col>
      </Row>
    </div>
  );
};

export default AnalyticsDashboard;
