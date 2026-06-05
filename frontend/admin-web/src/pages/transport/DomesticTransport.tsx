import React, { useRef } from 'react';
import ProTable, { ProColumns, ActionType } from '@ant-design/pro-table';
import { Button, Tag, Space, message } from 'antd';
import { PlusOutlined } from '@ant-design/icons';
import dayjs from 'dayjs';

interface TransportItem {
  id: number;
  transportNo: string;
  businessNo: string;
  vehiclePlate: string;
  driverName: string;
  driverPhone: string;
  pickupLocation: string;
  deliveryLocation: string;
  pickupTime: string;
  deliveryTime: string;
  freightCharge: number;
  status: string;
}

const mockData: TransportItem[] = [
  { id: 1, transportNo: 'DT20260601001', businessNo: 'BO20260601001', vehiclePlate: '粤B 12345', driverName: '李师傅', driverPhone: '13900139001', pickupLocation: '深圳蛇口港', deliveryLocation: '深圳市南山区科技园', pickupTime: '2026-06-03 08:00', deliveryTime: '2026-06-03 12:00', freightCharge: 1800, status: '已完成' },
  { id: 2, transportNo: 'DT20260530001', businessNo: 'BO20260530002', vehiclePlate: '粤B 67890', driverName: '王师傅', driverPhone: '13900139002', pickupLocation: '广州黄埔港', deliveryLocation: '东莞市长安镇', pickupTime: '2026-05-31 09:00', deliveryTime: '2026-05-31 14:00', freightCharge: 2500, status: '已完成' },
  { id: 3, transportNo: 'DT20260602001', businessNo: 'BO20260601003', vehiclePlate: '沪A 11111', driverName: '张师傅', driverPhone: '13900139003', pickupLocation: '上海洋山港', deliveryLocation: '上海市浦东新区', pickupTime: '2026-06-02 10:00', deliveryTime: '', freightCharge: 1200, status: '运输中' },
  { id: 4, transportNo: 'DT20260603001', businessNo: 'BO20260603001', vehiclePlate: '粤A 22222', driverName: '陈师傅', driverPhone: '13900139004', pickupLocation: '广州白云机场', deliveryLocation: '佛山市南海区', pickupTime: '2026-06-04 08:00', deliveryTime: '', freightCharge: 3000, status: '待提货' },
  { id: 5, transportNo: 'DT20260528001', businessNo: 'BO20260528001', vehiclePlate: '苏A 33333', driverName: '刘师傅', driverPhone: '13900139005', pickupLocation: '南京港', deliveryLocation: '南京市江宁区', pickupTime: '2026-05-29 07:00', deliveryTime: '2026-05-29 11:30', freightCharge: 1500, status: '已完成' },
  { id: 6, transportNo: 'DT20260525001', businessNo: 'BO20260525002', vehiclePlate: '浙B 44444', driverName: '周师傅', driverPhone: '13900139006', pickupLocation: '宁波港', deliveryLocation: '杭州市余杭区', pickupTime: '2026-05-26 13:00', deliveryTime: '2026-05-26 17:30', freightCharge: 2200, status: '已完成' },
];

const statusMap: Record<string, string> = {
  '待提货': 'default',
  '运输中': 'processing',
  '已完成': 'success',
};

const DomesticTransport: React.FC = () => {
  const actionRef = useRef<ActionType>();

  const columns: ProColumns<TransportItem>[] = [
    { title: '运输编号', dataIndex: 'transportNo', key: 'transportNo', width: 160, search: false },
    { title: '业务编号', dataIndex: 'businessNo', key: 'businessNo', width: 160 },
    { title: '车牌号', dataIndex: 'vehiclePlate', key: 'vehiclePlate', width: 120, search: false },
    { title: '司机', dataIndex: 'driverName', key: 'driverName', width: 90, search: false },
    { title: '联系电话', dataIndex: 'driverPhone', key: 'driverPhone', width: 130, search: false },
    { title: '提货地点', dataIndex: 'pickupLocation', key: 'pickupLocation', ellipsis: true },
    { title: '送达地点', dataIndex: 'deliveryLocation', key: 'deliveryLocation', ellipsis: true },
    { title: '提货时间', dataIndex: 'pickupTime', key: 'pickupTime', width: 150, render: (_, r) => dayjs(r.pickupTime).format('MM-DD HH:mm') },
    { title: '送达时间', dataIndex: 'deliveryTime', key: 'deliveryTime', width: 150, render: (_, r) => r.deliveryTime ? dayjs(r.deliveryTime).format('MM-DD HH:mm') : '-' },
    { title: '运费', dataIndex: 'freightCharge', key: 'freightCharge', width: 100, search: false, render: (_, r) => `¥${r.freightCharge.toLocaleString()}` },
    {
      title: '状态', dataIndex: 'status', key: 'status', width: 90,
      valueType: 'select',
      valueEnum: { '待提货': { text: '待提货' }, '运输中': { text: '运输中' }, '已完成': { text: '已完成' } },
      render: (_, r) => <Tag color={statusMap[r.status]}>{r.status}</Tag>,
    },
    { title: '操作', key: 'action', width: 120, search: false, render: () => <Space><a>查看</a><a>编辑</a></Space> },
  ];

  return (
    <ProTable<TransportItem>
      headerTitle="国内运输管理"
      actionRef={actionRef}
      rowKey="id"
      search={{ labelWidth: 'auto' }}
      toolBarRender={() => [<Button key="create" type="primary" icon={<PlusOutlined />}>新增运输</Button>]}
      request={async (params) => {
        let data = [...mockData];
        if (params.businessNo) data = data.filter((i) => i.businessNo.includes(params.businessNo as string));
        if (params.status) data = data.filter((i) => i.status === params.status);
        const page = (params.current || 1) - 1;
        return { data: data.slice(page * (params.pageSize || 10), (page + 1) * (params.pageSize || 10)), total: data.length, success: true };
      }}
      columns={columns}
      pagination={{ pageSize: 10 }}
    />
  );
};

export default DomesticTransport;
