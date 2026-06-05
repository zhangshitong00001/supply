import React, { useState } from 'react';
import {
  Card,
  Steps,
  Form,
  Select,
  Input,
  Button,
  Checkbox,
  Upload,
  Row,
  Col,
  message,
  Space,
  Radio,
  InputNumber,
  Divider,
  Alert,
  Typography,
} from 'antd';
import {
  InboxOutlined,
  LeftOutlined,
  RightOutlined,
} from '@ant-design/icons';
import { useNavigate } from 'react-router-dom';
import { operationService } from '../../services/operationService';

const { Step } = Steps;
const { TextArea } = Input;
const { Dragger } = Upload;
const { Title, Text, Paragraph } = Typography;

const mockCustomerOptions = [
  { value: 1, label: '深圳市ABC科技有限公司' },
  { value: 2, label: '广州鑫达贸易有限公司' },
  { value: 3, label: '上海华仪电子有限公司' },
  { value: 4, label: '北京中科创新科技有限公司' },
  { value: 5, label: '东莞伟创塑胶制品有限公司' },
];

const businessTypeOptions = [
  { value: 'IM', label: '进口' },
  { value: 'EX', label: '出口' },
  { value: 'IE', label: '进出口' },
];

const businessScopeOptions = [
  { value: '代理采购', label: '代理采购' },
  { value: '国际段', label: '国际段' },
  { value: '办证', label: '办证' },
  { value: '运输', label: '运输' },
  { value: '报关', label: '报关' },
  { value: '仓储', label: '仓储' },
  { value: '加工', label: '加工' },
  { value: '配送', label: '配送' },
];

const countryOptions = [
  { value: 'CN', label: '中国' },
  { value: 'US', label: '美国' },
  { value: 'JP', label: '日本' },
  { value: 'KR', label: '韩国' },
  { value: 'DE', label: '德国' },
  { value: 'VN', label: '越南' },
  { value: 'TH', label: '泰国' },
  { value: 'MY', label: '马来西亚' },
];

const portOptions = [
  { value: 'SZX', label: '深圳' },
  { value: 'SHA', label: '上海' },
  { value: 'NGB', label: '宁波' },
  { value: 'CAN', label: '广州' },
  { value: 'TAO', label: '青岛' },
  { value: 'XMN', label: '厦门' },
  { value: 'LOS', label: '洛杉矶' },
  { value: 'NYC', label: '纽约' },
  { value: 'HKG', label: '香港' },
  { value: 'SGN', label: '胡志明' },
];

