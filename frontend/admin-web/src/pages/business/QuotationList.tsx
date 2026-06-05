import React, { useRef } from 'react';
import ProTable, { ProColumns, ActionType } from '@ant-design/pro-table';
import { Button, Tag, message, Space } from 'antd';
import { PlusOutlined } from '@ant-design/icons';
import dayjs from 'dayjs';

interface QuotationItem {
  id: number;
  quotationNo: string;
  customerName: string;
  productName: string;
  totalAmount: string;
  currency: string;
  validUntil: string;
  status: string;
  createdBy: string;
  createdAt: string;
}

const mockQuotations: QuotationItem[] = [
  { id: 1, quotationNo: 'QTN20260601001', customerName: '深圳锐科电子科技有限公司', productName: '集成电路IC芯片', totalAmount: '13,750.00', currency: 'CNY', validUntil: '2026-06-15', status: '待确认', createdBy: '张业务', createdAt: '2026-06-01 14:00:00' },
  { id: 2, quotationNo: 'QTN20260601002', customerName: '广州鑫达贸易有限公司', productName: 'LED灯珠组件', totalAmount: '9,350.00', currency: 'CNY', validUntil: '2026-06-20', status: '已确认', createdBy: '李业务', createdAt: '2026-06-01 15:30:00' },
  { id: 3, quotationNo: 'QTN20260531001', customerName: '上海华仪电子有限公司', productName: '精密传感器模块', totalAmount: '187,000.00', currency: 'CNY', validUntil: '2026-06-10', status: '已确认', createdBy: '王业务', createdAt: '2026-05-31 16:00:00' },
  { id: 4, quotationNo: 'QTN20260531002', customerName: '北京中科创新科技有限公司', productName: '实验室分析仪器', totalAmount: '825,000.00', currency: 'CNY', validUntil: '2026-06-25', status: '待确认', createdBy: '赵业务', createdAt: '2026-05-31 14:30:00' },
  { id: 5, quotationNo: 'QTN20260530001', customerName: '杭州海康威视数字技术股份有限公司', productName: '监控摄像头模组', totalAmount: '281,600.00', currency: 'CNY', validUntil: '2026-06-05', status: '已过期', createdBy: '王业务', createdAt: '2026-05-30 09:00:00' },
  { id: 6, quotationNo: 'QTN20260529001', customerName: '武汉烽火通信科技有限公司', productName: '光纤收发器', totalAmount: '742,500.00', currency: 'CNY', validUntil: '2026-06-30', status: '已确认', createdBy: '赵业务', createdAt: '2026-05-29 11:00:00' },
  { id: 7, quotationNo: 'QTN20260528001', customerName: '成都天马微电子有限公司', productName: 'LCD显示面板', totalAmount: '594,000.00', currency: 'CNY', validUntil: '2026-06-12', status: '待确认', createdBy: '李业务', createdAt: '2026-05-28 16:30:00' },
];

const statusMap: Record<string, { color: string; text: string }> = {
  '待确认': { color: 'blue', text: '待确认' },
  '已确认': { color: 'success', text: '已确认' },
  '已过期': { color: 'default', text: '已过期' },
};

const QuotationList: React.FC = () => {
  const actionRef = useRef<ActionType>();

  const columns: ProColumns<QuotationItem>[] = [
    { title: '报价编号', dataIndex: 'quotationNo', key: 'quotationNo', width: 160, search: false },
    { title: '客户名称', dataIndex: 'customerName', key: 'customerName', ellipsis: true },
    { title: '产品名称', dataIndex: 'productName', key: 'productName', ellipsis: true },
    { title: '总金额', dataIndex: 'totalAmount', key: 'totalAmount', width: 120, search: false },
    { title: '有效期至', dataIndex: 'validUntil', key: 'validUntil', width: 120, search: false, render: (_, record) => dayjs(record.validUntil).format('YYYY-MM-DD') },
    {
      title: '状态', dataIndex: 'status', key: 'status', width: 90,
      valueType: 'select',
      valueEnum: { '待确认': { text: '待确认' }, '已确认': { text: '已确认' }, '已过期': { text: '已过期' } },
      render: (_, record) => <Tag color={statusMap[record.status]?.color}>{record.status}</Tag>,
    },
    { title: '创建人', dataIndex: 'createdBy', key: 'createdBy', width: 90, search: false },
    { title: '创建时间', dataIndex: 'createdAt', key: 'createdAt', width: 170, search: false, render: (_, record) => dayjs(record.createdAt).format('YYYY-MM-DD HH:mm') },
    {
      title: '操作', key: 'action', width: 120, search: false,
      render: () => <Space><a onClick={() => message.info('查看报价')}>查看</a><a onClick={() => message.info('生成合同')}>生成合同</a></Space>,
    },
  ];

  return (
    <ProTable<QuotationItem>
      headerTitle="报价列表"
      actionRef={actionRef}
      rowKey="id"
      search={{ labelWidth: 'auto' }}
      toolBarRender={() => [<Button key="create" type="primary" icon={<PlusOutlined />} onClick={() => message.info('新建报价')}>新建报价</Button>]}
      request={async (params) => {
        let data = [...mockQuotations];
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

export default QuotationList;
