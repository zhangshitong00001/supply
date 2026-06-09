# =============================================================================
# Chuanliang Supply Chain System — Business Status Enums
# =============================================================================

from enum import Enum


class BusinessStatus(str, Enum):
    """业务订单状态"""
    CREATED = "CREATED"
    IN_PROGRESS = "IN_PROGRESS"
    PENDING_CONFIRMATION = "PENDING_CONFIRMATION"
    COMPLETED = "COMPLETED"
    ABNORMAL = "ABNORMAL"
    ARCHIVED = "ARCHIVED"
    CANCELLED = "CANCELLED"


class FinanceStatus(str, Enum):
    """财务状态"""
    PENDING_ENTRY = "PENDING_ENTRY"
    PENDING_REVIEW = "PENDING_REVIEW"
    REVIEWED = "REVIEWED"
    INVOICED = "INVOICED"
    PAID_OR_COLLECTED = "PAID_OR_COLLECTED"
    COMPLETED = "COMPLETED"
    CANCELLED = "CANCELLED"


class ARStatus(str, Enum):
    """应收状态"""
    PENDING_ENTRY = "PENDING_ENTRY"
    PENDING_REVIEW = "PENDING_REVIEW"
    REVIEWED = "REVIEWED"
    INVOICED = "INVOICED"
    COLLECTED = "COLLECTED"
    COMPLETED = "COMPLETED"
    CANCELLED = "CANCELLED"


class APStatus(str, Enum):
    """应付状态"""
    PENDING_ENTRY = "PENDING_ENTRY"
    PENDING_REVIEW = "PENDING_REVIEW"
    REVIEWED = "REVIEWED"
    INVOICED = "INVOICED"
    PAID = "PAID"
    COMPLETED = "COMPLETED"
    CANCELLED = "CANCELLED"


class InquiryStatus(str, Enum):
    """询价状态"""
    PENDING = "PENDING"
    QUOTING = "QUOTING"
    QUOTED = "QUOTED"
    CLOSED = "CLOSED"
    CANCELLED = "CANCELLED"


class QuotationStatus(str, Enum):
    """报价状态"""
    DRAFT = "DRAFT"
    SUBMITTED = "SUBMITTED"
    APPROVED = "APPROVED"
    REJECTED = "REJECTED"
    CONVERTED = "CONVERTED"


class ContractStatus(str, Enum):
    """合同状态"""
    DRAFT = "DRAFT"
    PENDING_SIGN = "PENDING_SIGN"
    SIGNED = "SIGNED"
    EXECUTING = "EXECUTING"
    COMPLETED = "COMPLETED"
    TERMINATED = "TERMINATED"


class TransportStatus(str, Enum):
    """运输状态"""
    PENDING = "PENDING"
    BOOKED = "BOOKED"
    SHIPPED = "SHIPPED"
    ARRIVED = "ARRIVED"
    ABNORMAL = "ABNORMAL"
    COMPLETED = "COMPLETED"


class DomesticTransportStatus(str, Enum):
    """国内运输状态"""
    PENDING = "PENDING"
    DISPATCHED = "DISPATCHED"
    PICKED_UP = "PICKED_UP"
    IN_TRANSIT = "IN_TRANSIT"
    DELIVERED = "DELIVERED"
    ABNORMAL = "ABNORMAL"


class CustomsStatus(str, Enum):
    """报关状态"""
    PENDING = "PENDING"
    SUBMITTED = "SUBMITTED"
    UNDER_REVIEW = "UNDER_REVIEW"
    RELEASED = "RELEASED"
    ABNORMAL = "ABNORMAL"


class WarehouseOperationType(str, Enum):
    """仓储操作类型"""
    IN = "IN"
    OUT = "OUT"
    STORAGE = "STORAGE"


class CertificateStatus(str, Enum):
    """证书状态"""
    PENDING = "PENDING"
    APPLIED = "APPLIED"
    ISSUED = "ISSUED"
    VERIFIED = "VERIFIED"
    EXPIRED = "EXPIRED"


class BusinessType(str, Enum):
    """业务类型"""
    IMPORT = "IMPORT"
    EXPORT = "EXPORT"
    AGENT_PURCHASE = "AGENT_PURCHASE"
    WAREHOUSE = "WAREHOUSE"
    CERTIFICATE = "CERTIFICATE"


class RoleType(str, Enum):
    """角色类型"""
    ADMIN = "ADMIN"
    MANAGER = "MANAGER"
    OPERATOR = "OPERATOR"
    FINANCE = "FINANCE"
    SALES = "SALES"
    CUSTOMER = "CUSTOMER"
    SUPPLIER = "SUPPLIER"
    DRIVER = "DRIVER"


class FeeType(str, Enum):
    """费用类型"""
    FREIGHT = "运费"
    CUSTOMS_FEE = "报关费"
    WAREHOUSE_FEE = "仓储费"
    CERTIFICATE_FEE = "办证费"
    SERVICE_FEE = "服务费"
    AGENCY_FEE = "代收代付"
    LOCAL_CHARGE = "本地费"
    OTHER = "其他"


class CustomerLevel(str, Enum):
    """客户级别"""
    A = "A"
    B = "B"
    C = "C"
    D = "D"


class NotificationChannel(str, Enum):
    """通知渠道"""
    SMS = "SMS"
    WECHAT = "WECHAT"
    EMAIL = "EMAIL"
    WECHAT_WORK = "WECHAT_WORK"
    SYSTEM = "SYSTEM"
