import React from 'react';
import { useParams } from 'react-router-dom';
import { Card, Descriptions, Tag, Table, Space, Button, Tabs } from 'antd';
import { ArrowLeftOutlined } from '@ant-design/icons';
import { useNavigate } from 'react-router-dom';
import dayjs from 'dayjs';

interface Address {
  key: string;
  type: string;
  address: string;
  contactPerson: string;
  contactPhone: string;
  isDefault: boolean;
}

const mockAddresses: Address[] = [
  {
    key: '1',
    type: '注册地址',
    address: '深圳市南山区科技园南路18号',
    contactPerson: '张伟',
    contactPhone: '13800138001',
    isDefault: true,
  },
  {
    key: '2',
    type: '收货地址',
    address: '深圳市宝安区福永街道福园一路88号保税仓',
    contactPerson: '张伟',
    contactPhone: '13800138001',
    isDefault: false,
  },
  {
    key: '3',
    type: '发票地址',
    address: '深圳市南山区科技园南路18号财务部',
    contactPerson: '李会计',
    contactPhone: '13800138011',
    isDefault: false,
  },
];

const addressColumns = [
  { title: '地址类型', dataIndex: 'type', key: 'type', width: 100 },
  { title: '详细地址', dataIndex: 'address', key: 'address' },
  { title: '联系人', dataIndex: 'contactPerson', key: 'contactPerson', width: 100 },
  { title: '联系电话', dataIndex: 'contactPhone', key: 'contactPhone', width: 130 },
  {
    title: '默认',
    dataIndex: 'isDefault',
    key: 'isDefault',
    width: 80,
    render: (val: boolean) => (val ? <Tag color="blue">默认</Tag> : '-'),
  },
];

const CustomerDetail: React.FC = () => {
  const { id } = useParams<{ id: string }>();
  const navigate = useNavigate();

  const tabItems = [
    {
      key: 'basic',
      label: '基本信息',
      children: (
        <Descriptions bordered column={2} size="middle">
          <Descriptions.Item label="客户编号">CUS20260001</Descriptions.Item>
          <Descriptions.Item label="客户等级">
            <Tag color="red">A级</Tag>
          </Descriptions.Item>
          <Descriptions.Item label="中文名称">
            深圳锐科电子科技有限公司
          </Descriptions.Item>
          <Descriptions.Item label="英文名称">
            Shenzhen Ruike Electronic Technology Co., Ltd.
          </Descriptions.Item>
          <Descriptions.Item label="联系人">张伟</Descriptions.Item>
          <Descriptions.Item label="联系电话">13800138001</Descriptions.Item>
          <Descriptions.Item label="邮箱">zhangwei@ruike.com</Descriptions.Item>
          <Descriptions.Item label="业务范围">电子元器件进口</Descriptions.Item>
          <Descriptions.Item label="状态">
            <Tag color="success">活跃</Tag>
          </Descriptions.Item>
          <Descriptions.Item label="创建时间">
            {dayjs('2026-01-15 09:30:00').format('YYYY-MM-DD HH:mm:ss')}
          </Descriptions.Item>
          <Descriptions.Item label="地址" span={2}>
            深圳市南山区科技园南路18号
          </Descriptions.Item>
          <Descriptions.Item label="备注" span={2}>
            长期合作客户，信用良好
          </Descriptions.Item>
        </Descriptions>
      ),
    },
    {
      key: 'addresses',
      label: '地址管理',
      children: (
        <Table
          columns={addressColumns}
          dataSource={mockAddresses}
          pagination={false}
        />
      ),
    },
    {
      key: 'orders',
      label: '相关业务单',
      children: <p>业务单列表 (待接入后端数据)</p>,
    },
  ];

  return (
    <div>
      <Space style={{ marginBottom: 16 }}>
        <Button
          icon={<ArrowLeftOutlined />}
          onClick={() => navigate('/data/customers')}
        >
          返回列表
        </Button>
      </Space>
      <Card title={`客户详情 - ${id ? 'CUS20260001' : ''}`}>
        <Tabs items={tabItems} />
      </Card>
    </div>
  );
};

export default CustomerDetail;
