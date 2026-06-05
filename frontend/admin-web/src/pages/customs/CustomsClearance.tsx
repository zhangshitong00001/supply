import React, { useRef } from 'react';
import ProTable, { ProColumns, ActionType } from '@ant-design/pro-table';
import { Button, Tag, Space, message } from 'antd';
import { PlusOutlined } from '@ant-design/icons';
import dayjs from 'dayjs';

interface CustomsItem {
  id: number;
  customsNo: string;
  businessNo: string;
  customsType: string;
  declarationType: string;
  customsPort: string;
  status: string;
  submitTime: string;
  releaseTime: string;
  amount: number;
  taxAmount: number;
}

const mockData: CustomsItem[] = [
  { id: 1, customsNo: 'CD20260603001', businessNo: 'BO20260601001', customsType: '进口报关', declarationType: '一般贸易', customsPort: '蛇口海关', status: '已放行', submitTime: '2026-06-03 10:00', releaseTime: '2026-06-03 16:00', amount: 152000, taxAmount: 19760 },
  { id: 2, customsNo: 'CD20260603002', businessNo: 'BO20260601001', customsType: '进口检验检疫', declarationType: '法检', customsPort: '蛇口海关', status: '审核中', submitTime: '2026-06-03 14:00', releaseTime: '', amount: 0, taxAmount: 0 },
  { id: 3, customsNo: 'CD20260528001', businessNo: 'BO20260528001', customsType: '出口报关', declarationType: '一般贸易', customsPort: '浦东海关', status: '已放行', submitTime: '2026-05-28 09:00', releaseTime: '2026-05-28 15:30', amount: 285000, taxAmount: 0 },
  { id: 4, customsNo: 'CD20260525001', businessNo: 'BO20260525001', customsType: '出口报关', declarationType: '一般贸易', customsPort: '宁波海关', status: '已放行', submitTime: '2026-05-25 11:00', releaseTime: '2026-05-25 17:00', amount: 198000, taxAmount: 0 },
  { id: 5, customsNo: 'CD20260601001', businessNo: 'BO20260601004', customsType: '进口报关', declarationType: '加工贸易', customsPort: '皇岗海关', status: '申报中', submitTime: '2026-06-01 08:30', releaseTime: '', amount: 320000, taxAmount: 41600 },
  { id: 6, customsNo: 'CD20260520001', businessNo: 'BO20260520001', customsType: '进口报关', declarationType: '一般贸易', customsPort: '外港海关', status: '已放行', submitTime: '2026-05-20 14:00', releaseTime: '2026-05-21 10:00', amount: 175000, taxAmount: 22750 },
  { id: 7, customsNo: 'CD20260515001', businessNo: 'BO20260515001', customsType: '出口报关', declarationType: '一般贸易', customsPort: '青岛海关', status: '查验中', submitTime: '2026-05-15 10:00', releaseTime: '', amount: 420000, taxAmount: 0 },
];

const statusMap: Record<string, string> = {
  '申报中': 'processing',
  '审核中': 'processing',
  '查验中': 'warning',
  '已放行': 'success',
  '退单': 'error',
};

const CustomsClearance: React.FC = () => {
  const actionRef = useRef<ActionType>();

  const columns: ProColumns<CustomsItem>[] = [
    { title: '报关编号', dataIndex: 'customsNo', key: 'customsNo', width: 160, search: false },
    { title: '业务编号', dataIndex: 'businessNo', key: 'businessNo', width: 160 },
    { title: '报关类型', dataIndex: 'customsType', key: 'customsType', width: 130, valueType: 'select', valueEnum: { '进口报关': { text: '进口报关' }, '出口报关': { text: '出口报关' }, '进口检验检疫': { text: '进口检验检疫' } } },
    { title: '申报类型', dataIndex: 'declarationType', key: 'declarationType', width: 100 },
    { title: '口岸', dataIndex: 'customsPort', key: 'customsPort', width: 110 },
    {
      title: '状态', dataIndex: 'status', key: 'status', width: 90,
      valueType: 'select',
      valueEnum: { '申报中': { text: '申报中' }, '审核中': { text: '审核中' }, '查验中': { text: '查验中' }, '已放行': { text: '已放行' } },
      render: (_, r) => <Tag color={statusMap[r.status]}>{r.status}</Tag>,
    },
    { title: '申报时间', dataIndex: 'submitTime', key: 'submitTime', width: 150, render: (_, r) => dayjs(r.submitTime).format('MM-DD HH:mm') },
    { title: '放行时间', dataIndex: 'releaseTime', key: 'releaseTime', width: 150, render: (_, r) => r.releaseTime ? dayjs(r.releaseTime).format('MM-DD HH:mm') : '-' },
    { title: '金额', dataIndex: 'amount', key: 'amount', width: 120, search: false, render: (_, r) => r.amount > 0 ? `¥${r.amount.toLocaleString()}` : '-' },
    { title: '税金', dataIndex: 'taxAmount', key: 'taxAmount', width: 110, search: false, render: (_, r) => r.taxAmount > 0 ? <Tag color="orange">¥{r.taxAmount.toLocaleString()}</Tag> : '-' },
    { title: '操作', key: 'action', width: 120, search: false, render: () => <Space><a>查看</a><a>编辑</a></Space> },
  ];

  return (
    <ProTable<CustomsItem>
      headerTitle="报关管理"
      actionRef={actionRef}
      rowKey="id"
      search={{ labelWidth: 'auto' }}
      toolBarRender={() => [<Button key="create" type="primary" icon={<PlusOutlined />}>新增报关单</Button>]}
      request={async (params) => {
        let data = [...mockData];
        if (params.businessNo) data = data.filter((i) => i.businessNo.includes(params.businessNo as string));
        if (params.customsType) data = data.filter((i) => i.customsType === params.customsType);
        if (params.status) data = data.filter((i) => i.status === params.status);
        const page = (params.current || 1) - 1;
        return { data: data.slice(page * (params.pageSize || 10), (page + 1) * (params.pageSize || 10)), total: data.length, success: true };
      }}
      columns={columns}
      pagination={{ pageSize: 10 }}
    />
  );
};

export default CustomsClearance;
