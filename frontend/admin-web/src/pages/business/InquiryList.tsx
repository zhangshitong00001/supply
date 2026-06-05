import React, { useRef } from 'react';
import ProTable, { ProColumns, ActionType } from '@ant-design/pro-table';
import { Button, Tag, message, Space } from 'antd';
import { PlusOutlined } from '@ant-design/icons';
import dayjs from 'dayjs';

interface InquiryItem {
  id: number;
  inquiryNo: string;
  customerName: string;
  productName: string;
  quantity: string;
  targetPrice: string;
  status: string;
  createdBy: string;
  createdAt: string;
}

const mockInquiries: InquiryItem[] = [
  { id: 1, inquiryNo: 'INQ20260601001', customerName: '深圳锐科电子科技有限公司', productName: '集成电路IC芯片', quantity: '5000个', targetPrice: 'CNY 2.50', status: '待回复', createdBy: '张业务', createdAt: '2026-06-01 09:30:00' },
  { id: 2, inquiryNo: 'INQ20260601002', customerName: '广州鑫达贸易有限公司', productName: 'LED灯珠组件', quantity: '10000个', targetPrice: 'CNY 0.85', status: '报价中', createdBy: '李业务', createdAt: '2026-06-01 10:15:00' },
  { id: 3, inquiryNo: 'INQ20260531001', customerName: '上海华仪电子有限公司', productName: '精密传感器模块', quantity: '200套', targetPrice: 'CNY 850.00', status: '已回复', createdBy: '王业务', createdAt: '2026-05-31 14:00:00' },
  { id: 4, inquiryNo: 'INQ20260531002', customerName: '北京中科创新科技有限公司', productName: '实验室分析仪器', quantity: '5台', targetPrice: 'CNY 150,000.00', status: '已转报价', createdBy: '赵业务', createdAt: '2026-05-31 11:30:00' },
  { id: 5, inquiryNo: 'INQ20260530001', customerName: '东莞伟创塑胶制品有限公司', productName: 'ABS塑胶原料', quantity: '20吨', targetPrice: 'CNY 12,500.00', status: '待回复', createdBy: '张业务', createdAt: '2026-05-30 08:00:00' },
  { id: 6, inquiryNo: 'INQ20260529001', customerName: '成都天马微电子有限公司', productName: 'LCD显示面板', quantity: '3000片', targetPrice: 'CNY 180.00', status: '已回复', createdBy: '李业务', createdAt: '2026-05-29 15:45:00' },
  { id: 7, inquiryNo: 'INQ20260528001', customerName: '杭州海康威视数字技术股份有限公司', productName: '监控摄像头模组', quantity: '800个', targetPrice: 'CNY 320.00', status: '报价中', createdBy: '王业务', createdAt: '2026-05-28 13:00:00' },
  { id: 8, inquiryNo: 'INQ20260527001', customerName: '武汉烽火通信科技有限公司', productName: '光纤收发器', quantity: '1500对', targetPrice: 'CNY 450.00', status: '已转报价', createdBy: '赵业务', createdAt: '2026-05-27 10:30:00' },
];

const statusMap: Record<string, { color: string; text: string }> = {
  '待回复': { color: 'blue', text: '待回复' },
  '报价中': { color: 'processing', text: '报价中' },
  '已回复': { color: 'success', text: '已回复' },
  '已转报价': { color: 'purple', text: '已转报价' },
};

const InquiryList: React.FC = () => {
  const actionRef = useRef<ActionType>();

  const columns: ProColumns<InquiryItem>[] = [
    { title: '询价编号', dataIndex: 'inquiryNo', key: 'inquiryNo', width: 160, search: false },
    { title: '客户名称', dataIndex: 'customerName', key: 'customerName', ellipsis: true },
    { title: '产品名称', dataIndex: 'productName', key: 'productName', ellipsis: true },
    { title: '数量', dataIndex: 'quantity', key: 'quantity', width: 100, search: false },
    { title: '目标价格', dataIndex: 'targetPrice', key: 'targetPrice', width: 130, search: false },
    {
      title: '状态', dataIndex: 'status', key: 'status', width: 100,
      valueType: 'select',
      valueEnum: { '待回复': { text: '待回复' }, '报价中': { text: '报价中' }, '已回复': { text: '已回复' }, '已转报价': { text: '已转报价' } },
      render: (_, record) => <Tag color={statusMap[record.status]?.color}>{record.status}</Tag>,
    },
    { title: '创建人', dataIndex: 'createdBy', key: 'createdBy', width: 90, search: false },
    { title: '创建时间', dataIndex: 'createdAt', key: 'createdAt', width: 170, search: false, render: (_, record) => dayjs(record.createdAt).format('YYYY-MM-DD HH:mm') },
    {
      title: '操作', key: 'action', width: 160, search: false,
      render: (_, record) => (
        <Space>
          <a onClick={() => message.info('回复询价')}>回复</a>
          <a onClick={() => message.info('转报价')}>转报价</a>
        </Space>
      ),
    },
  ];

  return (
    <ProTable<InquiryItem>
      headerTitle="询价列表"
      actionRef={actionRef}
      rowKey="id"
      search={{ labelWidth: 'auto' }}
      toolBarRender={() => [<Button key="create" type="primary" icon={<PlusOutlined />} onClick={() => message.info('新建询价')}>新建询价</Button>]}
      request={async (params) => {
        let data = [...mockInquiries];
        if (params.customerName) data = data.filter((item) => item.customerName.includes(params.customerName as string));
        if (params.status) data = data.filter((item) => item.status === params.status);
        const page = (params.current || 1) - 1;
        return { data: data.slice(page * (params.pageSize || 10), (page + 1) * (params.pageSize || 10)), total: data.length, success: true };
      }}
      columns={columns}
      pagination={{ pageSize: 10 }}
    />
  );
};

export default InquiryList;
