import React, { useRef, useState } from 'react';
import ProTable, { ProColumns, ActionType } from '@ant-design/pro-table';
import { Button, Tag, Space, message, Modal, Form, Input, InputNumber, Select, DatePicker } from 'antd';
import { PlusOutlined } from '@ant-design/icons';
import dayjs from 'dayjs';
import api from '../../services/api';

interface TItem { id: number; transport_no: string; business_no: string; carrier: string; vessel_name: string; voyage_no: string; pol: string; pod: string; etd: string; eta: string; container_no: string; freight_charge: number; status: string; }

const sMap: Record<string, string> = { IN_TRANSIT: 'processing', ARRIVED: 'blue', COMPLETED: 'success', ABNORMAL: 'error' };
const sName: Record<string, string> = { IN_TRANSIT: '运输中', ARRIVED: '已到港', COMPLETED: '已完成', ABNORMAL: '异常' };

const InternationalTransport: React.FC = () => {
  const actionRef = useRef<ActionType>();
  const [modalOpen, setModalOpen] = useState(false);
  const [saveLoading, setSaveLoading] = useState(false);
  const [form] = Form.useForm();

  const columns: ProColumns<TItem>[] = [
    { title: '运输编号', dataIndex: 'transport_no', key: 'transport_no', width: 170, search: false },
    { title: '业务编号', dataIndex: 'business_no', key: 'business_no', width: 160 },
    { title: '船公司', dataIndex: 'carrier', key: 'carrier', width: 120 },
    { title: '船名', dataIndex: 'vessel_name', key: 'vessel_name', width: 160, search: false },
    { title: 'ETD', dataIndex: 'etd', key: 'etd', width: 110, render: (_, r) => r.etd ? dayjs(r.etd).format('YYYY-MM-DD') : '-' },
    { title: 'ETA', dataIndex: 'eta', key: 'eta', width: 110, render: (_, r) => r.eta ? dayjs(r.eta).format('YYYY-MM-DD') : '-' },
    { title: '箱号', dataIndex: 'container_no', key: 'container_no', width: 130, search: false },
    { title: '运费(USD)', dataIndex: 'freight_charge', key: 'freight_charge', width: 110, search: false, render: (_, r) => r.freight_charge ? `$${Number(r.freight_charge).toLocaleString()}` : '-' },
    { title: '状态', dataIndex: 'status', key: 'status', width: 90,
      render: (_, r) => <Tag color={sMap[r.status] || 'default'}>{sName[r.status] || r.status}</Tag> },
  ];

  const handleCreate = async () => {
    try { const v = await form.validateFields(); setSaveLoading(true); await api.post('/transport/international', v); message.success('创建成功'); setModalOpen(false); form.resetFields(); actionRef.current?.reload(); }
    catch (err: any) { if (!err?.errorFields) message.error(err?.response?.data?.message || '创建失败'); } finally { setSaveLoading(false); }
  };

  return (
    <>
      <ProTable<TItem> headerTitle="国际运输" actionRef={actionRef} rowKey="id" search={{ labelWidth: 'auto' }}
        toolBarRender={() => [<Button key="new" type="primary" icon={<PlusOutlined />} onClick={() => { form.resetFields(); setModalOpen(true); }}>新增运输</Button>]}
        request={async (params) => {
          try {
            const query: any = { page: (params.current||1)-1, size: params.pageSize||10 };
            if (params.business_no) query.business_no = params.business_no;
            const res: any = await api.get('/transport/international', { params: query });
            return { data: res.data?.content || [], total: res.data?.total_elements || 0, success: true };
          } catch { return { data:[], total:0, success:false }; }
        }} columns={columns} pagination={{ pageSize: 10, showSizeChanger: true, showQuickJumper: true, showTotal: (total: number) => `共 ${total} 条`, pageSizeOptions: ["10","20","50","100"] }} />
      <Modal title="新增国际运输" open={modalOpen} onCancel={() => setModalOpen(false)} onOk={handleCreate} confirmLoading={saveLoading} width={600} destroyOnClose>
        <Form form={form} layout="vertical">
          <Form.Item name="business_no" label="业务编号" rules={[{ required: true }]}><Input /></Form.Item>
          <Form.Item name="carrier" label="船公司"><Input /></Form.Item>
          <Form.Item name="vessel_name" label="船名"><Input /></Form.Item>
          <Form.Item name="voyage_no" label="航次"><Input /></Form.Item>
          <Form.Item name="port_of_loading" label="起运港"><Input /></Form.Item>
          <Form.Item name="port_of_discharge" label="目的港"><Input /></Form.Item>
          <Form.Item name="etd" label="预计开船"><DatePicker style={{ width: '100%' }} /></Form.Item>
          <Form.Item name="eta" label="预计到港"><DatePicker style={{ width: '100%' }} /></Form.Item>
          <Form.Item name="container_no" label="箱号"><Input /></Form.Item>
          <Form.Item name="freight_charge" label="运费(USD)"><InputNumber min={0} style={{ width: '100%' }} /></Form.Item>
        </Form>
      </Modal>
    </>
  );
};
export default InternationalTransport;
