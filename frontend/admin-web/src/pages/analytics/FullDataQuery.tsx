import React from 'react';
import ProTable, { ProColumns } from '@ant-design/pro-table';
import { Tag } from 'antd';
import dayjs from 'dayjs';
import api from '../../services/api';

interface FullDataItem {
  id: number;
  business_no: string;
  customer_name: string;
  business_type: string;
  status: string;
  product_name: string;
  quantity: number;
  total_amount: number;
  created_at: string;
}

const statusColorMap: Record<string, string> = {
  DRAFT: 'default', CONFIRMED: 'blue', IN_PROGRESS: 'processing', ABNORMAL: 'error', COMPLETED: 'success',
};
const statusNameMap: Record<string, string> = {
  DRAFT: '草稿', CONFIRMED: '待处理', IN_PROGRESS: '进行中', ABNORMAL: '异常', COMPLETED: '已完成',
};

const FullDataQuery: React.FC = () => {
  const columns: ProColumns<FullDataItem>[] = [
    { title: '业务编号', dataIndex: 'business_no', key: 'business_no', width: 160, search: false },
    { title: '客户名称', dataIndex: 'customer_name', key: 'customer_name', ellipsis: true },
    { title: '业务类型', dataIndex: 'business_type', key: 'business_type', width: 80,
      render: (v) => <Tag color={v === 'IMPORT' ? 'blue' : 'green'}>{v === 'IMPORT' ? '进口' : v === 'EXPORT' ? '出口' : v}</Tag> },
    { title: '状态', dataIndex: 'status', key: 'status', width: 80,
      render: (_, r) => <Tag color={statusColorMap[r.status] || 'default'}>{statusNameMap[r.status] || r.status}</Tag> },
    { title: '产品', dataIndex: 'product_name', key: 'product_name', ellipsis: true },
    { title: '数量', dataIndex: 'quantity', key: 'quantity', width: 80, search: false,
      render: (v) => v?.toLocaleString() },
    { title: '金额', dataIndex: 'total_amount', key: 'total_amount', width: 120, search: false,
      render: (_, r) => r.total_amount ? <span>¥{Number(r.total_amount).toLocaleString()}</span> : '-' },
    { title: '创建时间', dataIndex: 'created_at', key: 'created_at', width: 150, search: false,
      render: (_, r) => r.created_at ? dayjs(r.created_at).format('MM-DD HH:mm') : '-' },
  ];

  return (
    <ProTable<FullDataItem>
      headerTitle="全量数据查询" rowKey="id" search={{ labelWidth: 'auto' }}
      request={async (params) => {
        try {
          const res: any = await api.get('/analytics/full-query', { params: {
            keyword: params.customer_name || params.business_no || undefined,
            status: params.status || undefined,
            page: (params.current || 1) - 1,
            size: params.pageSize || 10,
          }});
          return { data: res.data?.content || [], total: res.data?.total_elements || 0, success: true };
        } catch { return { data: [], total: 0, success: false }; }
      }}
      columns={columns} pagination={{ pageSize: 10, showSizeChanger: true, showQuickJumper: true, showTotal: (total: number) => `共 ${total} 条`, pageSizeOptions: ["10","20","50","100"] }} scroll={{ x: 1000 }}
    />
  );
};

export default FullDataQuery;
