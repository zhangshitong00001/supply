import React, { useEffect, useState } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { Card, Descriptions, Tag, Table, Space, Button, Tabs, Spin, message, Modal, Form, Input, Select, InputNumber } from 'antd';
import { ArrowLeftOutlined, EditOutlined, StopOutlined, CheckOutlined, PlusOutlined } from '@ant-design/icons';
import dayjs from 'dayjs';
import { customerService } from '../../services/customerService';

interface CustomerData {
  id: number; customer_no: string; name_cn: string; name_en: string;
  credit_code: string; customs_code: string; contact_person: string;
  contact_phone: string; contact_email: string; address: string;
  customer_level: string; business_scope: any; is_active: boolean;
  created_at: string; updated_at: string; finance: any;
  addresses: any[]; special_requirements: any[];
}

const levelColorMap: Record<string, string> = { A: 'red', B: 'blue', C: 'green', D: 'default' };
const addressColumns = [
  { title: '地址名称', dataIndex: 'address_name', key: 'address_name', width: 100 },
  { title: '省', dataIndex: 'province', key: 'province', width: 80 },
  { title: '市', dataIndex: 'city', key: 'city', width: 80 },
  { title: '区', dataIndex: 'district', key: 'district', width: 80 },
  { title: '详细地址', dataIndex: 'detail_address', key: 'detail_address' },
  { title: '联系人', dataIndex: 'contact_person', key: 'contact_person', width: 100 },
  { title: '联系电话', dataIndex: 'contact_phone', key: 'contact_phone', width: 130 },
  { title: '默认', dataIndex: 'is_default', key: 'is_default', width: 80,
    render: (v: boolean) => v ? <Tag color="blue">默认</Tag> : '-' },
];
const requirementColumns = [
  { title: '类型', dataIndex: 'requirement_type', key: 'requirement_type', width: 120 },
  { title: '内容', dataIndex: 'content', key: 'content' },
  { title: '产品关键词', dataIndex: 'product_keywords', key: 'product_keywords',
    render: (v: any) => v ? JSON.stringify(v) : '-' },
];

