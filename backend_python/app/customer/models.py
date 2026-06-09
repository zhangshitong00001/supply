# =============================================================================
# Chuanliang Supply Chain System — Customer Domain Models
# =============================================================================

from datetime import date, datetime
from decimal import Decimal
from sqlalchemy import BigInteger, String, Text, Boolean, Date, Numeric, Integer, text
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column

from app.shared.base_model import Base, BaseModel, TimestampMixin


# =====================================================================
# Customer
# =====================================================================

class CustomerInfo(BaseModel):
    """客户基本信息"""

    __tablename__ = "customer_info"

    customer_no: Mapped[str] = mapped_column(String(32), unique=True, nullable=False, index=True, comment="客户编号")
    name_cn: Mapped[str] = mapped_column(String(256), nullable=False, comment="中文名称")
    name_en: Mapped[str | None] = mapped_column(String(256), comment="英文名称")
    credit_code: Mapped[str | None] = mapped_column(String(18), comment="统一社会信用代码")
    customs_code: Mapped[str | None] = mapped_column(String(10), comment="海关编码")
    inspection_code: Mapped[str | None] = mapped_column(String(10), comment="检验检疫编码")
    contact_person: Mapped[str | None] = mapped_column(String(128), comment="联系人")
    contact_phone: Mapped[str | None] = mapped_column(String(32), comment="联系电话")
    contact_email: Mapped[str | None] = mapped_column(String(128), comment="联系邮箱")
    address: Mapped[str | None] = mapped_column(Text, comment="地址")
    customer_level: Mapped[str] = mapped_column(String(8), default="C", server_default="C", comment="客户等级: A/B/C/D")
    business_scope: Mapped[dict | None] = mapped_column(JSONB, comment="业务范围(JSON)")
    system_access: Mapped[bool] = mapped_column(Boolean, default=False, comment="系统访问权限")
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, server_default=text("true"), comment="是否活跃")


class CustomerFinance(BaseModel):
    """客户财务信息"""

    __tablename__ = "customer_finance"

    customer_id: Mapped[int] = mapped_column(BigInteger, nullable=False, index=True, comment="客户ID(FK)")
    invoice_title: Mapped[str | None] = mapped_column(String(256), comment="发票抬头")
    tax_no: Mapped[str | None] = mapped_column(String(32), comment="税号")
    bank_name: Mapped[str | None] = mapped_column(String(256), comment="开户银行")
    bank_account: Mapped[str | None] = mapped_column(String(64), comment="银行账号")
    contract_validity: Mapped[date | None] = mapped_column(Date, comment="合同有效期")
    credit_limit: Mapped[Decimal | None] = mapped_column(Numeric(18, 2), comment="授信额度")
    release_permission: Mapped[bool] = mapped_column(Boolean, default=False, comment="放单权限")


class CustomerSpecialRequirement(BaseModel):
    """客户特殊要求"""

    __tablename__ = "customer_special_requirements"

    customer_id: Mapped[int] = mapped_column(BigInteger, nullable=False, index=True, comment="客户ID(FK)")
    requirement_type: Mapped[str | None] = mapped_column(String(64), comment="要求类型: PRODUCT_TIP/OPERATION_TIP/DOCUMENT_TIP")
    product_keywords: Mapped[dict | None] = mapped_column(JSONB, comment="产品关键字(JSON)")
    content: Mapped[str | None] = mapped_column(Text, comment="要求内容")


class DeliveryAddress(BaseModel):
    """收货地址"""

    __tablename__ = "delivery_address"

    customer_id: Mapped[int] = mapped_column(BigInteger, nullable=False, index=True, comment="客户ID(FK)")
    address_name: Mapped[str | None] = mapped_column(String(128), comment="地址名称")
    province: Mapped[str | None] = mapped_column(String(64), comment="省份")
    city: Mapped[str | None] = mapped_column(String(64), comment="城市")
    district: Mapped[str | None] = mapped_column(String(64), comment="区")
    detail_address: Mapped[str | None] = mapped_column(Text, comment="详细地址")
    contact_person: Mapped[str | None] = mapped_column(String(128), comment="联系人")
    contact_phone: Mapped[str | None] = mapped_column(String(32), comment="联系电话")
    is_default: Mapped[bool] = mapped_column(Boolean, default=False, server_default=text("false"), comment="是否默认地址")


