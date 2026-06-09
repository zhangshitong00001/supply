import React, { useState, useEffect } from 'react';
import { Routes, Route, useNavigate, useLocation } from 'react-router-dom';
import ProLayout, { PageContainer } from '@ant-design/pro-layout';
import type { MenuDataItem } from '@ant-design/pro-layout';
import {
  DashboardOutlined,
  DatabaseOutlined,
  ShoppingCartOutlined,
  ToolOutlined,
  DollarOutlined,
  BarChartOutlined,
  SettingOutlined,
  LogoutOutlined,
  FileTextOutlined,
  BellOutlined,
  CloudServerOutlined,
} from '@ant-design/icons';
import { Dropdown, Avatar, message } from 'antd';
import { useAuthStore } from './store/useAuthStore';

// Pages
import Login from './pages/Login';
import Register from './pages/Register';
import Dashboard from './pages/Dashboard';

// Data pages
import CustomerList from './pages/data/CustomerList';
import CustomerDetail from './pages/data/CustomerDetail';
import SupplierList from './pages/data/SupplierList';
import CustomsInfoList from './pages/data/CustomsInfoList';

// Business Development pages
import InquiryList from './pages/business/InquiryList';
import QuotationList from './pages/business/QuotationList';
import ContractList from './pages/business/ContractList';

// Operation pages
import OperationWorkbench from './pages/operation/Workbench';
import OrderCreation from './pages/operation/OrderCreation';
import BusinessDetail from './pages/operation/BusinessDetail';
import InternationalTransport from './pages/transport/InternationalTransport';
import DomesticTransport from './pages/transport/DomesticTransport';
import CustomsClearance from './pages/customs/CustomsClearance';
import WarehouseManagement from './pages/warehouse/WarehouseManagement';
import CertificateManagement from './pages/certificate/CertificateManagement';

// Finance pages
import AccountsReceivable from './pages/finance/AccountsReceivable';
import AccountsPayable from './pages/finance/AccountsPayable';
import SettlementOverview from './pages/finance/SettlementOverview';

// Analytics pages
import AnalyticsDashboard from './pages/analytics/Dashboard';
import FullDataQuery from './pages/analytics/FullDataQuery';

// System pages
import UserManagement from './pages/system/UserManagement';

// Document pages
import DocumentList from './pages/document/DocumentList';

// Notification pages
import NotificationCenter from './pages/notification/NotificationCenter';

// Integration pages
import IntegrationManagement from './pages/integration/IntegrationManagement';

const menuData: MenuDataItem[] = [
  {
    path: '/dashboard',
    name: '仪表盘',
    icon: <DashboardOutlined />,
  },
  {
    path: '/data',
    name: '基础数据',
    icon: <DatabaseOutlined />,
    children: [
      { path: '/data/customers', name: '客户管理' },
      { path: '/data/customers/:id', name: '客户详情', hideInMenu: true },
      { path: '/data/suppliers', name: '供应商管理' },
      { path: '/data/customs-info', name: '海关信息' },
    ],
  },
  {
    path: '/business-development',
    name: '业务拓展',
    icon: <ShoppingCartOutlined />,
    children: [
      { path: '/business-development/inquiries', name: '询价管理' },
      { path: '/business-development/quotations', name: '报价管理' },
      { path: '/business-development/contracts', name: '合同管理' },
    ],
  },
  {
    path: '/operation',
    name: '运营管理',
    icon: <ToolOutlined />,
    children: [
      { path: '/operation/workbench', name: '运营工作台' },
      { path: '/operation/order-creation', name: '建单' },
      { path: '/operation/business/:businessNo', name: '业务详情', hideInMenu: true },
      { path: '/operation/international-transport', name: '国际运输' },
      { path: '/operation/domestic-transport', name: '国内运输' },
      { path: '/operation/customs-clearance', name: '报关管理' },
      { path: '/operation/warehouse', name: '仓储管理' },
      { path: '/operation/certificate', name: '办证管理' },
      { path: '/operation/documents', name: '文档管理' },
    ],
  },
  {
    path: '/finance',
    name: '财务管理',
    icon: <DollarOutlined />,
    children: [
      { path: '/finance/accounts-receivable', name: '应收账款' },
      { path: '/finance/accounts-payable', name: '应付账款' },
      { path: '/finance/settlement', name: '结算总览' },
    ],
  },
  {
    path: '/analytics',
    name: '统计分析',
    icon: <BarChartOutlined />,
    children: [
      { path: '/analytics/dashboard', name: '分析看板' },
      { path: '/analytics/full-query', name: '全量数据查询' },
    ],
  },
  {
    path: '/system',
    name: '系统设置',
    icon: <SettingOutlined />,
    children: [
      { path: '/system/users', name: '用户管理' },
      { path: '/system/notifications', name: '通知中心' },
      { path: '/system/integration', name: '系统集成' },
    ],
  },
];