const CustomerDetail: React.FC = () => {
  const { id } = useParams<{ id: string }>();
  const navigate = useNavigate();
  const [loading, setLoading] = useState(true);
  const [customer, setCustomer] = useState<CustomerData | null>(null);
  const [editOpen, setEditOpen] = useState(false);
  const [editLoading, setEditLoading] = useState(false);
  const [addrOpen, setAddrOpen] = useState(false);
  const [form] = Form.useForm();
  const [addrForm] = Form.useForm();

  const loadCustomer = async () => {
    if (!id) return;
    try { setLoading(true); const data: any = await customerService.getCustomer(id); setCustomer(data); }
    catch { message.error('加载失败'); }
    finally { setLoading(false); }
  };
  useEffect(() => { loadCustomer(); }, [id]);

  const handleEdit = () => {
    form.setFieldsValue(customer);
    setEditOpen(true);
  };

  const handleSaveEdit = async () => {
    try {
      const values = await form.validateFields();
      setEditLoading(true);
      await customerService.updateCustomer(customer!.id, values);
      message.success('更新成功'); setEditOpen(false); loadCustomer();
    } catch (err: any) { if (!err?.errorFields) message.error('更新失败'); }
    finally { setEditLoading(false); }
  };

  const handleToggleStatus = () => {
    Modal.confirm({
      title: customer?.is_active ? '确认停用' : '确认启用',
      content: customer?.is_active ? '停用后该客户将无法创建新业务' : '启用该客户',
      onOk: async () => {
        await customerService.updateCustomer(customer!.id, { is_active: !customer!.is_active });
        message.success(customer?.is_active ? '已停用' : '已启用');
        loadCustomer();
      },
    });
  };

  const handleAddAddress = async () => {
    try {
      const values = await addrForm.validateFields();
      await customerService.addCustomerAddress(customer!.customer_no, values);
      message.success('地址添加成功'); setAddrOpen(false); loadCustomer();
    } catch (err: any) { if (!err?.errorFields) message.error('添加失败'); }
  };

  if (loading) return <div style={{ textAlign: 'center', padding: 100 }}><Spin size="large" /></div>;
  if (!customer) return <div style={{ textAlign: 'center', padding: 100 }}>客户不存在</div>;

  const tabItems = [
    { key: 'basic', label: '基本信息', children: (
      <Descriptions bordered column={2} size="middle">
        <Descriptions.Item label="客户编号">{customer.customer_no}</Descriptions.Item>
        <Descriptions.Item label="客户等级"><Tag color={levelColorMap[customer.customer_level] || 'default'}>{customer.customer_level}级</Tag></Descriptions.Item>
        <Descriptions.Item label="中文名称">{customer.name_cn}</Descriptions.Item>
        <Descriptions.Item label="英文名称">{customer.name_en || '-'}</Descriptions.Item>
        <Descriptions.Item label="联系人">{customer.contact_person || '-'}</Descriptions.Item>
        <Descriptions.Item label="联系电话">{customer.contact_phone || '-'}</Descriptions.Item>
        <Descriptions.Item label="邮箱">{customer.contact_email || '-'}</Descriptions.Item>
        <Descriptions.Item label="统一信用代码">{customer.credit_code || '-'}</Descriptions.Item>
        <Descriptions.Item label="状态"><Tag color={customer.is_active ? 'success' : 'default'}>{customer.is_active ? '活跃' : '非活跃'}</Tag></Descriptions.Item>
        <Descriptions.Item label="海关编码">{customer.customs_code || '-'}</Descriptions.Item>
        <Descriptions.Item label="创建时间">{customer.created_at ? dayjs(customer.created_at).format('YYYY-MM-DD HH:mm:ss') : '-'}</Descriptions.Item>
        <Descriptions.Item label="地址" span={2}>{customer.address || '-'}</Descriptions.Item>
      </Descriptions>
    )},
    { key: 'addresses', label: '地址管理', children: (
      <>
        <Button type="dashed" icon={<PlusOutlined />} style={{ marginBottom: 12 }} onClick={() => { addrForm.resetFields(); setAddrOpen(true); }}>添加地址</Button>
        {customer.addresses?.length ? <Table columns={addressColumns} dataSource={customer.addresses} rowKey="id" pagination={false} /> : <p>暂无</p>}
      </>
    )},
    { key: 'requirements', label: '特殊需求', children: customer.special_requirements?.length
      ? <Table columns={requirementColumns} dataSource={customer.special_requirements} rowKey="id" pagination={false} />
      : <p>暂无特殊需求</p> },
    { key: 'finance', label: '财务信息', children: customer.finance ? (
      <Descriptions bordered column={2} size="middle">
        <Descriptions.Item label="发票抬头">{customer.finance.invoice_title || '-'}</Descriptions.Item>
        <Descriptions.Item label="税号">{customer.finance.tax_no || '-'}</Descriptions.Item>
        <Descriptions.Item label="开户行">{customer.finance.bank_name || '-'}</Descriptions.Item>
        <Descriptions.Item label="银行账号">{customer.finance.bank_account || '-'}</Descriptions.Item>
        <Descriptions.Item label="信用额度">{customer.finance.credit_limit ?? '-'}</Descriptions.Item>
        <Descriptions.Item label="放行权限">{customer.finance.release_permission ? '有' : '无'}</Descriptions.Item>
      </Descriptions>
    ) : <p>暂无财务信息</p> },
  ];

  return (
    <div>
      <Space style={{ marginBottom: 16 }}>
        <Button icon={<ArrowLeftOutlined />} onClick={() => navigate('/data/customers')}>返回</Button>
        <Button icon={<EditOutlined />} onClick={handleEdit}>编辑</Button>
        <Button icon={customer.is_active ? <StopOutlined /> : <CheckOutlined />}
          danger={customer.is_active} onClick={handleToggleStatus}>
          {customer.is_active ? '停用' : '启用'}
        </Button>
      </Space>
      <Card title={`客户详情 - ${customer.name_cn}`}><Tabs items={tabItems} /></Card>

      <Modal title="编辑客户" open={editOpen} onCancel={() => setEditOpen(false)} onOk={handleSaveEdit} confirmLoading={editLoading} width={600} destroyOnClose>
        <Form form={form} layout="vertical">
          <Form.Item name="name_cn" label="中文名称"><Input /></Form.Item>
          <Form.Item name="name_en" label="英文名称"><Input /></Form.Item>
          <Form.Item name="contact_person" label="联系人"><Input /></Form.Item>
          <Form.Item name="contact_phone" label="联系电话"><Input /></Form.Item>
          <Form.Item name="contact_email" label="邮箱"><Input /></Form.Item>
          <Form.Item name="customer_level" label="客户等级"><Select options={['A','B','C','D'].map(v=>({value:v,label:v+'级'}))} /></Form.Item>
          <Form.Item name="address" label="地址"><Input.TextArea rows={2} /></Form.Item>
        </Form>
      </Modal>

      <Modal title="添加地址" open={addrOpen} onCancel={() => setAddrOpen(false)} onOk={handleAddAddress} destroyOnClose>
        <Form form={addrForm} layout="vertical">
          <Form.Item name="address_name" label="地址名称"><Input placeholder="如：收货地址" /></Form.Item>
          <Form.Item name="province" label="省"><Input /></Form.Item>
          <Form.Item name="city" label="市"><Input /></Form.Item>
          <Form.Item name="district" label="区"><Input /></Form.Item>
          <Form.Item name="detail_address" label="详细地址"><Input.TextArea rows={2} /></Form.Item>
          <Form.Item name="contact_person" label="联系人"><Input /></Form.Item>
          <Form.Item name="contact_phone" label="联系电话"><Input /></Form.Item>
        </Form>
      </Modal>
    </div>
  );
};

export default CustomerDetail;