# =====================================================================
# Customs Info (HS Code Database)
# =====================================================================

class CustomsInfo(TimestampMixin, Base):
    """HS编码数据库"""

    __tablename__ = "customs_info"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True, autoincrement=True)
    hs_code: Mapped[str] = mapped_column(String(13), unique=True, nullable=False, index=True, comment="HS编码")
    product_name_cn: Mapped[str | None] = mapped_column(String(256), comment="产品中文名称")
    product_name_en: Mapped[str | None] = mapped_column(String(256), comment="产品英文名称")
    supervision_conditions: Mapped[str | None] = mapped_column(Text, comment="监管条件")
    required_documents: Mapped[dict | None] = mapped_column(JSONB, comment="所需单证(JSON)")
    origin_country: Mapped[str | None] = mapped_column(String(64), comment="原产国")
    import_tax_rate: Mapped[Decimal | None] = mapped_column(Numeric(5, 4), comment="进口关税税率")
    export_tax_rate: Mapped[Decimal | None] = mapped_column(Numeric(5, 4), comment="出口关税税率")
    vat_rate: Mapped[Decimal | None] = mapped_column(Numeric(5, 4), comment="增值税率")
    consumption_tax_rate: Mapped[Decimal | None] = mapped_column(Numeric(5, 4), comment="消费税率")
    unit: Mapped[str | None] = mapped_column(String(32), comment="计量单位")
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, comment="是否有效")


# =====================================================================
# Supplier
# =====================================================================

class SupplierInfo(BaseModel):
    """供应商信息"""

    __tablename__ = "supplier_info"

    supplier_no: Mapped[str] = mapped_column(String(32), unique=True, nullable=False, index=True, comment="供应商编号")
    supplier_type: Mapped[str | None] = mapped_column(String(64), comment="供应商类型: 运输/仓储/报关/货代/办证")
    name_cn: Mapped[str] = mapped_column(String(256), nullable=False, comment="中文名称")
    name_en: Mapped[str | None] = mapped_column(String(256), comment="英文名称")
    credit_code: Mapped[str | None] = mapped_column(String(18), comment="统一社会信用代码")
    contact_person: Mapped[str | None] = mapped_column(String(128), comment="联系人")
    contact_phone: Mapped[str | None] = mapped_column(String(32), comment="联系电话")
    contact_email: Mapped[str | None] = mapped_column(String(128), comment="联系邮箱")
    address: Mapped[str | None] = mapped_column(Text, comment="地址")
    service_scope: Mapped[dict | None] = mapped_column(JSONB, comment="服务范围(JSON)")
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, server_default=text("true"), comment="是否活跃")


class SupplierPrice(BaseModel):
    """供应商报价"""

    __tablename__ = "supplier_price"

    supplier_id: Mapped[int] = mapped_column(BigInteger, nullable=False, index=True, comment="供应商ID(FK)")
    service_type: Mapped[str | None] = mapped_column(String(64), comment="服务类型")
    transport_mode: Mapped[str | None] = mapped_column(String(32), comment="运输方式")
    origin: Mapped[str | None] = mapped_column(String(128), comment="起运地")
    destination: Mapped[str | None] = mapped_column(String(128), comment="目的地")
    price_per_unit: Mapped[Decimal | None] = mapped_column(Numeric(18, 4), comment="单价")
    unit_type: Mapped[str | None] = mapped_column(String(32), comment="计价单位")
    currency: Mapped[str] = mapped_column(String(8), default="CNY", server_default="CNY", comment="币种")
    effective_from: Mapped[date | None] = mapped_column(Date, comment="生效日期")
    effective_to: Mapped[date | None] = mapped_column(Date, comment="失效日期")
