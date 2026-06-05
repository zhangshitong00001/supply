import React, { useRef } from 'react';
import ProTable, { ProColumns, ActionType } from '@ant-design/pro-table';
import { Button, Tag, Space, message } from 'antd';
import { PlusOutlined } from '@ant-design/icons';
import dayjs from 'dayjs';

interface WarehouseItem {
  id: number;
  recordNo: string;
  businessNo: string;
  warehouseName: string;
  operationType: string;
  productName: string;
  quantity: number;
  unit: string;
  status: string;
  operatedBy: string;
  operatedAt: string;
}

const mockData: WarehouseItem[] = [
  { id: 1, recordNo: 'WR20260603001', businessNo: 'BO20260601001', warehouseName: '深圳前海仓', operationType: '入库', productName: '集成电路IC芯片', quantity: 5000, unit: '个', status: '已完成', operatedBy: '赵六', operatedAt: '2026-06-03 18:00' },
  { id: 2, recordNo: 'WR20260604001', businessNo: 'BO20260601001', warehouseName: '深圳前海仓', operationType: '出库', productName: '集成电路IC芯片', quantity: 5000, unit: '个', status: '已完成', operatedBy: '赵六', operatedAt: '2026-06-04 08:00' },
  { id: 3, recordNo: 'WR20260530001', businessNo: 'BO20260530001', warehouseName: '东莞长安仓', operationType: '入库', productName: 'ABS塑胶原料', quantity: 20, unit: '吨', status: '已完成', operatedBy: '钱七', operatedAt: '2026-05-30 15:30' },
  { id: 4, recordNo: 'WR20260530002', businessNo: 'BO20260530001', warehouseName: '东莞长安仓', operationType: '出库', productName: 'ABS塑胶原料', quantity: 5, unit: '吨', status: '已完成', operatedBy: '钱七', operatedAt: '2026-06-01 10:00' },
  { id: 5, recordNo: 'WR20260602001', businessNo: 'BO20260602001', warehouseName: '上海浦东仓', operationType: '入库', productName: '精密传感器模块', quantity: 200, unit: '套', status: '进行中', operatedBy: '孙八', operatedAt: '2026-06-02 14:00' },
  { id: 6, recordNo: 'WR20260528001', businessNo: 'BO20260528001', warehouseName: '宁波北仑仓', operationType: '入库', productName: '监控摄像头模组', quantity: 800, unit: '个', status: '已完成', operatedBy: '周二', operatedAt: '2026-05-28 11:30' },
  { id: 7, recordNo: 'WR20260528002', businessNo: 'BO20260528001', warehouseName: '宁波北仑仓', operationType: '出库', productName: '监控摄像头模组', quantity: 600, unit: '个', status: '已完成', operatedBy: '周二', operatedAt: '2026-06-01 09:00' },
];

const statusMap: Record<string, string> = {
  '进行中': 'processing',
  '已完成': 'success',
};

const WarehouseManagement: React.FC = () => {
  const actionRef = useRef<ActionType>();

  const columns: ProColumns<WarehouseItem>[] = [
    { title: '记录编号', dataIndex: 'recordNo', key: 'recordNo', width: 160, search: false },
    { title: '业务编号', dataIndex: 'businessNo', key: 'businessNo', width: 160 },
    { title: '仓库', dataIndex: 'warehouseName', key: 'warehouseName', width: 130, valueType: 'select', valueEnum: { '深圳前海仓': { text: '深圳前海仓' }, '东莞长安仓': { text: '东莞长安仓' }, '上海浦东仓': { text: '上海浦东仓' }, '宁波北仑仓': { text: '宁波北仑仓' } } },
    {
      title: '操作类型', dataIndex: 'operationType', key: 'operationType', width: 90,
      render: (v) => <Tag color={v === '入库' ? 'blue' : 'green'}>{v}</Tag>,
    },
    { title: '产品名称', dataIndex: 'productName', key: 'productName', ellipsis: true },
    { title: '数量', dataIndex: 'quantity', key: 'quantity', width: 100, search: false },
    { title: '单位', dataIndex: 'unit', key: 'unit', width: 60, search: false },
    {
      title: '状态', dataIndex: 'status', key: 'status', width: 90,
      render: (_, r) => <Tag color={statusMap[r.status]}>{r.status}</Tag>,
    },
    { title: '操作员', dataIndex: 'operatedBy', key: 'operatedBy', width: 80, search: false },
    { title: '操作时间', dataIndex: 'operatedAt', key: 'operatedAt', width: 150, render: (_, r) => dayjs(r.operatedAt).format('MM-DD HH:mm') },
    { title: '操作', key: 'action', width: 120, search: false, render: () => <Space><a>查看</a><a>编辑</a></Space> },
  ];

  return (
    <ProTable<WarehouseItem>
      headerTitle="仓储管理"
      actionRef={actionRef}
      rowKey="id"
      search={{ labelWidth: 'auto' }}
      toolBarRender={() => [<Button key="create" type="primary" icon={<PlusOutlined />}>新增操作</Button>]}
      request={async (params) => {
        let data = [...mockData];
        if (params.businessNo) data = data.filter((i) => i.businessNo.includes(params.businessNo as string));
        if (params.warehouseName) data = data.filter((i) => i.warehouseName === params.warehouseName);
        const page = (params.current || 1) - 1;
        return { data: data.slice(page * (params.pageSize || 10), (page + 1) * (params.pageSize || 10)), total: data.length, success: true };
      }}
      columns={columns}
      pagination={{ pageSize: 10 }}
    />
  );
};

export default WarehouseManagement;
