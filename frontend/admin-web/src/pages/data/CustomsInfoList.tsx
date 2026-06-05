import React from 'react';
import ProTable, { ProColumns } from '@ant-design/pro-table';
import { Tag } from 'antd';
import dayjs from 'dayjs';

interface CustomsInfo {
  id: number;
  hsCode: string;
  productName: string;
  supervisionCode: string;
  tariffRate: string;
  vatRate: string;
  restrictions: string;
  updatedAt: string;
}

const mockData: CustomsInfo[] = [
  { id: 1, hsCode: '8471.30.0100', productName: '便携式自动数据处理设备（重量≤10kg）', supervisionCode: 'A', tariffRate: '0%', vatRate: '13%', restrictions: '3C认证', updatedAt: '2026-05-01 10:00:00' },
  { id: 2, hsCode: '8542.31.0000', productName: '集成电路（处理器及控制器）', supervisionCode: 'M', tariffRate: '0%', vatRate: '13%', restrictions: '', updatedAt: '2026-05-05 14:30:00' },
  { id: 3, hsCode: '9031.80.9000', productName: '其他测量或检验仪器', supervisionCode: 'A', tariffRate: '2.5%', vatRate: '13%', restrictions: '进口许可证', updatedAt: '2026-04-20 09:00:00' },
  { id: 4, hsCode: '8523.51.0000', productName: '固态非易失性存储器件（闪存）', supervisionCode: 'O', tariffRate: '0%', vatRate: '13%', restrictions: '', updatedAt: '2026-05-10 11:15:00' },
  { id: 5, hsCode: '8471.60.0000', productName: '自动数据处理设备的输入或输出部件', supervisionCode: 'A', tariffRate: '0%', vatRate: '13%', restrictions: '3C认证', updatedAt: '2026-04-25 16:00:00' },
  { id: 6, hsCode: '3926.90.9090', productName: '其他塑料制品', supervisionCode: 'L', tariffRate: '6.5%', vatRate: '13%', restrictions: '', updatedAt: '2026-03-15 08:30:00' },
  { id: 7, hsCode: '8504.40.1900', productName: '其他稳压电源', supervisionCode: 'A', tariffRate: '0%', vatRate: '13%', restrictions: '3C认证', updatedAt: '2026-05-20 13:00:00' },
  { id: 8, hsCode: '8528.52.0000', productName: '可直接连接且设计用于信息处理的监视器', supervisionCode: 'A', tariffRate: '0%', vatRate: '13%', restrictions: '3C认证', updatedAt: '2026-05-15 10:45:00' },
];

const CustomsInfoList: React.FC = () => {
  const columns: ProColumns<CustomsInfo>[] = [
    { title: 'HS编码', dataIndex: 'hsCode', key: 'hsCode', width: 150 },
    { title: '商品名称', dataIndex: 'productName', key: 'productName', ellipsis: true },
    { title: '监管代码', dataIndex: 'supervisionCode', key: 'supervisionCode', width: 100, render: (_, record) => <Tag color="blue">{record.supervisionCode}</Tag> },
    { title: '关税率', dataIndex: 'tariffRate', key: 'tariffRate', width: 90 },
    { title: '增值税率', dataIndex: 'vatRate', key: 'vatRate', width: 90 },
    { title: '限制条件', dataIndex: 'restrictions', key: 'restrictions', width: 120, render: (val) => val ? <Tag color="orange">{val}</Tag> : <Tag color="green">无</Tag> },
    { title: '更新时间', dataIndex: 'updatedAt', key: 'updatedAt', width: 170, render: (_, record) => dayjs(record.updatedAt).format('YYYY-MM-DD HH:mm') },
  ];

  return (
    <ProTable<CustomsInfo>
      headerTitle="海关信息"
      rowKey="id"
      search={{ labelWidth: 'auto' }}
      request={async (params) => {
        let data = [...mockData];
        if (params.productName) data = data.filter((item) => item.productName.includes(params.productName as string));
        if (params.hsCode) data = data.filter((item) => item.hsCode.includes(params.hsCode as string));
        const page = (params.current || 1) - 1;
        return { data: data.slice(page * (params.pageSize || 10), (page + 1) * (params.pageSize || 10)), total: data.length, success: true };
      }}
      columns={columns}
      pagination={{ pageSize: 10 }}
    />
  );
};

export default CustomsInfoList;
