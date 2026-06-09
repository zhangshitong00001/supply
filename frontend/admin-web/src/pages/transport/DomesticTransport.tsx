import React, { useRef, useState } from 'react';
import ProTable, { ProColumns, ActionType } from '@ant-design/pro-table';
import { Button, Tag, message, Modal, Form, Input, InputNumber, DatePicker } from 'antd';
import { PlusOutlined } from '@ant-design/icons';
import dayjs from 'dayjs';
import api from '../../services/api';

interface TItem { id: number; transport_no: string; business_no: string; vehicle_plate: string; driver_name: string; driver_phone: string; pickup_location: string; delivery_location: string; pickup_time: string; delivery_time: string; freight_charge: number; status: string; }

const sMap: Record<string, string> = { PENDING: 'default', IN_TRANSIT: 'processing', COMPLETED: 'success' };
const sName: Record<string, string> = { PENDING: '待提货', IN_TRANSIT: '运输中', COMPLETED: '已完成' };

const DomesticTransport: React.FC = () => {
  const actionRef = useRef<ActionType>();
  const [modalOpen, setModalOpen] = useState(false);
  const [saveLoading, setSaveLoading] = useState(false);
  const [form] = Form.useForm();

  const columns: ProColumns<TItem>[] = [
    { title: '运输编号', dataIndex: 'transport_no', key: 'transport_no', width: 170, search: false },
    { title: '业务编号', dataIndex: 'business_no', key: 'business_no', width: 160 },
    { title: '车牌号', dataIndex: 'vehicle_plate', key: 'vehicle_plate', width: 120, search: false },
    { title: '司机', dataIndex: 'driver_name', key: 'driver_name', width: 90 },
    { title: '提货地点', dataIndex: 'pickup_location', key: 'pickup_location', ellipsis: true },
    { title: '送达地点', dataIndex: 'delivery_location', key: 'delivery_location', ellipsis: true },
    { title: '运费', dataIndex: 'freight_charge', key: 'freight_charge', width: 100, search: false, render: (_, r) => r.freight_charge ? `¥${Number(r.freight_charge).toLocaleString()}` : '-' },
    { title: '状态', dataIndex: 'status', key: 'status', width: 90, render: (_, r) => <Tag color={sMap[r.status]||'default'}>{sName[r.status]||r.status}</Tag> },
  ];

  const handleCreate = async () => {
    try { const v = await form.validateFields(); setSaveLoading(true); await api.post('/transport/domestic', v); message.success('创建成功'); setModalOpen(false); form.resetFields(); actionRef.current?.reload(); }
    catch (err: any) { if (!err?.errorFields) message.error(err?.response?.data?.message || '创建失败'); } finally { setSaveLoading(false); }
  };

  return (
    <>
      <ProTable<TItem> headerTitle="国内运输" actionRef={actionRef} rowKey="id" search={{ labelWidth: 'auto' }}
        toolBarRender={() => [<Button key="new" type="primary" icon={<PlusOutlined />} onClick={() => { form.resetFields(); setModalOpen(true); }}>新增运输</Button>]}
        request={async (params) => {
          try {
            const query: any = { page: (params.current||1)-1, size: params.pageSize||10 };
            if (params.business_no) query.business_no = params.business_no;
            const res: any = await api.get('/transport/domestic', { params: query });
            return { data: res.data?.content || [], total: res.data?.total_elements || 0, success: true };
          } catch { return { data:[], total:0, success:false }; }
        }} columns={columns} pagination={{ pageSize: 10, showSizeChanger: true, showQuickJumper: true, showTotal: (total: number) => `共 ${total} 条`, pageSizeOptions: ["10","20","50","100"] }} />
      <Modal title="新增国内运输" open={modalOpen} onCancel={() => setModalOpen(false)} onOk={handleCreate} confirmLoading={saveLoading} width={500} destroyOnClose>
        <Form form={form} layout="vertical">
          <Form.Item name="business_no" label="业务编号" rules={[{ required: true }]}><Input /></Form.Item>
          <Form.Item name="vehicle_plate" label="车牌号"><Input /></Form.Item>
          <Form.Item name="driver_name" label="司机姓名"><Input /></Form.Item>
          <Form.Item name="driver_phone" label="司机电话"><Input /></Form.Item>
          <Form.Item name="pickup_address" label="提货地点"><Input /></Form.Item>
          <Form.Item name="delivery_address" label="送达地点"><Input /></Form.Item>
          <Form.Item name="pickup_time" label="提货时间"><DatePicker showTime style={{ width: '100%' }} /></Form.Item>
          <Form.Item name="estimated_fee" label="运费(¥)"><InputNumber min={0} style={{ width: '100%' }} /></Form.Item>
        </Form>
      </Modal>
    </>
  );
};
export default DomesticTransport;
