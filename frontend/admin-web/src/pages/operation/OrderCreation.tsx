import React, { useEffect, useState } from 'react';
import { Card, Steps, Form, Select, Input, Button, Row, Col, message, Space, InputNumber, Divider, Typography } from 'antd';
import { LeftOutlined, RightOutlined } from '@ant-design/icons';
import { useNavigate } from 'react-router-dom';
import api from '../../services/api';

const { Step } = Steps;
const { TextArea } = Input;
const { Title, Text } = Typography;

const OrderCreation: React.FC = () => {
  const [current, setCurrent] = useState(0);
  const [loading, setLoading] = useState(false);
  const [customers, setCustomers] = useState<any[]>([]);
  const [form] = Form.useForm();
  const navigate = useNavigate();

  useEffect(() => {
    (async () => {
      try {
        const res: any = await api.get('/customers', { params: { size: 100 } });
        setCustomers((res.data?.content || []).map((c: any) => ({ value: c.id, label: c.name_cn })));
      } catch { /* keep empty */ }
    })();
  }, []);

  const next = async () => {
    try {
      await form.validateFields();
      setCurrent(current + 1);
    } catch { /* validation failed */ }
  };

  const handleSubmit = async () => {
    try {
      const values = await form.validateFields();
      setLoading(true);
      const res: any = await api.post('/business-orders', values);
      message.success(`业务单创建成功: ${res.data?.business_no || ''}`);
      navigate('/operation/workbench');
    } catch (err: any) {
      if (err?.errorFields) return;
      message.error(err?.response?.data?.message || '创建失败');
    } finally { setLoading(false); }
  };

  const steps = [
    {
      title: '基本信息',
      content: (
        <Row gutter={24}>
          <Col span={12}>
            <Form.Item name="customer_id" label="客户" rules={[{ required: true }]}>
              <Select placeholder="选择客户" showSearch optionFilterProp="label" options={customers} />
            </Form.Item>
          </Col>
          <Col span={12}>
            <Form.Item name="business_type" label="业务类型" rules={[{ required: true }]}>
              <Select options={[{ value: 'IMPORT', label: '进口' }, { value: 'EXPORT', label: '出口' }, { value: 'AGENT_PURCHASE', label: '代采' }]} />
            </Form.Item>
          </Col>
          <Col span={24}>
            <Form.Item name="remark" label="备注"><TextArea rows={3} /></Form.Item>
          </Col>
        </Row>
      ),
    },
    {
      title: '货物信息',
      content: (
        <Row gutter={24}>
          <Col span={12}>
            <Form.Item name="product_name" label="产品名称" rules={[{ required: true }]}>
              <Input placeholder="如：集成电路IC芯片" /></Form.Item>
          </Col>
          <Col span={12}>
            <Form.Item name="hs_code" label="HS编码"><Input placeholder="如：8542.3100" /></Form.Item>
          </Col>
          <Col span={6}>
            <Form.Item name="quantity" label="数量" rules={[{ required: true }]}>
              <InputNumber min={1} style={{ width: '100%' }} /></Form.Item>
          </Col>
          <Col span={6}>
            <Form.Item name="unit" label="单位"><Input placeholder="如：个、箱、kg" /></Form.Item>
          </Col>
          <Col span={6}>
            <Form.Item name="gross_weight" label="毛重(kg)"><InputNumber min={0} style={{ width: '100%' }} /></Form.Item>
          </Col>
          <Col span={6}>
            <Form.Item name="volume" label="体积(m³)"><InputNumber min={0} style={{ width: '100%' }} /></Form.Item>
          </Col>
          <Col span={12}>
            <Form.Item name="package_type" label="包装类型"><Input placeholder="如：纸箱、木箱" /></Form.Item>
          </Col>
          <Col span={12}>
            <Form.Item name="package_count" label="件数"><InputNumber min={1} style={{ width: '100%' }} /></Form.Item>
          </Col>
        </Row>
      ),
    },
    {
      title: '物流信息',
      content: (
        <Row gutter={24}>
          <Col span={12}>
            <Form.Item name="origin_country" label="原产国"><Input placeholder="如：韩国" /></Form.Item>
          </Col>
          <Col span={12}>
            <Form.Item name="destination_country" label="目的国"><Input placeholder="如：中国" /></Form.Item>
          </Col>
          <Col span={12}>
            <Form.Item name="port_of_loading" label="起运港"><Input placeholder="如：釜山" /></Form.Item>
          </Col>
          <Col span={12}>
            <Form.Item name="port_of_discharge" label="目的港"><Input placeholder="如：深圳" /></Form.Item>
          </Col>
        </Row>
      ),
    },
  ];

  return (
    <div>
      <Card style={{ marginBottom: 16 }}>
        <Title level={5}>新建业务单</Title>
      </Card>
      <Card>
        <Steps current={current} style={{ marginBottom: 32 }}>
          {steps.map(s => <Step key={s.title} title={s.title} />)}
        </Steps>
        <div style={{ minHeight: 200 }}>{steps[current].content}</div>
        <Divider />
        <Space style={{ float: 'right' }}>
          {current > 0 && <Button icon={<LeftOutlined />} onClick={() => setCurrent(current - 1)}>上一步</Button>}
          {current < steps.length - 1 && <Button type="primary" icon={<RightOutlined />} onClick={next}>下一步</Button>}
          {current === steps.length - 1 && (
            <Button type="primary" loading={loading} onClick={handleSubmit}>提交创建</Button>
          )}
        </Space>
      </Card>
    </div>
  );
};

export default OrderCreation;
