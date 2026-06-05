import React, { useRef } from 'react';
import ProTable, { ProColumns, ActionType } from '@ant-design/pro-table';
import { Button, Tag, message, Space } from 'antd';
import { PlusOutlined } from '@ant-design/icons';
import dayjs from 'dayjs';

interface ContractItem {
  id: number;
  contractNo: string;
  customerName: string;
  contractType: string;
  totalAmount: string;
  signedDate: string;
  expiryDate: string;
  status: string;
  createdAt: string;
}

const mockContracts: ContractItem[] = [
  { id: 1, contractNo: 'CTR20260601001', customerName: '深圳锐科电子科技有限公司', contractType: '采购合同', totalAmount: '13,750.00', signedDate: '2026-06-01', expiryDate: '2026-12-31', status: '执行中', createdAt: '2026-06-01 15:30:00' },
  { id: 2, contractNo: 'CTR20260530001', customerName: '上海华仪电子有限公司', contractType: '服务合同', totalAmount: '187,000.00', signedDate: '2026-05-30', expiryDate: '2026-08-30', status: '执行中', createdAt: '2026-05-30 10:00:00' },
  { id: 3, contractNo: 'CTR20260525001', customerName: '北京中科创新科技有限公司', contractType: '采购合同', totalAmount: '825,000.00', signedDate: '2026-05-25', expiryDate: '2026-11-25', status: '待签署', createdAt: '2026-05-25 14:00:00' },
  { id: 4, contractNo: 'CTR20260520001', customerName: '杭州海康威视数字技术股份有限公司', contractType: '采购合同', totalAmount: '281,600.00', signedDate: '2026-05-20', expiryDate: '2026-09-20', status: '已完成', createdAt: '2026-05-20 09:30:00' },
  { id: 5, contractNo: 'CTR20260515001', customerName: '武汉烽火通信科技有限公司', contractType: '服务合同', totalAmount: '742,500.00', signedDate: '2026-05-15', expiryDate: '2026-10-15', status: '执行中', createdAt: '2026-05-15 11:00:00' },
  { id: 6, contractNo: 'CTR20260510001', customerName: '广州鑫达贸易有限公司', contractType: '采购合同', totalAmount: '9,350.00', signedDate: '2026-05-10', expiryDate: '2026-07-10', status: '执行中', createdAt: '2026-05-10 16:00:00' },
  { id: 7, contractNo: 'CTR20260505001', customerName: '成都天马微电子有限公司', contractType: '采购合同', totalAmount: '594,000.00', signedDate: '2026-05-05', expiryDate: '2026-08-05', status: '已完成', createdAt: '2026-05-05 13:00:00' },
];

const statusMap: Record<string, { color: string; text: string }> = {
  '待签署': { color: 'orange', text: '待签署' },
  '执行中': { color: 'processing', text: '执行中' },
  '已完成': { color: 'success', text: '已完成' },
  '已终止': { color: 'default', text: '已终止' },
};

const ContractList: React.FC = () => {
  const actionRef = useRef<ActionType>();

  const columns: ProColumns<ContractItem>[] = [
    { title: '合同编号', dataIndex: 'contractNo', key: 'contractNo', width: 160, search: false },
    { title: '客户名称', dataIndex: 'customerName', key: 'customerName', ellipsis: true },
    { title: '合同类型', dataIndex: 'contractType', key: 'contractType', width: 100, search: false, render: (val) => <Tag>{val}</Tag> },
    { title: '总金额 (CNY)', dataIndex: 'totalAmount', key: 'totalAmount', width: 130, search: false },
    { title: '签署日期', dataIndex: 'signedDate', key: 'signedDate', width: 120, search: false, render: (_, record) => dayjs(record.signedDate).format('YYYY-MM-DD') },
    { title: '到期日期', dataIndex: 'expiryDate', key: 'expiryDate', width: 120, search: false, render: (_, record) => dayjs(record.expiryDate).format('YYYY-MM-DD') },
    {
      title: '状态', dataIndex: 'status', key: 'status', width: 90,
      valueType: 'select',
      valueEnum: { '待签署': { text: '待签署' }, '执行中': { text: '执行中' }, '已完成': { text: '已完成' } },
      render: (_, record) => <Tag color={statusMap[record.status]?.color}>{record.status}</Tag>,
    },
    { title: '创建时间', dataIndex: 'createdAt', key: 'createdAt', width: 170, search: false, render: (_, record) => dayjs(record.createdAt).format('YYYY-MM-DD HH:mm') },
    {
      title: '操作', key: 'action', width: 120, search: false,
      render: () => <Space><a onClick={() => message.info('查看合同')}>查看</a><a onClick={() => message.info('编辑合同')}>编辑</a></Space>,
    },
  ];

  return (
    <ProTable<ContractItem>
      headerTitle="合同列表"
      actionRef={actionRef}
      rowKey="id"
      search={{ labelWidth: 'auto' }}
      toolBarRender={() => [<Button key="create" type="primary" icon={<PlusOutlined />} onClick={() => message.info('新建合同')}>新建合同</Button>]}
      request={async (params) => {
        let data = [...mockContracts];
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

export default ContractList;