const App: React.FC = () => {
  const navigate = useNavigate();
  const location = useLocation();
  const { user, token, logout } = useAuthStore();
  const [pathname, setPathname] = useState(location.pathname);

  const { fetchUser } = useAuthStore();

  useEffect(() => {
    if (token) {
      fetchUser();
    }
  }, []);

  useEffect(() => {
    if (location.pathname !== '/login' && !token) {
      navigate('/login');
    }
  }, [location.pathname, token, navigate]);

  useEffect(() => {
    setPathname(location.pathname);
  }, [location.pathname]);

  if (location.pathname === '/login' || location.pathname === '/register') {
    return (
      <Routes>
        <Route path="/login" element={<Login />} />
        <Route path="/register" element={<Register />} />
      </Routes>
    );
  }

  const handleMenuClick = (path: string) => {
    navigate(path);
  };

  const avatarMenuItems = [
    {
      key: 'logout',
      icon: <LogoutOutlined />,
      label: '退出登录',
    },
  ];

  const onAvatarMenuClick = ({ key }: { key: string }) => {
    if (key === 'logout') {
      logout();
      navigate('/login');
      message.success('已退出登录');
    }
  };

  return (
    <ProLayout
      title="川良供应链管理系统"
      logo={null}
      layout="mix"
      menu={{ defaultOpenAll: true }}
      route={{
        routes: menuData,
      }}
      location={{ pathname }}
      menuItemRender={(item, dom) => {
        if (item.path) {
          return (
            <div
              onClick={() => {
                if (item.path && !item.path.includes(':')) {
                  handleMenuClick(item.path);
                }
              }}
              style={{ cursor: 'pointer' }}
            >
              {dom}
            </div>
          );
        }
        return dom;
      }}
      avatarProps={{
        icon: <Avatar style={{ backgroundColor: '#1890ff' }}>川良</Avatar>,
        title: user?.username || '管理员',
        render: (_: any, dom: React.ReactNode) => (
          <Dropdown
            menu={{ items: avatarMenuItems, onClick: onAvatarMenuClick }}
          >
            {dom}
          </Dropdown>
        ),
      }}
    >
      <PageContainer breadcrumbRender={false}>
        <Routes>
          <Route path="/dashboard" element={<Dashboard />} />

          {/* Data routes */}
          <Route path="/data/customers" element={<CustomerList />} />
          <Route path="/data/customers/:id" element={<CustomerDetail />} />
          <Route path="/data/suppliers" element={<SupplierList />} />
          <Route path="/data/customs-info" element={<CustomsInfoList />} />

          {/* Business Development routes */}
          <Route path="/business-development/inquiries" element={<InquiryList />} />
          <Route path="/business-development/quotations" element={<QuotationList />} />
          <Route path="/business-development/contracts" element={<ContractList />} />

          {/* Operation routes */}
          <Route path="/operation/workbench" element={<OperationWorkbench />} />
          <Route path="/operation/order-creation" element={<OrderCreation />} />
          <Route path="/operation/business/:businessNo" element={<BusinessDetail />} />
          <Route path="/operation/international-transport" element={<InternationalTransport />} />
          <Route path="/operation/domestic-transport" element={<DomesticTransport />} />
          <Route path="/operation/customs-clearance" element={<CustomsClearance />} />
          <Route path="/operation/warehouse" element={<WarehouseManagement />} />
          <Route path="/operation/certificate" element={<CertificateManagement />} />
          <Route path="/operation/documents" element={<DocumentList />} />

          {/* Finance routes */}
          <Route path="/finance/accounts-receivable" element={<AccountsReceivable />} />
          <Route path="/finance/accounts-payable" element={<AccountsPayable />} />
          <Route path="/finance/settlement" element={<SettlementOverview />} />

          {/* Analytics routes */}
          <Route path="/analytics/dashboard" element={<AnalyticsDashboard />} />
          <Route path="/analytics/full-query" element={<FullDataQuery />} />

          {/* System routes */}
          <Route path="/system/users" element={<UserManagement />} />
          <Route path="/system/notifications" element={<NotificationCenter />} />
          <Route path="/system/integration" element={<IntegrationManagement />} />

          {/* Default redirect */}
          <Route path="/" element={<Dashboard />} />
          <Route path="*" element={<Dashboard />} />
        </Routes>
      </PageContainer>
    </ProLayout>
  );
};

export default App;
