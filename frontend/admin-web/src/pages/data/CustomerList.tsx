import React, { useState, useRef } from 'react';
import ProTable, { ProColumns, ActionType } from '@ant-design/pro-table';
import {
  Button,
  Tag,
  Modal,
  Form,
  Input,
  Select,
  message,
  Space,
  Drawer,
} from 'antd';
import { PlusOutlined } from '@ant-design/icons';
import dayjs from 'dayjs';

interface CustomerItem {
  id: number;
  customerNo: string;
  nameCn: string;
  nameEn: string;
  contactPerson: string;
  contactPhone: string;
  email: string;
  customerLevel: string;
  businessScope: string;
  isActive: boolean;
  createdAt: string;
  address: string;
  remark: string;
}

const mockCustomers: CustomerItem[] = [
  {
    id: 1,
    customerNo: 'CUS20260001',
    nameCn: '深圳锐科电子科技有限公司',
    nameEn: 'Shenzhen Ruike Electronic Technology Co., Ltd.',
    contactPerson: '张伟',
    contactPhone: '13800138001',
    email: 'zhangwei@ruike.com',
    customerLevel: 'A',
    businessScope: '电子元器件进口',
    isActive: true,
    createdAt: '2026-01-15 09:30:00',
    address: '深圳市南山区科技园南路18号',
    remark: '长期合作客户，信用良好',
  },
  {
    id: 2,
    customerNo: 'CUS20260002',
    nameCn: '广州鑫达贸易有限公司',
    nameEn: 'Guangzhou Xinda Trading Co., Ltd.',
    contactPerson: '李明',
    contactPhone: '13800138002',
    email: 'liming@xinda.com',
    customerLevel: 'B',
    businessScope: '日用消费品出口',
    isActive: true,
    createdAt: '2026-02-20 14:00:00',
    address: '广州市天河区珠江新城华夏路10号',
    remark: '',
  },
  {
    id: 3,
    customerNo: 'CUS20260003',
    nameCn: '上海华仪电子有限公司',
    nameEn: 'Shanghai Huayi Electronics Co., Ltd.',
    contactPerson: '王芳',
    contactPhone: '13800138003',
    email: 'wangfang@huayi.com',
    customerLevel: 'A',
    businessScope: '精密仪器进口',
    isActive: true,
    createdAt: '2026-03-01 11:15:00',
    address: '上海市浦东新区张江高科技园区',
    remark: '需求量大，对时效要求高',
  },
  {
    id: 4,
    customerNo: 'CUS20260004',
    nameCn: '北京中科创新科技有限公司',
    nameEn: 'Beijing Zhongke Innovation Technology Co., Ltd.',
    contactPerson: '赵强',
    contactPhone: '13800138004',
    email: 'zhaoqiang@zhongke.com',
    customerLevel: 'A',
    businessScope: '科研设备进出口',
    isActive: true,
    createdAt: '2026-03-15 08:00:00',
    address: '北京市海淀区中关村南大街5号',
    remark: '科研单位合作，手续复杂',
  },
  {
    id: 5,
    customerNo: 'CUS20260005',
    nameCn: '东莞伟创塑胶制品有限公司',
    nameEn: 'Dongguan Weichuang Plastic Products Co., Ltd.',
    contactPerson: '陈静',
    contactPhone: '13800138005',
    email: 'chenjing@weichuang.com',
    customerLevel: 'B',
    businessScope: '塑胶原料进口',
    isActive: false,
    createdAt: '2026-01-10 10:30:00',
    address: '东莞市长安镇振安中路88号',
    remark: '近期订单减少，暂不活跃',
  },
  {
    id: 6,
    customerNo: 'CUS20260006',
    nameCn: '成都天马微电子有限公司',
    nameEn: 'Chengdu Tianma Microelectronics Co., Ltd.',
    contactPerson: '刘洋',
    contactPhone: '13800138006',
    email: 'liuyang@tianma.com',
    customerLevel: 'C',
    businessScope: '显示面板进口',
    isActive: true,
    createdAt: '2026-04-01 13:45:00',
    address: '成都市高新区天府大道中段688号',
    remark: '新客户，首次合作',
  },
  {
    id: 7,
    customerNo: 'CUS20260007',
    nameCn: '杭州海康威视数字技术股份有限公司',
    nameEn: 'Hikvision Digital Technology Co., Ltd.',
    contactPerson: '周杰',
    contactPhone: '13800138007',
    email: 'zhoujie@hikvision.com',
    customerLevel: 'A',
    businessScope: '安防设备出口',
    isActive: true,
    createdAt: '2026-02-05 09:00:00',
    address: '杭州市滨江区阡陌路555号',
    remark: '上市公司，体量大',
  },
  {
    id: 8,
    customerNo: 'CUS20260008',
    nameCn: '武汉烽火通信科技有限公司',
    nameEn: 'Wuhan Fiberhome Communication Technology Co., Ltd.',
    contactPerson: '吴敏',
    contactPhone: '13800138008',
    email: 'wumin@fiberhome.com',
    customerLevel: 'B',
    businessScope: '通信设备进出口',
    isActive: true,
    createdAt: '2026-03-20 16:30:00',
    address: '武汉市东湖高新区光谷大道88号',
    remark: '',
  },
];

const levelColorMap: Record<string, string> = {
  A: 'red',
  B: 'blue',
  C: 'green',
};

