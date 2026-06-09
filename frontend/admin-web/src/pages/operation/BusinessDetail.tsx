import React, { useEffect, useState } from 'react';
import { Card, Tabs, Descriptions, Tag, Button, Space, Row, Col, Table, Timeline, Spin, message, Typography } from 'antd';
import { ArrowLeftOutlined } from '@ant-design/icons';
import { useParams, useNavigate } from 'react-router-dom';
import dayjs from 'dayjs';
import api from '../../services/api';

const { Title } = Typography;

interface BusinessDetailData {
  business_no: string;
  customer_id: number;
  business_type: string;
  status: string;
  product_name: string;
  hs_code: string;
  quantity: number;
  unit: string;
  gross_weight: number;
  net_weight: number;
  volume: number;
  package_count: number;
  package_type: string;
  origin_country: string;
  destination_country: string;
  port_of_loading: string;
  port_of_discharge: string;
  remark: string;
  created_at: string;
  updated_at: string;
  international_transports: any[];
  domestic_transports: any[];
  customs_declarations: any[];
  warehouse_records: any[];
  certificate_records: any[];
  timeline: any[];
  attachments: any[];
}

const statusColorMap: Record<string, string> = {
  CREATED: 'default', IN_PROGRESS: 'processing', PENDING_CONFIRMATION: 'blue', ABNORMAL: 'error', COMPLETED: 'success', CANCELLED: 'default', ARCHIVED: 'default',
};
const statusNameMap: Record<string, string> = {
  CREATED: '已创建', IN_PROGRESS: '进行中', PENDING_CONFIRMATION: '待确认', ABNORMAL: '异常', COMPLETED: '已完成', CANCELLED: '已取消', ARCHIVED: '已归档',
};

const BusinessDetail: React.FC = () => {
  const { businessNo } = useParams<{ businessNo: string }>();
  const navigate = useNavigate();
  const [loading, setLoading] = useState(true);
  const [data, setData] = useState<BusinessDetailData | null>(null);

  useEffect(() => {
    if (!businessNo) return;
    (async () => {
      try {
        setLoading(true);
        const res: any = await api.get(`/business-orders/${businessNo}/detail`);
        setData(res.data || null);
      } catch { message.error('加载业务详情失败'); }
      finally { setLoading(false); }
    })();
  }, [businessNo]);

  if (loading) return <div style={{ textAlign: 'center', padding: 100 }}><Spin size="large" /></div>;
  if (!data) return <div style={{ textAlign: 'center', padding: 100 }}>业务单不存在</div>;

  const tabItems = [
    {
      key: 'basic', label: '基本信息',
      children: (
        <Descriptions bordered column={2} size="middle">
          <Descriptions.Item label="业务编号">{data.business_no}</Descriptions.Item>
          <Descriptions.Item label="客户ID">{data.customer_id || '-'}</Descriptions.Item>
          <Descriptions.Item label="业务类型">
            <Tag color={data.business_type === 'IMPORT' ? 'blue' : 'green'}>{data.business_type === 'IMPORT' ? '进口' : data.business_type === 'EXPORT' ? '出口' : data.business_type}</Tag>
          </Descriptions.Item>
          <Descriptions.Item label="状态">
            <Tag color={statusColorMap[data.status] || 'default'}>{statusNameMap[data.status] || data.status}</Tag>
          </Descriptions.Item>
          <Descriptions.Item label="产品名称">{data.product_name || '-'}</Descriptions.Item>
          <Descriptions.Item label="HS编码">{data.hs_code || '-'}</Descriptions.Item>
          <Descriptions.Item label="数量">{data.quantity || '-'} {data.unit || ''}</Descriptions.Item>
          <Descriptions.Item label="毛重">{data.gross_weight || '-'} kg</Descriptions.Item>
          <Descriptions.Item label="净重">{data.net_weight || '-'} kg</Descriptions.Item>
          <Descriptions.Item label="体积">{data.volume || '-'} m³</Descriptions.Item>
          <Descriptions.Item label="件数">{data.package_count || '-'} ({data.package_type || ''})</Descriptions.Item>
          <Descriptions.Item label="原产国">{data.origin_country || '-'}</Descriptions.Item>
          <Descriptions.Item label="目的国">{data.destination_country || '-'}</Descriptions.Item>
          <Descriptions.Item label="起运港">{data.port_of_loading || '-'}</Descriptions.Item>
          <Descriptions.Item label="目的港">{data.port_of_discharge || '-'}</Descriptions.Item>
          <Descriptions.Item label="备注" span={2}>{data.remark || '-'}</Descriptions.Item>
          <Descriptions.Item label="创建时间">{data.created_at ? dayjs(data.created_at).format('YYYY-MM-DD HH:mm:ss') : '-'}</Descriptions.Item>
          <Descriptions.Item label="更新时间">{data.updated_at ? dayjs(data.updated_at).format('YYYY-MM-DD HH:mm:ss') : '-'}</Descriptions.Item>
        </Descriptions>
      ),
    },
    {
      key: 'timeline', label: '操作时间线',
      children: data.timeline?.length ? (
        <Timeline items={data.timeline.map((t: any) => ({
          children: <div><Text strong>{t.node_type || t.node_status}</Text><br /><Text type="secondary">{t.created_at ? dayjs(t.created_at).format('YYYY-MM-DD HH:mm') : ''}  ·  {t.operator_name || ''}</Text></div>,
          color: t.node_status === 'ABNORMAL' ? 'red' : 'blue',
        }))} />
      ) : <p>暂无时间线数据</p>,
    },
    {
      key: 'transport', label: '运输信息',
      children: (
        <Row gutter={16}>
          <Col span={12}>
            <Card title="国际运输" size="small">
              {data.international_transports?.length ? data.international_transports.map((t: any, i: number) => (
                <Descriptions key={i} column={1} size="small" style={{ marginBottom: 8 }}>
                  <Descriptions.Item label="船名">{t.vessel_name || '-'}</Descriptions.Item>
                  <Descriptions.Item label="航次">{t.voyage_no || '-'}</Descriptions.Item>
                  <Descriptions.Item label="船公司">{t.carrier || '-'}</Descriptions.Item>
                  <Descriptions.Item label="ETD">{t.etd ? dayjs(t.etd).format('YYYY-MM-DD') : '-'}</Descriptions.Item>
                  <Descriptions.Item label="ETA">{t.eta ? dayjs(t.eta).format('YYYY-MM-DD') : '-'}</Descriptions.Item>
                  <Descriptions.Item label="箱号">{t.container_no || '-'}</Descriptions.Item>
                </Descriptions>
              )) : <p>暂无国际运输信息</p>}
            </Card>
          </Col>
          <Col span={12}>
            <Card title="国内运输" size="small">
              {data.domestic_transports?.length ? data.domestic_transports.map((t: any, i: number) => (
                <Descriptions key={i} column={1} size="small" style={{ marginBottom: 8 }}>
                  <Descriptions.Item label="车牌号">{t.vehicle_plate || '-'}</Descriptions.Item>
                  <Descriptions.Item label="司机">{t.driver_name || '-'}</Descriptions.Item>
                </Descriptions>
              )) : <p>暂无国内运输信息</p>}
            </Card>
          </Col>
        </Row>
      ),
    },
  ];

  return (
    <div>
      <Space style={{ marginBottom: 16 }}>
        <Button icon={<ArrowLeftOutlined />} onClick={() => navigate(-1)}>返回</Button>
      </Space>
      <Card title={`业务详情 - ${data.business_no}`}>
        <Tabs items={tabItems} />
      </Card>
    </div>
  );
};

export default BusinessDetail;
