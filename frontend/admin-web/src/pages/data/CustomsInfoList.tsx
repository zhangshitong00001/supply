import React from 'react';
import ProTable, { ProColumns } from '@ant-design/pro-table';
import { Tag } from 'antd';
import api from '../../services/api';

interface CustomsInfo {
  id: number;
  hs_code: string;
  product_name_cn: string;
  product_name_en: string;
  supervision_conditions: string;
  import_tax_rate: number;
  export_tax_rate: number;
  vat_rate: number;
  consumption_tax_rate: number;
  unit: string;
  is_active: boolean;
}

const CustomsInfoList: React.FC = () => {
  const columns: ProColumns<CustomsInfo>[] = [
    { title: 'HS编码', dataIndex: 'hs_code', key: 'hs_code', width: 150,
      fieldProps: { placeholder: '输入HS编码搜索' } },
    { title: '商品名称(中)', dataIndex: 'product_name_cn', key: 'product_name_cn', ellipsis: true,
      fieldProps: { placeholder: '输入商品名称搜索' } },
    { title: '商品名称(英)', dataIndex: 'product_name_en', key: 'product_name_en', ellipsis: true, width: 200, search: false },
    { title: '监管条件', dataIndex: 'supervision_conditions', key: 'supervision_conditions', width: 100,
      render: (_, r) => r.supervision_conditions
        ? <Tag color="blue">{r.supervision_conditions}</Tag>
        : <Tag color="green">无</Tag> },
    { title: '进口税率', dataIndex: 'import_tax_rate', key: 'import_tax_rate', width: 90,
      render: (_, r) => r.import_tax_rate != null ? `${(Number(r.import_tax_rate) * 100).toFixed(1)}%` : '-' },
    { title: '增值税率', dataIndex: 'vat_rate', key: 'vat_rate', width: 90,
      render: (_, r) => r.vat_rate != null ? `${(Number(r.vat_rate) * 100).toFixed(1)}%` : '-' },
    { title: '单位', dataIndex: 'unit', key: 'unit', width: 70, search: false },
    {
      title: '状态', dataIndex: 'is_active', key: 'is_active', width: 80,
      render: (_, r) => <Tag color={r.is_active ? 'success' : 'default'}>{r.is_active ? '有效' : '停用'}</Tag>,
    },
  ];

  return (
    <ProTable<CustomsInfo>
      headerTitle="海关信息"
      rowKey="id"
      search={{ labelWidth: 'auto' }}
      request={async (params) => {
        try {
          const res: any = await api.get('/customs-info/query', { params: {
            keyword: (params.product_name_cn || params.hs_code) as string || undefined,
            page: (params.current || 1) - 1,
            size: params.pageSize || 10,
          }});
          return { data: res.data?.content || [], total: res.data?.total_elements || 0, success: true };
        } catch { return { data: [], total: 0, success: false }; }
      }}
      columns={columns}
      pagination={{ pageSize: 10, showSizeChanger: true, showQuickJumper: true, showTotal: (total: number) => `共 ${total} 条`, pageSizeOptions: ["10","20","50","100"] }}
    />
  );
};

export default CustomsInfoList;