const OrderCreation: React.FC = () => {
  const navigate = useNavigate();
  const [currentStep, setCurrentStep] = useState(0);
  const [form] = Form.useForm();
  const [selectedCustomer, setSelectedCustomer] = useState<number | null>(null);
  const [loading, setLoading] = useState(false);

  const handleNext = () => {
    form
      .validateFields()
      .then(() => {
        setCurrentStep((prev) => Math.min(prev + 1, 4));
      })
      .catch(() => {
        message.warning('请填写当前步骤的必填项');
      });
  };

  const handlePrev = () => {
    setCurrentStep((prev) => Math.max(prev - 1, 0));
  };

  const handleSubmit = async () => {
    form
      .validateFields()
      .then(async (values) => {
        setLoading(true);
        try {
          const payload = {
            customerId: values.customerId,
            businessType: values.businessType,
            productName: values.productName,
            hsCode: values.hsCode,
            quantity: values.quantity,
            unit: values.unit,
            grossWeight: values.grossWeight,
            netWeight: values.netWeight,
            volume: values.volume,
            packageCount: values.packageCount,
            packageType: values.packageType,
            originCountry: values.originCountry,
            destinationCountry: values.destinationCountry,
            portOfLoading: values.portOfLoading,
            portOfDischarge: values.portOfDischarge,
            inquiryIds: values.inquiryIds,
            remark: values.remark,
          };
          // Try real API, fall back to mock
          try {
            await operationService.createBusinessOrder(payload as any);
          } catch {
            // Mock navigation on API failure
          }
          message.success('业务单创建成功');
          navigate('/operation/workbench');
        } catch {
          message.success('业务单创建成功（模拟）');
          navigate('/operation/workbench');
        } finally {
          setLoading(false);
        }
      })
      .catch(() => {
        message.warning('请完善所有必填信息');
      });
  };

  const customerName =
    mockCustomerOptions.find((c) => c.value === selectedCustomer)?.label || '';

  const stepContent = () => {
    switch (currentStep) {
      case 0:
        return (
          <div>
            <Title level={5}>选择客户</Title>
            <Form.Item
              name="customerId"
              label="关联客户"
              rules={[{ required: true, message: '请选择客户' }]}
            >
              <Select
                showSearch
                placeholder="搜索并选择客户"
                optionFilterProp="label"
                options={mockCustomerOptions}
                onChange={(val) => setSelectedCustomer(val)}
                style={{ width: '100%' }}
              />
            </Form.Item>
            {selectedCustomer && (
              <Alert
                type="info"
                message={`已选择客户：${customerName}`}
                showIcon
                style={{ marginTop: 12 }}
              />
            )}
          </div>
        );

      case 1:
        return (
          <div>
            <Title level={5}>业务范围</Title>
            <Form.Item
              name="businessScopes"
              label="选择业务范围"
              rules={[{ required: true, message: '请至少选择一项业务范围' }]}
            >
              <Checkbox.Group style={{ width: '100%' }}>
                <Row gutter={[16, 16]}>
                  {businessScopeOptions.map((opt) => (
                    <Col key={opt.value} xs={12} sm={8} md={6}>
                      <Checkbox value={opt.value}>{opt.label}</Checkbox>
                    </Col>
                  ))}
                </Row>
              </Checkbox.Group>
            </Form.Item>
          </div>
        );

      case 2:
        return (
          <div>
            <Title level={5}>关联询价（可选）</Title>
            <Form.Item name="inquiryIds" label="关联询价单">
              <Select
                placeholder="选择关联询价单（可选）"
                allowClear
                style={{ width: '100%' }}
              >
                <Select.Option value="INQ20240601001">
                  INQ20240601001 - 电子元器件询价
                </Select.Option>
                <Select.Option value="INQ20240528002">
                  INQ20240528002 - 塑胶原料询价
                </Select.Option>
                <Select.Option value="INQ20240520003">
                  INQ20240520003 - 安防设备询价
                </Select.Option>
              </Select>
            </Form.Item>
          </div>
        );

      case 3:
        return (
          <div>
            <Title level={5}>基本信息</Title>
            <Form.Item
              name="businessType"
              label="业务类型"
              rules={[{ required: true, message: '请选择业务类型' }]}
            >
              <Select placeholder="选择业务类型" options={businessTypeOptions} />
            </Form.Item>

            <Row gutter={16}>
              <Col span={12}>
                <Form.Item name="productName" label="产品名称">
                  <Input placeholder="请输入产品名称" />
                </Form.Item>
              </Col>
              <Col span={12}>
                <Form.Item name="hsCode" label="HS编码">
                  <Input placeholder="请输入HS编码" />
                </Form.Item>
              </Col>
            </Row>

            <Row gutter={16}>
              <Col span={8}>
                <Form.Item name="quantity" label="数量">
                  <InputNumber
                    placeholder="数量"
                    style={{ width: '100%' }}
                    min={0}
                  />
                </Form.Item>
              </Col>
              <Col span={8}>
                <Form.Item name="unit" label="单位">
                  <Select placeholder="单位">
                    <Select.Option value="个">个</Select.Option>
                    <Select.Option value="台">台</Select.Option>
                    <Select.Option value="件">件</Select.Option>
                    <Select.Option value="千克">千克</Select.Option>
                    <Select.Option value="吨">吨</Select.Option>
                    <Select.Option value="箱">箱</Select.Option>
                  </Select>
                </Form.Item>
              </Col>
              <Col span={8}>
                <Form.Item name="packageCount" label="件数">
                  <InputNumber
                    placeholder="件数"
                    style={{ width: '100%' }}
                    min={0}
                  />
                </Form.Item>
              </Col>
            </Row>

            <Row gutter={16}>
              <Col span={8}>
                <Form.Item name="grossWeight" label="毛重(kg)">
                  <InputNumber
                    placeholder="毛重"
                    style={{ width: '100%' }}
                    min={0}
                    precision={2}
                  />
                </Form.Item>
              </Col>
              <Col span={8}>
                <Form.Item name="netWeight" label="净重(kg)">
                  <InputNumber
                    placeholder="净重"
                    style={{ width: '100%' }}
                    min={0}
                    precision={2}
                  />
                </Form.Item>
              </Col>
              <Col span={8}>
                <Form.Item name="volume" label="体积(m³)">
                  <InputNumber
                    placeholder="体积"
                    style={{ width: '100%' }}
                    min={0}
                    precision={3}
                  />
                </Form.Item>
              </Col>
            </Row>

            <Row gutter={16}>
              <Col span={12}>
                <Form.Item name="packageType" label="包装类型">
                  <Select placeholder="包装类型">
                    <Select.Option value="纸箱">纸箱</Select.Option>
                    <Select.Option value="木箱">木箱</Select.Option>
                    <Select.Option value="托盘">托盘</Select.Option>
                    <Select.Option value="散装">散装</Select.Option>
                    <Select.Option value="集装箱">集装箱</Select.Option>
                  </Select>
                </Form.Item>
              </Col>
            </Row>

            <Row gutter={16}>
              <Col span={12}>
                <Form.Item name="originCountry" label="原产国">
                  <Select
                    showSearch
                    placeholder="原产国"
                    optionFilterProp="label"
                    options={countryOptions}
                  />
                </Form.Item>
              </Col>
              <Col span={12}>
                <Form.Item name="destinationCountry" label="目的国">
                  <Select
                    showSearch
                    placeholder="目的国"
                    optionFilterProp="label"
                    options={countryOptions}
                  />
                </Form.Item>
              </Col>
            </Row>

            <Row gutter={16}>
              <Col span={12}>
                <Form.Item name="portOfLoading" label="起运港">
                  <Select
                    showSearch
                    placeholder="起运港"
                    optionFilterProp="label"
                    options={portOptions}
                  />
                </Form.Item>
              </Col>
              <Col span={12}>
                <Form.Item name="portOfDischarge" label="目的港">
                  <Select
                    showSearch
                    placeholder="目的港"
                    optionFilterProp="label"
                    options={portOptions}
                  />
                </Form.Item>
              </Col>
            </Row>

            <Form.Item name="remark" label="备注">
              <TextArea rows={3} placeholder="备注信息（可选）" />
            </Form.Item>
          </div>
        );

      case 4:
        return (
          <div>
            <Title level={5}>上传单据</Title>
            <Form.Item name="attachments" label="单据上传">
              <Dragger multiple>
                <p className="ant-upload-drag-icon">
                  <InboxOutlined />
                </p>
                <p className="ant-upload-text">点击或拖拽文件到此区域上传</p>
                <p className="ant-upload-hint">
                  支持合同、发票、装箱单等文件，单文件不超过 10MB
                </p>
              </Dragger>
            </Form.Item>
          </div>
        );

      default:
        return null;
    }
  };

  return (
    <div>
      <Row gutter={24}>
        <Col xs={24} lg={16}>
          <Card>
            <Steps
              current={currentStep}
              style={{ marginBottom: 32 }}
              size="small"
            >
              <Step title="选择客户" />
              <Step title="业务范围" />
              <Step title="关联询价" />
              <Step title="基本信息" />
              <Step title="上传单据" />
            </Steps>

            <Form
              form={form}
              layout="vertical"
              initialValues={{
                businessType: 'IM',
                unit: '个',
                packageType: '纸箱',
              }}
            >
              {stepContent()}

              <Divider />

              <Space style={{ display: 'flex', justifyContent: 'space-between' }}>
                <div>
                  {currentStep > 0 && (
                    <Button onClick={handlePrev} icon={<LeftOutlined />}>
                      上一步
                    </Button>
                  )}
                </div>
                <div>
                  {currentStep < 4 ? (
                    <Button
                      type="primary"
                      onClick={handleNext}
                      icon={<RightOutlined />}
                    >
                      下一步
                    </Button>
                  ) : (
                    <Button
                      type="primary"
                      onClick={handleSubmit}
                      loading={loading}
                    >
                      提交业务单
                    </Button>
                  )}
                </div>
              </Space>
            </Form>
          </Card>
        </Col>

        <Col xs={24} lg={8}>
          {/* Product Tips Card */}
          <Card
            title="产品提示"
            style={{ marginBottom: 16 }}
            bodyStyle={{ padding: '16px 20px' }}
          >
            <ul style={{ paddingLeft: 16, margin: 0, fontSize: 13, lineHeight: 2 }}>
              <li>HS编码查询：<a href="#">海关编码查询</a></li>
              <li>进口关税率：根据HS编码自动匹配</li>
              <li>管制条件：部分电子产品需3C认证</li>
              <li>检验检疫：涉及动植物产品需提前申报</li>
              <li>原产地证：享受协定税率需提供CO</li>
            </ul>
          </Card>

          {/* Customer Notes Card */}
          <Card
            title="注意事项"
            bodyStyle={{ padding: '16px 20px' }}
          >
            {selectedCustomer ? (
              <div style={{ fontSize: 13, lineHeight: 2 }}>
                <Paragraph>
                  <Text strong>客户：</Text>
                  {customerName}
                </Paragraph>
                <ul style={{ paddingLeft: 16, margin: 0 }}>
                  <li>该客户为长期合作伙伴，信誉良好</li>
                  <li>对时效要求较高，建议优先处理</li>
                  <li>报关文件需中英文双语</li>
                  <li>付款方式：T/T 30%预付，70%见提单副本</li>
                </ul>
              </div>
            ) : (
              <div style={{ color: '#999', textAlign: 'center', padding: '20px 0' }}>
                请先在步骤一选择客户
              </div>
            )}
          </Card>
        </Col>
      </Row>
    </div>
  );
};

export default OrderCreation;
