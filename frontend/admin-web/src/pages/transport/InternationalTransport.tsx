import React, { useRef } from 'react';
import ProTable, { ProColumns, ActionType } from '@ant-design/pro-table';
import { Button, Tag, message, Space } from 'antd';
import { PlusOutlined } from '@ant-design/icons';
import dayjs from 'dayjs';

interface TransportItem {
  id: number;
  transportNo: string;
  businessNo: string;
  carrier: string;
  vesselName: string;
  voyageNo: string;
  pol: string;
  pod: string;
  etd: string;
  eta: string;
  containerNo: string;
  freightCharge: number;
  status: string;
}

const mockData: TransportItem[] = [
  { id: 1, transportNo: 'IT20260601001', businessNo: 'BO20260601001', carrier: '长荣海运', vesselName: 'EVER FORTUNE', voyageNo: 'EF2406E', pol: '釜山', pod: '深圳蛇口', etd: '2026-06-05', eta: '2026-06-10', containerNo: 'EOLU1234567', freightCharge: 2850, status: '运输中' },
  { id: 2, transportNo: 'IT20260530001', businessNo: 'BO20260530001', carrier: '马士基航运', vesselName: 'MAERSK MCKINNEY', voyageNo: 'MM2405W', pol: '上海', pod: '洛杉矶', etd: '2026-05-30', eta: '2026-06-15', containerNo: 'MSKU9876543', freightCharge: 4200, status: '已到港' },
  { id: 3, transportNo: 'IT20260528001', businessNo: 'BO20260527002', carrier: '中远海运', vesselName: 'COSCO SHIPPING', voyageNo: 'CS2405E', pol: '宁波', pod: '汉堡', etd: '2026-05-28', eta: '2026-06-25', containerNo: 'COSU5551234', freightCharge: 5600, status: '运输中' },
  { id: 4, transportNo: 'IT20260525001', businessNo: 'BO20260525001', carrier: '韩进海运', vesselName: 'HANJIN GDYNIA', voyageNo: 'HJ2405E', pol: '釜山', pod: '胡志明', etd: '2026-05-25', eta: '2026-06-02', containerNo: 'HANU1112223', freightCharge: 1800, status: '已完成' },
  { id: 5, transportNo: 'IT20260520001', businessNo: 'BO20260520001', carrier: '达飞轮船', vesselName: 'CMA CGM', voyageNo: 'CMA2405W', pol: '深圳', pod: '纽约', etd: '2026-05-20', eta: '2026-06-20', containerNo: 'CMAU4445556', freightCharge: 6500, status: '运输中' },
  { id: 6, transportNo: 'IT20260515001', businessNo: 'BO20260515001', carrier: '赫伯罗特', vesselName: 'HAPAG LLOYD', voyageNo: 'HL2405E', pol: '青岛', pod: '东京', etd: '2026-05-15', eta: '2026-05-22', containerNo: 'HPLU7778889', freightCharge: 2200, status: '已完成' },
];

const statusMap: Record<string, string> = {
  '运输中': 'processing',
  '已到港': 'blue',
  '已完成': 'success',
  '异常': 'error',
};

const InternationalTransport: React.FC = () => {
  const actionRef = useRef<ActionType>();

  const columns: ProColumns<TransportItem>[] = [
    { title: '运输编号', dataIndex: 'transportNo', key: 'transportNo', width: 160, search: false },
    { title: '业务编号', dataIndex: 'businessNo', key: 'businessNo', width: 160 },
    { title: '船公司', dataIndex: 'carrier', key: 'carrier', width: 120 },
    { title: '船名', dataIndex: 'vesselName', key: 'vesselName', width: 160, search: false },
    { title: '航次', dataIndex: 'voyageNo', key: 'voyageNo', width: 100, search: false },
    { title: '起运港', dataIndex: 'pol', key: 'pol', width: 90 },
    { title: '目的港', dataIndex: 'pod', key: 'pod', width: 100 },
    { title: '预计开船', dataIndex: 'etd', key: 'etd', width: 110, render: (_, r) => dayjs(r.etd).format('YYYY-MM-DD') },
    { title: '预计到港', dataIndex: 'eta', key: 'eta', width: 110, render: (_, r) => dayjs(r.eta).format('YYYY-MM-DD') },
    { title: '箱号', dataIndex: 'containerNo', key: 'containerNo', width: 130, search: false },
    { title: '运费(USD)', dataIndex: 'freightCharge', key: 'freightCharge', width: 110, search: false, render: (_, r) => `$${r.freightCharge.toLocaleString()}` },
    {
      title: '状态', dataIndex: 'status', key: 'status', width: 90,
      valueType: 'select',
      valueEnum: { '运输中': { text: '运输中' }, '已到港': { text: '已到港' }, '已完成': { text: '已完成' } },
      render: (_, r) => <Tag color={statusMap[r.status]}>{r.status}</Tag>,
    },
    { title: '操作', key: 'action', width: 120, search: false, render: () => <Space><a>查看</a><a>编辑</a></Space> },
  ];

  return (
    <ProTable<TransportItem>
      headerTitle="国际运输管理"
      actionRef={actionRef}
      rowKey="id"
      search={{ labelWidth: 'auto' }}
      toolBarRender={() => [<Button key="create" type="primary" icon={<PlusOutlined />}>新增运输</Button>]}
      request={async (params) => {
        let data = [...mockData];
        if (params.businessNo) data = data.filter((i) => i.businessNo.includes(params.businessNo as string));
        if (params.carrier) data = data.filter((i) => i.carrier.includes(params.carrier as string));
        if (params.status) data = data.filter((i) => i.status === params.status);
        const page = (params.current || 1) - 1;
        return { data: data.slice(page * (params.pageSize || 10), (page + 1) * (params.pageSize || 10)), total: data.length, success: true };
      }}
      columns={columns}
      pagination={{ pageSize: 10 }}
    />
  );
};

export default InternationalTransport;
