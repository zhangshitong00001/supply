import React from 'react';
import { Card, Row, Col, Button, message, Descriptions, Tag, Space, Input, Form } from 'antd';
import { CloudSyncOutlined, ApiOutlined, RobotOutlined, DollarOutlined, SendOutlined } from '@ant-design/icons';
import api from '../../services/api';

const IntegrationManagement: React.FC = () => {
  const handleAction = async (action: string, endpoint: string, label: string) => {
    try {
      const res: any = await api.post(endpoint, {});
      message.success(`${label} — 执行成功`);
    } catch { message.error(`${label} — 执行失败`); }
  };

  return (
    <div>
      <Row gutter={[16, 16]}>
        {/* 海关集成 */}
        <Col xs={24} lg={12}>
          <Card title={<Space><CloudSyncOutlined /> 海关系统集成</Space>} style={{ marginBottom: 16 }}>
            <Descriptions column={1} size="small" bordered>
              <Descriptions.Item label="推送报关数据">
                <Button type="primary" icon={<SendOutlined />} onClick={() => handleAction('push', '/integration/customs/push-declaration', '推送报关数据')}>
                  执行推送
                </Button>
              </Descriptions.Item>
              <Descriptions.Item label="海关回调接收">
                <Button icon={<ApiOutlined />} onClick={() => message.info('海关回调URL: POST /integration/customs/callback')}>
                  查看回调地址
                </Button>
              </Descriptions.Item>
            </Descriptions>
          </Card>
        </Col>

        {/* 金蝶集成 */}
        <Col xs={24} lg={12}>
          <Card title={<Space><DollarOutlined /> 金蝶财务集成</Space>} style={{ marginBottom: 16 }}>
            <Descriptions column={1} size="small" bordered>
              <Descriptions.Item label="推送凭证">
                <Button type="primary" icon={<SendOutlined />} onClick={() => handleAction('push', '/integration/kingdee/push-voucher', '推送金蝶凭证')}>
                  执行推送
                </Button>
              </Descriptions.Item>
            </Descriptions>
          </Card>
        </Col>

        {/* AI 采集 */}
        <Col xs={24} lg={12}>
          <Card title={<Space><RobotOutlined /> AI 运价采集</Space>} style={{ marginBottom: 16 }}>
            <Descriptions column={1} size="small" bordered>
              <Descriptions.Item label="运价采集">
                <Button type="primary" icon={<RobotOutlined />} onClick={() => handleAction('freight', '/integration/ai/freight-collect', 'AI运价采集')}>
                  启动采集
                </Button>
              </Descriptions.Item>
              <Descriptions.Item label="船期更新">
                <Button icon={<CloudSyncOutlined />} onClick={() => handleAction('schedule', '/integration/ai/schedule-update', 'AI船期更新')}>
                  更新船期
                </Button>
              </Descriptions.Item>
              <Descriptions.Item label="汇率查询">
                <Button icon={<DollarOutlined />} onClick={async () => {
                  try {
                    const res: any = await api.get('/integration/ai/exchange-rate');
                    message.success(`汇率: ${JSON.stringify(res.data)}`);
                  } catch { message.error('查询失败'); }
                }}>
                  查询汇率
                </Button>
              </Descriptions.Item>
            </Descriptions>
          </Card>
        </Col>

        {/* 系统状态 */}
        <Col xs={24} lg={12}>
          <Card title={<Space><ApiOutlined /> 系统集成状态</Space>} style={{ marginBottom: 16 }}>
            <Descriptions column={1} size="small" bordered>
              <Descriptions.Item label="海关系统"><Tag color="green">在线</Tag></Descriptions.Item>
              <Descriptions.Item label="金蝶财务"><Tag color="green">在线</Tag></Descriptions.Item>
              <Descriptions.Item label="AI引擎"><Tag color="green">在线</Tag></Descriptions.Item>
              <Descriptions.Item label="API网关"><Tag color="green">正常</Tag> — https://120.77.10.212</Descriptions.Item>
            </Descriptions>
          </Card>
        </Col>
      </Row>
    </div>
  );
};

export default IntegrationManagement;
