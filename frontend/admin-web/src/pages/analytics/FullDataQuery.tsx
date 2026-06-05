import React, { useRef } from 'react';
import ProTable, { ProColumns, ActionType } from '@ant-design/pro-table';
import { Card, Tag, Select, DatePicker } from 'antd';
import dayjs from 'dayjs';

const { RangePicker } = DatePicker;

interface FullDataItem {
  id: number;
  businessNo: string;
  customerName: string;
  businessType: string;
  status: string;
  currentNode: string;
  operatorName: string;
  productName: string;
  quantity: number;
  totalCost: number;
  totalRevenue: number;
  profit: number;
  createdAt: string;
}

const mockData: FullDataItem[] = [
  { id: 1, businessNo: 'BO20260601001', customerName: '深圳锐科电子科技有限公司', businessType: '进口', status: '进行中', currentNode: '国际运输', operatorName: '张操作', productName: '集成电路IC芯片', quantity: 5000, totalCost: 125000, totalRevenue: 152000, profit: 27000, createdAt: '2026-06-01 09:30' },
  { id: 2, businessNo: 'BO20260601002', customerName: '广州鑫达贸易有限公司', businessType: '出口', status: '待处理', currentNode: '报价阶段', operatorName: '李操作', productName: 'LED灯珠组件', quantity: 10000, totalCost: 8500, totalRevenue: 12000, profit: 3500, createdAt: '2026-06-01 10:15' },
  { id: 3, businessNo: 'BO20260531001', customerName: '上海华仪电子有限公司', businessType: '进口', status: '异常', currentNode: '报关', operatorName: '王操作', productName: '精密传感器模块', quantity: 200, totalCost: 170000, totalRevenue: 187000, profit: 17000, createdAt: '2026-05-31 14:20' },
  { id: 4, businessNo: 'BO20260531002', customerName: '北京中科创新科技有限公司', businessType: '出口', status: '已完成', currentNode: '已完成', operatorName: '赵操作', productName: '实验室分析仪器', quantity: 5, totalCost: 750000, totalRevenue: 825000, profit: 75000, createdAt: '2026-05-31 11:00' },
  { id: 5, businessNo: 'BO20260530001', customerName: '东莞伟创塑胶制品有限公司', businessType: '进口', status: '进行中', currentNode: '仓储', operatorName: '张操作', productName: 'ABS塑胶原料', quantity: 20, totalCost: 250000, totalRevenue: 280000, profit: 30000, createdAt: '2026-05-30 08:45' },
  { id: 6, businessNo: 'BO20260530002', customerName: '成都天马微电子有限公司', businessType: '进口', status: '进行中', currentNode: '国内运输', operatorName: '李操作', productName: 'LCD显示面板', quantity: 3000, totalCost: 540000, totalRevenue: 594000, profit: 54000, createdAt: '2026-05-30 09:30' },
  { id: 7, businessNo: 'BO20260529001', customerName: '杭州海康威视数字技术股份有限公司', businessType: '出口', status: '已完成', currentNode: '已完成', operatorName: '王操作', productName: '监控摄像头模组', quantity: 800, totalCost: 256000, totalRevenue: 281600, profit: 25600, createdAt: '2026-05-29 16:00' },
  { id: 8, businessNo: 'BO20260529002', customerName: '武汉烽火通信科技有限公司', businessType: '进口', status: '异常', currentNode: '办证', operatorName: '赵操作', productName: '光纤收发器', quantity: 1500, totalCost: 675000, totalRevenue: 742500, profit: 67500, createdAt: '2026-05-29 13:30' },
  { id: 9, businessNo: 'BO20260528001', customerName: '南京熊猫电子股份有限公司', businessType: '出口', status: '进行中', currentNode: '制作单证', operatorName: '张操作', productName: '显示模组', quantity: 2000, totalCost: 320000, totalRevenue: 358000, profit: 38000, createdAt: '2026-05-28 10:00' },
  { id: 10, businessNo: 'BO20260528002', customerName: '宁波舜宇光电信息有限公司', businessType: '进口', status: '待处理', currentNode: '客户确认', operatorName: '李操作', productName: '光学镜片', quantity: 500, totalCost: 85000, totalRevenue: 102000, profit: 17000, createdAt: '2026-05-28 14:45' },
  { id: 11, businessNo: 'BO20260527001', customerName: '深圳大疆创新科技有限公司', businessType: '出口', status: '进行中', currentNode: '订舱', operatorName: '王操作', productName: '无人机配件', quantity: 1200, totalCost: 480000, totalRevenue: 528000, profit: 48000, createdAt: '2026-05-27 08:30' },
  { id: 12, businessNo: 'BO20260527002', customerName: '华为终端有限公司', businessType: '出口', status: '进行中', currentNode: '国际运输', operatorName: '赵操作', productName: '通信设备', quantity: 300, totalCost: 960000, totalRevenue: 1080000, profit: 120000, createdAt: '2026-05-27 11:00' },
];