const CustomerList: React.FC = () => {
  const actionRef = useRef<ActionType>();
  const [modalOpen, setModalOpen] = useState(false);
  const [form] = Form.useForm();

  const columns: ProColumns<CustomerItem>[] = [
    {
      title: '客户编号',
      dataIndex: 'customerNo',
      key: 'customerNo',
      width: 140,
      search: false,
    },
    {
      title: '客户名称',
      dataIndex: 'nameCn',
      key: 'nameCn',
      ellipsis: true,
      fieldProps: {
        placeholder: '输入客户名称搜索',
      },
    },
    {
      title: '联系人',
      dataIndex: 'contactPerson',
      key: 'contactPerson',
      width: 100,
      search: false,
    },
    {
      title: '联系电话',
      dataIndex: 'contactPhone',
      key: 'contactPhone',
      width: 130,
      search: false,
    },
    {
      title: '客户等级',
      dataIndex: 'customerLevel',
      key: 'customerLevel',
      width: 90,
      valueType: 'select',
      valueEnum: {
        A: { text: 'A级' },
        B: { text: 'B级' },
        C: { text: 'C级' },
      },
      render: (_, record) => (
        <Tag color={levelColorMap[record.customerLevel]}>
          {record.customerLevel}级
        </Tag>
      ),
    },
    {
      title: '业务范围',
      dataIndex: 'businessScope',
      key: 'businessScope',
      ellipsis: true,
      width: 150,
      search: false,
    },
    {
      title: '状态',
      dataIndex: 'isActive',
      key: 'isActive',
      width: 80,
      valueType: 'select',
      valueEnum: {
        true: { text: '活跃' },
        false: { text: '非活跃' },
      },
      render: (_, record) => (
        <Tag color={record.isActive ? 'success' : 'default'}>
          {record.isActive ? '活跃' : '非活跃'}
        </Tag>
      ),
    },
    {
      title: '创建时间',
      dataIndex: 'createdAt',
      key: 'createdAt',
      width: 170,
      search: false,
      render: (_, record) => dayjs(record.createdAt).format('YYYY-MM-DD HH:mm'),
    },
    {
      title: '操作',
      key: 'action',
      width: 120,
      search: false,
      render: (_, record) => (
        <Space>
          <a href={`/data/customers/${record.id}`}>查看</a>
          <a onClick={() => message.info('编辑功能')}>编辑</a>
        </Space>
      ),
    },
  ];

  const handleCreate = () => {
    form.validateFields().then((values) => {
      message.success('客户创建成功');
      setModalOpen(false);
      form.resetFields();
      actionRef.current?.reload();
    });
  };

  return (
    <>
      <ProTable<CustomerItem>
        headerTitle="客户列表"
        actionRef={actionRef}
        rowKey="id"
        search={{
          labelWidth: 'auto',
        }}
        toolBarRender={() => [
          <Button
            key="create"
            type="primary"
            icon={<PlusOutlined />}
            onClick={() => setModalOpen(true)}
          >
            新建客户
          </Button>,
        ]}
        request={async (params) => {
          // Simulate API request with local filter
          let data = [...mockCustomers];
          if (params.nameCn) {
            data = data.filter((item) =>
              item.nameCn.includes(params.nameCn as string),
            );
          }
          if (params.customerLevel) {
            data = data.filter(
              (item) => item.customerLevel === params.customerLevel,
            );
          }
          if (params.isActive !== undefined && params.isActive !== null) {
            data = data.filter(
              (item) => item.isActive === (params.isActive === 'true' || params.isActive === true),
            );
          }
          const page = (params.current || 1) - 1;
          const pageSize = params.pageSize || 10;
          return {
            data: data.slice(page * pageSize, (page + 1) * pageSize),
            total: data.length,
            success: true,
          };
        }}
        columns={columns}
        pagination={{ pageSize: 10 }}
      />

      <Modal
        title="新建客户"
        open={modalOpen}
        onCancel={() => setModalOpen(false)}
        onOk={handleCreate}
        width={600}
        destroyOnClose
      >
        <Form form={form} layout="vertical">
          <Form.Item
            name="nameCn"
            label="客户名称（中文）"
            rules={[{ required: true, message: '请输入客户名称' }]}
          >
            <Input placeholder="请输入中文名称" />
          </Form.Item>
          <Form.Item name="nameEn" label="客户名称（英文）">
            <Input placeholder="请输入英文名称" />
          </Form.Item>
          <Form.Item
            name="contactPerson"
            label="联系人"
            rules={[{ required: true, message: '请输入联系人' }]}
          >
            <Input placeholder="请输入联系人" />
          </Form.Item>
          <Form.Item
            name="contactPhone"
            label="联系电话"
            rules={[{ required: true, message: '请输入联系电话' }]}
          >
            <Input placeholder="请输入联系电话" />
          </Form.Item>
          <Form.Item name="email" label="邮箱">
            <Input placeholder="请输入邮箱" />
          </Form.Item>
          <Form.Item name="customerLevel" label="客户等级">
            <Select placeholder="选择客户等级">
              <Select.Option value="A">A级</Select.Option>
              <Select.Option value="B">B级</Select.Option>
              <Select.Option value="C">C级</Select.Option>
            </Select>
          </Form.Item>
          <Form.Item name="businessScope" label="业务范围">
            <Input.TextArea rows={2} placeholder="请输入业务范围" />
          </Form.Item>
          <Form.Item name="address" label="地址">
            <Input.TextArea rows={2} placeholder="请输入地址" />
          </Form.Item>
        </Form>
      </Modal>
    </>
  );
};

export default CustomerList;
