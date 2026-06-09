import React, { useRef, useState } from 'react';
import ProTable, { ProColumns, ActionType } from '@ant-design/pro-table';
import { Button, Tag, message, Modal, Form, Input, InputNumber, Select } from 'antd';
import { PlusOutlined } from '@ant-design/icons';
import dayjs from 'dayjs';
import api from '../../services/api';

interface WItem { id: number; record_no: string; business_no: string; warehouse_name: string; operation_type: string; product_name: string; quantity: number; unit: string; status: string; operated_at: string; }

const sMap: Record<string, string> = { PENDING: 'default', IN_PROGRESS: 'processing', COMPLETED: 'success' };
const sName: Record<string, string> = { PENDING: '待处理', IN_PROGRESS: '进行中', COMPLETED: '已完成' };

const WarehouseManagement: React.FC = () => {
  const actionRef = useRef<ActionType>();
  const [modalOpen, setModalOpen] = useState(false);
  const [saveLoading, setSaveLoading] = useState(false);
  const [form] = Form.useForm();

  const columns: ProColumns<WItem>[] = [
    { title: '记录编号', dataIndex: 'record_no', key: 'record_no', width: 170, search: false },
    { title: '业务编号', dataIndex: 'business_no', key: 'business_no', width: 160 },
    { title: '仓库', dataIndex: 'warehouse_name', key: 'warehouse_name', width: 130 },
    { title: '操作', dataIndex: 'operation_type', key: 'operation_type', width: 80,
      render: (v) => <Tag color={v==='IN'?'blue':v==='OUT'?'green':'default'}>{v==='IN'?'入库':v==='OUT'?'出库':v}</Tag> },
    { title: '产品', dataIndex: 'product_name', key: 'product_name', ellipsis: true },
    { title: '数量', dataIndex: 'quantity', key: 'quantity', width: 80, search: false },
    { title: '状态', dataIndex: 'status', key: 'status', width: 90,
      render: (_, r) => <Tag color={sMap[r.status]||'default'}>{sName[r.status]||r.status}</Tag> },
    { title: '时间', dataIndex: 'operated_at', key: 'operated_at', width: 150,
      render: (_, r) => r.operated_at ? dayjs(r.operated_at).format('MM-DD HH:mm') : '-' },
  ];

  const handleCreate = async () => {
    try { const v = await form.validateFields(); setSaveLoading(true); await api.post('/warehouse/records', v); message.success('创建成功'); setModalOpen(false); form.resetFields(); actionRef.current?.reload(); }
    catch (err: any) { if (!err?.errorFields) message.error(err?.response?.data?.message || '创建失败'); } finally { setSaveLoading(false); }
  };

  return (
    <>
      <ProTable<WItem> headerTitle="仓储管理" actionRef={actionRef} rowKey="id" search={{ labelWidth: 'auto' }}
        toolBarRender={() => [<Button key="new" type="primary" icon={<PlusOutlined />} onClick={() => { form.resetFields(); setModalOpen(true); }}>新增仓储操作</Button>]}
        request={async (params) => {
          try {
            const query: any = { page: (params.current||1)-1, size: params.pageSize||10 };
            if (params.business_no) query.business_no = params.business_no;
            const res: any = await api.get('/warehouse/records', { params: query });
            return { data: res.data?.content || [], total: res.data?.total_elements || 0, success: true };
          } catch { return { data:[], total:0, success:false }; }
        }} columns={columns} pagination={{ pageSize: 10, showSizeChanger: true, showQuickJumper: true, showTotal: (total: number) => `共 ${total} 条`, pageSizeOptions: ["10","20","50","100"] }} />
      <Modal title="新增仓储操作" open={modalOpen} onCancel={() => setModalOpen(false)} onOk={handleCreate} confirmLoading={saveLoading} width={500} destroyOnClose>
        <Form form={form} layout="vertical">
          <Form.Item name="business_no" label="业务编号" rules={[{required:true}]}><Input /></Form.Item>
          <Form.Item name="operation_type" label="操作类型"><Select options={[{value:'IN',label:'入库'},{value:'OUT',label:'出库'},{value:'STORAGE',label:'存储'}]} /></Form.Item>
          <Form.Item name="product_name" label="产品名称"><Input /></Form.Item>
          <Form.Item name="quantity" label="数量"><InputNumber min={0} style={{width:'100%'}} /></Form.Item>
          <Form.Item name="unit" label="单位"><Input placeholder="如：个、kg、吨" /></Form.Item>
        </Form>
      </Modal>
    </>
  );
};
export default WarehouseManagement;