const statusColorMap: Record<string, string> = {
  '待处理': 'blue',
  '进行中': 'processing',
  '异常': 'error',
  '已完成': 'success',
};

const FullDataQuery: React.FC = () => {
  const actionRef = useRef<ActionType>();

  const columns: ProColumns<FullDataItem>[] = [
    { title: '业务编号', dataIndex: 'businessNo', key: 'businessNo', width: 160, search: false },
    { title: '客户名称', dataIndex: 'customerName', key: 'customerName', ellipsis: true },
    { title: '业务类型', dataIndex: 'businessType', key: 'businessType', width: 80, valueType: 'select', valueEnum: { '进口': { text: '进口' }, '出口': { text: '出口' } }, render: (v) => <Tag color={v === '进口' ? 'blue' : 'green'}>{v}</Tag> },
    { title: '状态', dataIndex: 'status', key: 'status', width: 80, valueType: 'select', valueEnum: { '待处理': { text: '待处理' }, '进行中': { text: '进行中' }, '异常': { text: '异常' }, '已完成': { text: '已完成' } }, render: (_, r) => <Tag color={statusColorMap[r.status]}>{r.status}</Tag> },
    { title: '当前节点', dataIndex: 'currentNode', key: 'currentNode', width: 90, search: false },
    { title: '操作员', dataIndex: 'operatorName', key: 'operatorName', width: 80, search: false },
    { title: '产品', dataIndex: 'productName', key: 'productName', ellipsis: true },
    { title: '数量', dataIndex: 'quantity', key: 'quantity', width: 80, search: false, render: (v) => v?.toLocaleString() },
    { title: '成本', dataIndex: 'totalCost', key: 'totalCost', width: 120, search: false, render: (_, r) => <span>¥{r.totalCost.toLocaleString()}</span> },
    { title: '收入', dataIndex: 'totalRevenue', key: 'totalRevenue', width: 120, search: false, render: (_, r) => <span>¥{r.totalRevenue.toLocaleString()}</span> },
    {
      title: '利润', dataIndex: 'profit', key: 'profit', width: 110, search: false,
      render: (_, r) => <span style={{ color: r.profit >= 0 ? '#52c41a' : '#ff4d4f', fontWeight: 500 }}>¥{r.profit.toLocaleString()}</span>,
    },
    { title: '创建时间', dataIndex: 'createdAt', key: 'createdAt', width: 150, search: false, render: (_, r) => dayjs(r.createdAt).format('MM-DD HH:mm') },
  ];

  return (
    <ProTable<FullDataItem>
      headerTitle="全量数据查询"
      actionRef={actionRef}
      rowKey="id"
      search={{ labelWidth: 'auto', span: 8 }}
      toolBarRender={() => [
        <Select key="type" placeholder="业务类型" allowClear style={{ width: 120 }} options={[{ value: '进口', label: '进口' }, { value: '出口', label: '出口' }]} />,
        <RangePicker key="date" placeholder={['开始日期', '结束日期']} />,
      ]}
      request={async (params) => {
        let data = [...mockData];
        if (params.customerName) data = data.filter((i) => i.customerName.includes(params.customerName as string));
        if (params.businessType) data = data.filter((i) => i.businessType === params.businessType);
        if (params.status) data = data.filter((i) => i.status === params.status);
        const page = (params.current || 1) - 1;
        return { data: data.slice(page * (params.pageSize || 10), (page + 1) * (params.pageSize || 10)), total: data.length, success: true };
      }}
      columns={columns}
      pagination={{ pageSize: 10 }}
      scroll={{ x: 1400 }}
    />
  );
};

export default FullDataQuery;
