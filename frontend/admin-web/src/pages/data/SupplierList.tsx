import React, { useRef } from 'react';
import ProTable, { ProColumns, ActionType } from '@ant-design/pro-table';
import { Button, Tag, message } from 'antd';
import { PlusOutlined } from '@ant-design/icons';
import dayjs from 'dayjs';

interface SupplierItem {
  id: number;
  supplierNo: string;
  nameCn: string;
  contactPerson: string;
  contactPhone: string;
  supplierType: string;
  isActive: boolean;
  createdAt: string;
}

const mockSuppliers: SupplierItem[] = [
  { id: 1, supplierNo: 'SUP20260001', nameCn: '顺丰国际物流有限公司', contactPerson: '黄伟', contactPhone: '13900139001', supplierType: '国际物流', isActive: true, createdAt: '2026-01-10 08:00:00' },
  { id: 2, supplierNo: 'SUP20260002', nameCn: '中远海运集装箱运输有限公司', contactPerson: '杨帆', contactPhone: '13900139002', supplierType: '海运', isActive: true, createdAt: '2026-01-15 10:00:00' },
  { id: 3, supplierNo: 'SUP20260003', nameCn: '德邦物流股份有限公司', contactPerson: '刘畅', contactPhone: '13900139003', supplierType: '国内物流', isActive: true, createdAt: '2026-02-01 09:30:00' },
  { id: 4, supplierNo: 'SUP20260004', nameCn: '中外运报关有限公司', contactPerson: '马丽', contactPhone: '13900139004', supplierType: '报关行', isActive: true, createdAt: '2026-02-10 14:00:00' },
  { id: 5, supplierNo: 'SUP20260005', nameCn: '深圳鹏程仓储服务有限公司', contactPerson: '何平', contactPhone: '13900139005', supplierType: '仓储', isActive: false, createdAt: '2026-03-01 11:00:00' },
  { id: 6, supplierNo: 'SUP20260006', nameCn: '国航货运航空有限公司', contactPerson: '林峰', contactPhone: '13900139006', supplierType: '空运', isActive: true, createdAt: '2026-03-15 16:30:00' },
  { id: 7, supplierNo: 'SUP20260007', nameCn: '中国外运华东有限公司', contactPerson: '孙婷', contactPhone: '13900139007', supplierType: '综合物流', isActive: true, createdAt: '2026-04-01 08:45:00' },
  { id: 8, supplierNo: 'SUP20260008', nameCn: '深圳华测检测认证集团有限公司', contactPerson: '朱明', contactPhone: '13900139008', supplierType: '检测认证', isActive: true, createdAt: '2026-04-10 13:00:00' },
];

const SupplierList: React.FC = () => {
  const actionRef = useRef<ActionType>();

  const columns: ProColumns<SupplierItem>[] = [
    { title: '供应商编号', dataIndex: 'supplierNo', key: 'supplierNo', width: 140, search: false },
    { title: '供应商名称', dataIndex: 'nameCn', key: 'nameCn', ellipsis: true },
    { title: '联系人', dataIndex: 'contactPerson', key: 'contactPerson', width: 100, search: false },
    { title: '联系电话', dataIndex: 'contactPhone', key: 'contactPhone', width: 130, search: false },
    {
      title: '供应商类型', dataIndex: 'supplierType', key: 'supplierType', width: 110,
      valueType: 'select',
      valueEnum: {
        '国际物流': { text: '国际物流' },
        '海运': { text: '海运' },
        '国内物流': { text: '国内物流' },
        '报关行': { text: '报关行' },
        '仓储': { text: '仓储' },
        '空运': { text: '空运' },
        '综合物流': { text: '综合物流' },
        '检测认证': { text: '检测认证' },
      },
      render: (_, record) => <Tag>{record.supplierType}</Tag>,
    },
    {
      title: '状态', dataIndex: 'isActive', key: 'isActive', width: 80,
      render: (_, record) => <Tag color={record.isActive ? 'success' : 'default'}>{record.isActive ? '合作中' : '已暂停'}</Tag>,
    },
    { title: '创建时间', dataIndex: 'createdAt', key: 'createdAt', width: 170, search: false, render: (_, record) => dayjs(record.createdAt).format('YYYY-MM-DD HH:mm') },
  ];

  return (
    <ProTable<SupplierItem>
      headerTitle="供应商列表"
      actionRef={actionRef}
      rowKey="id"
      search={{ labelWidth: 'auto' }}
      toolBarRender={() => [<Button key="create" type="primary" icon={<PlusOutlined />} onClick={() => message.info('新建供应商')}>新建供应商</Button>]}
      request={async (params) => {
        let data = [...mockSuppliers];
        if (params.nameCn) data = data.filter((item) => item.nameCn.includes(params.nameCn as string));
        if (params.supplierType) data = data.filter((item) => item.supplierType === params.supplierType);
        const page = (params.current || 1) - 1;
        const pageSize = params.pageSize || 10;
        return { data: data.slice(page * pageSize, (page + 1) * pageSize), total: data.length, success: true };
      }}
      columns={columns}
      pagination={{ pageSize: 10 }}
    />
  );
};

export default SupplierList;
