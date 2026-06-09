import React, { useState, useRef } from 'react';
import ProTable, { ProColumns, ActionType } from '@ant-design/pro-table';
import { Button, Tag, Space, Modal, Upload, Input, Select, message, Tooltip } from 'antd';
import { UploadOutlined, DownloadOutlined, DeleteOutlined, FileExcelOutlined, FilePdfOutlined, PlusOutlined } from '@ant-design/icons';
import dayjs from 'dayjs';
import api from '../../services/api';

interface DocumentItem {
  id: number;
  document_no: string;
  business_no: string;
  file_name: string;
  file_type: string;
  file_size: number;
  uploader: string;
  created_at: string;
}

const DocumentList: React.FC = () => {
  const actionRef = useRef<ActionType>();
  const [uploadOpen, setUploadOpen] = useState(false);
  const [uploadLoading, setUploadLoading] = useState(false);
  const [searchBusinessNo, setSearchBusinessNo] = useState('');

  const columns: ProColumns<DocumentItem>[] = [
    { title: '文档编号', dataIndex: 'document_no', key: 'document_no', width: 150, search: false },
    { title: '关联业务', dataIndex: 'business_no', key: 'business_no', width: 180,
      fieldProps: { placeholder: '输入业务编号搜索' } },
    { title: '文件名', dataIndex: 'file_name', key: 'file_name', ellipsis: true },
    { title: '类型', dataIndex: 'file_type', key: 'file_type', width: 90, search: false,
      render: (v) => <Tag>{v || '未知'}</Tag> },
    { title: '大小', dataIndex: 'file_size', key: 'file_size', width: 90, search: false,
      render: (v) => v ? `${(Number(v) / 1024).toFixed(1)} KB` : '-' },
    { title: '上传者', dataIndex: 'uploader', key: 'uploader', width: 100, search: false },
    { title: '上传时间', dataIndex: 'created_at', key: 'created_at', width: 170, search: false,
      render: (_, r) => r.created_at ? dayjs(r.created_at).format('YYYY-MM-DD HH:mm') : '-' },
    { title: '操作', key: 'action', width: 160, search: false,
      render: (_, r) => (
        <Space>
          <Tooltip title="下载"><Button size="small" icon={<DownloadOutlined />} onClick={() => api.get(`/documents/${r.id}/download`).then(() => message.success('下载中')).catch(() => message.error('下载失败'))} /></Tooltip>
          <Tooltip title="删除"><Button size="small" danger icon={<DeleteOutlined />} onClick={() => {
            Modal.confirm({ title: '确认删除', content: `确定删除 ${r.file_name} 吗？`, onOk: () => api.delete(`/documents/${r.id}`).then(() => { message.success('已删除'); actionRef.current?.reload(); }) });
          }} /></Tooltip>
        </Space>
      ),
    },
  ];

  const handleUpload = async () => {
    Modal.info({ title: '上传文档', content: '请使用后端 POST /documents/upload 接口上传文件。前端上传组件需要配合后端文件接收。' });
  };

  return (
    <>
      <ProTable<DocumentItem>
        headerTitle="文档管理" actionRef={actionRef} rowKey="id" search={{ labelWidth: 'auto' }}
        toolBarRender={() => [
          <Button key="upload" type="primary" icon={<UploadOutlined />} onClick={handleUpload}>上传文档</Button>,
          <Button key="parse" icon={<FileExcelOutlined />} onClick={() => {
            Modal.confirm({ title: '解析 Excel', content: '输入业务编号', onOk: () => api.post('/documents/parse-excel', { business_no: searchBusinessNo || undefined }).then(() => message.success('解析完成')).catch(() => message.error('解析失败')) });
          }}>解析Excel</Button>,
          <Button key="export" icon={<FilePdfOutlined />} onClick={() => {
            Modal.confirm({ title: '批量导出PDF', content: '输入业务编号', onOk: () => api.post('/documents/export-pdfs', { business_no: searchBusinessNo || undefined }).then(() => message.success('导出完成')).catch(() => message.error('导出失败')) });
          }}>导出PDF</Button>,
        ]}
        request={async (params) => {
          try {
            const res: any = await api.get(`/documents/${(params.business_no as string) || 'all'}`, {
              params: { page: (params.current || 1) - 1, size: params.pageSize || 10 },
            });
            const data = Array.isArray(res.data) ? res.data : res.data?.content || [];
            return { data, total: res.data?.total_elements || data.length, success: true };
          } catch { return { data: [], total: 0, success: false }; }
        }}
        columns={columns} pagination={{ pageSize: 10, showSizeChanger: true, showQuickJumper: true, showTotal: (total: number) => `共 ${total} 条`, pageSizeOptions: ["10","20","50","100"] }}
      />
    </>
  );
};

export default DocumentList;
