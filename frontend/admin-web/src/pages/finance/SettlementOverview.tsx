import React, { useState } from 'react';
import { Card, Row, Col, Statistic, Input, Button, Table, Tag, Space, Typography, message, Spin } from 'antd';
import { SearchOutlined, ArrowUpOutlined, ArrowDownOutlined } from '@ant-design/icons';
import dayjs from 'dayjs';
import api from '../../services/api';

const { Title } = Typography;

interface SettlementData {
  business_no: string;
  total_receivable: number;
  total_payable: number;
  balance: number;
  receivables: any[];
  payables: any[];
  receivable_count: number;
  payable_count: number;
}

const statusColor: Record<string, string> = {
  PENDING_ENTRY: 'default', PENDING_REVIEW: 'processing', REVIEWED: 'cyan', INVOICED: 'blue',
  PAID: 'success', COLLECTED: 'orange', COMPLETED: 'success', CANCELLED: 'default',
};
const statusName: Record<string, string> = {
  PENDING_ENTRY: '待录入', PENDING_REVIEW: '待审核', REVIEWED: '审核完成', INVOICED: '已开票',
  PAID: '已付款', COLLECTED: '已收款', COMPLETED: '已完结', CANCELLED: '已取消',
};

const SettlementOverview: React.FC = () => {
  const [businessNo, setBusinessNo] = useState('');
  const [loading, setLoading] = useState(false);
  const [data, setData] = useState<SettlementData | null>(null);

  const handleSearch = async () => {
    if (!businessNo.trim()) { message.warning('请输入业务编号'); return; }
    setLoading(true);
    try {
      const res: any = await api.get(`/finance/settlement/${businessNo.trim()}`);
      setData(res.data || null);
    } catch { message.error('查询失败，请检查业务编号'); setData(null); }
    finally { setLoading(false); }
  };

  const arColumns = [
    { title: '应收编号', dataIndex: 'ar_no', key: 'ar_no', width: 160 },
    { title: '费用类型', dataIndex: 'fee_type', key: 'fee_type', width: 100 },
    { title: '金额', dataIndex: 'amount', key: 'amount', width: 120,
      render: (v: number) => `¥${Number(v).toLocaleString()}` },
    { title: '合同价', dataIndex: 'contract_price', key: 'contract_price', width: 120,
      render: (v: number) => v ? `¥${Number(v).toLocaleString()}` : '-' },
    { title: '状态', dataIndex: 'status', key: 'status', width: 90,
      render: (v: string) => <Tag color={statusColor[v] || 'default'}>{statusName[v] || v}</Tag> },
    { title: '到期日', dataIndex: 'due_date', key: 'due_date', width: 120,
      render: (v: string) => v ? dayjs(v).format('YYYY-MM-DD') : '-' },
  ];

  const apColumns = [
    { title: '应付编号', dataIndex: 'ap_no', key: 'ap_no', width: 160 },
    { title: '费用类型', dataIndex: 'fee_type', key: 'fee_type', width: 100 },
    { title: '金额', dataIndex: 'amount', key: 'amount', width: 120,
      render: (v: number) => `¥${Number(v).toLocaleString()}` },
    { title: '合同价', dataIndex: 'contract_price', key: 'contract_price', width: 120,
      render: (v: number) => v ? `¥${Number(v).toLocaleString()}` : '-' },
    { title: '状态', dataIndex: 'status', key: 'status', width: 90,
      render: (v: string) => <Tag color={statusColor[v] || 'default'}>{statusName[v] || v}</Tag> },
    { title: '到期日', dataIndex: 'due_date', key: 'due_date', width: 120,
      render: (v: string) => v ? dayjs(v).format('YYYY-MM-DD') : '-' },
  ];

  return (
    <div>
      <Card style={{ marginBottom: 16 }}>
        <Row gutter={16} align="middle">
          <Col flex="auto">
            <Input.Search
              placeholder="输入业务编号（如 CL2024060100001IM）"
              enterButton={<><SearchOutlined /> 查询</>}
              size="large"
              value={businessNo}
              onChange={e => setBusinessNo(e.target.value)}
              onSearch={handleSearch}
              loading={loading}
            />
          </Col>
        </Row>
      </Card>

      {loading && <div style={{ textAlign: 'center', padding: 60 }}><Spin size="large" /></div>}

      {!loading && data && (
        <>
          <Row gutter={[16, 16]} style={{ marginBottom: 16 }}>
            <Col xs={24} sm={8}>
              <Card><Statistic title="总应收" value={data.total_receivable} prefix="¥" valueStyle={{ color: '#1890ff' }} precision={2} /></Card>
            </Col>
            <Col xs={24} sm={8}>
              <Card><Statistic title="总应付" value={data.total_payable} prefix="¥" valueStyle={{ color: '#ff4d4f' }} precision={2} /></Card>
            </Col>
            <Col xs={24} sm={8}>
              <Card><Statistic title="差额" value={data.balance} prefix={data.balance >= 0 ? <ArrowUpOutlined /> : <ArrowDownOutlined />} valueStyle={{ color: data.balance >= 0 ? '#52c41a' : '#ff4d4f' }} precision={2} /></Card>
            </Col>
          </Row>

          <Card title={`应收账款明细 — ${data.business_no}（${data.receivable_count}笔）`} style={{ marginBottom: 16 }}>
            <Table columns={arColumns} dataSource={data.receivables || []} rowKey="ar_no" pagination={false} size="middle" />
          </Card>

          <Card title={`应付账款明细（${data.payable_count}笔）`}>
            <Table columns={apColumns} dataSource={data.payables || []} rowKey="ap_no" pagination={false} size="middle" />
          </Card>
        </>
      )}

      {!loading && !data && (
        <Card><div style={{ textAlign: 'center', padding: 40, color: '#999' }}>输入业务编号查询结算总览</div></Card>
      )}
    </div>
  );
};

export default SettlementOverview;
