import React, { useRef } from 'react';
import ProTable, { ProColumns, ActionType } from '@ant-design/pro-table';
import { Button, Tag, Space, message } from 'antd';
import { PlusOutlined } from '@ant-design/icons';
import dayjs from 'dayjs';

interface CertificateItem {
  id: number;
  certNo: string;
  businessNo: string;
  certType: string;
  issuingAuthority: string;
  issueDate: string;
  expiryDate: string;
  status: string;
}

const mockData: CertificateItem[] = [
  { id: 1, certNo: 'CERT20260602001', businessNo: 'BO20260601001', certType: '原产地证(CO)', issuingAuthority: '大韩商会', issueDate: '2026-06-02', expiryDate: '2027-06-02', status: '已取得' },
  { id: 2, certNo: 'CERT20260603001', businessNo: 'BO20260601001', certType: '熏蒸证明', issuingAuthority: '韩国检验检疫', issueDate: '2026-06-03', expiryDate: '', status: '已取得' },
  { id: 3, certNo: 'CERT20260528001', businessNo: 'BO20260528001', certType: 'FTA原产地证', issuingAuthority: '中国贸促会', issueDate: '2026-05-28', expiryDate: '2027-05-28', status: '已取得' },
  { id: 4, certNo: 'CERT20260525001', businessNo: 'BO20260525001', certType: '3C认证', issuingAuthority: '中国质量认证中心', issueDate: '2026-05-25', expiryDate: '2031-05-25', status: '办理中' },
  { id: 5, certNo: 'CERT20260520001', businessNo: 'BO20260520001', certType: '检验检疫证', issuingAuthority: '深圳海关', issueDate: '2026-05-20', expiryDate: '2026-08-20', status: '已取得' },
  { id: 6, certNo: 'CERT20260515001', businessNo: 'BO20260515001', certType: '进口许可证', issuingAuthority: '商务部', issueDate: '2026-05-15', expiryDate: '2026-11-15', status: '已取得' },
  { id: 7, certNo: 'CERT20260604001', businessNo: 'BO20260604001', certType: '危险品运输证', issuingAuthority: '交通部', issueDate: '', expiryDate: '', status: '待申请' },
];

const statusMap: Record<string, string> = {
  '待申请': 'default',
  '办理中': 'processing',
  '已取得': 'success',
  '已过期': 'error',
};

const CertificateManagement: React.FC = () => {
  const actionRef = useRef<ActionType>();

  const columns: ProColumns<CertificateItem>[] = [
    { title: '证件编号', dataIndex: 'certNo', key: 'certNo', width: 170, search: false },
    { title: '业务编号', dataIndex: 'businessNo', key: 'businessNo', width: 160 },
    { title: '证件类型', dataIndex: 'certType', key: 'certType', width: 140, valueType: 'select', valueEnum: { '原产地证(CO)': { text: '原产地证(CO)' }, 'FTA原产地证': { text: 'FTA原产地证' }, '熏蒸证明': { text: '熏蒸证明' }, '3C认证': { text: '3C认证' }, '检验检疫证': { text: '检验检疫证' }, '进口许可证': { text: '进口许可证' }, '危险品运输证': { text: '危险品运输证' } } },
    { title: '签发机构', dataIndex: 'issuingAuthority', key: 'issuingAuthority', width: 150, search: false },
    { title: '签发日期', dataIndex: 'issueDate', key: 'issueDate', width: 120, render: (_, r) => r.issueDate ? dayjs(r.issueDate).format('YYYY-MM-DD') : '-' },
    { title: '有效期至', dataIndex: 'expiryDate', key: 'expiryDate', width: 120, render: (_, r) => r.expiryDate ? dayjs(r.expiryDate).format('YYYY-MM-DD') : '-' },
    {
      title: '状态', dataIndex: 'status', key: 'status', width: 90,
      valueType: 'select',
      valueEnum: { '待申请': { text: '待申请' }, '办理中': { text: '办理中' }, '已取得': { text: '已取得' } },
      render: (_, r) => <Tag color={statusMap[r.status]}>{r.status}</Tag>,
    },
    { title: '操作', key: 'action', width: 120, search: false, render: () => <Space><a>查看</a><a>编辑</a></Space> },
  ];

  return (
    <ProTable<CertificateItem>
      headerTitle="办证管理"
      actionRef={actionRef}
      rowKey="id"
      search={{ labelWidth: 'auto' }}
      toolBarRender={() => [<Button key="create" type="primary" icon={<PlusOutlined />}>新增办证</Button>]}
      request={async (params) => {
        let data = [...mockData];
        if (params.businessNo) data = data.filter((i) => i.businessNo.includes(params.businessNo as string));
        if (params.certType) data = data.filter((i) => i.certType === params.certType);
        if (params.status) data = data.filter((i) => i.status === params.status);
        const page = (params.current || 1) - 1;
        return { data: data.slice(page * (params.pageSize || 10), (page + 1) * (params.pageSize || 10)), total: data.length, success: true };
      }}
      columns={columns}
      pagination={{ pageSize: 10 }}
    />
  );
};

export default CertificateManagement;
