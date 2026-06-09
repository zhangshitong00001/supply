# =============================================================================
# Chuanliang Supply Chain System — Inquiry Domain Models
# =============================================================================

from datetime import date, datetime
from decimal import Decimal
from sqlalchemy import BigInteger, String, Text, Boolean, Date, DateTime, Numeric, Integer
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column

from app.shared.base_model import Base, BaseModel, TimestampMixin


class InquiryOrder(BaseModel):
    """询价单"""

    __tablename__ = "inquiry_order"

    inquiry_no: Mapped[str] = mapped_column(String(32), unique=True, nullable=False, index=True, comment="询价编号")
    customer_id: Mapped[int] = mapped_column(BigInteger, nullable=False, index=True, comment="客户ID(FK)")
    inquiry_type: Mapped[str | None] = mapped_column(String(16), comment="IMPORT/EXPORT")
    hs_code: Mapped[str | None] = mapped_column(String(13))
    product_name: Mapped[str | None] = mapped_column(String(256))
    product_name_en: Mapped[str | None] = mapped_column(String(256))
    origin_country: Mapped[str | None] = mapped_column(String(64))
    destination_country: Mapped[str | None] = mapped_column(String(64))
    volume: Mapped[Decimal | None] = mapped_column(Numeric(10, 3))
    weight: Mapped[Decimal | None] = mapped_column(Numeric(10, 3))
    quantity: Mapped[int | None] = mapped_column(Integer)
    package_count: Mapped[int | None] = mapped_column(Integer)
    transport_mode: Mapped[str | None] = mapped_column(String(32))
    port_of_loading: Mapped[str | None] = mapped_column(String(128))
    port_of_discharge: Mapped[str | None] = mapped_column(String(128))
    status: Mapped[str] = mapped_column(
        String(32), default="PENDING", server_default="PENDING", index=True,
        comment="PENDING/QUOTING/QUOTED/CLOSED/CANCELLED"
    )
    sales_id: Mapped[int | None] = mapped_column(BigInteger, index=True)
    remark: Mapped[str | None] = mapped_column(Text)


class InquiryDetail(TimestampMixin, Base):
    """询价分段明细"""

    __tablename__ = "inquiry_detail"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True, autoincrement=True)
    inquiry_id: Mapped[int] = mapped_column(BigInteger, nullable=False, index=True, comment="询价单ID(FK)")
    segment_type: Mapped[str | None] = mapped_column(String(64), comment="分段类型: 国际段/国内段/报关/仓储/办证")
    origin: Mapped[str | None] = mapped_column(String(128))
    destination: Mapped[str | None] = mapped_column(String(128))
    volume: Mapped[Decimal | None] = mapped_column(Numeric(10, 3))
    weight: Mapped[Decimal | None] = mapped_column(Numeric(10, 3))
    transport_mode: Mapped[str | None] = mapped_column(String(32))
    price_amount: Mapped[Decimal | None] = mapped_column(Numeric(18, 2))
    currency: Mapped[str] = mapped_column(String(8), default="CNY", server_default="CNY")
    supplier_id: Mapped[int | None] = mapped_column(BigInteger)
    operator_id: Mapped[int | None] = mapped_column(BigInteger)
    quote_content: Mapped[str | None] = mapped_column(Text, comment="报价内容")
    is_confirmed: Mapped[bool] = mapped_column(Boolean, default=False)
    confirmed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))


class Quotation(BaseModel):
    """报价单"""

    __tablename__ = "quotation"

    quotation_no: Mapped[str] = mapped_column(String(32), unique=True, nullable=False, index=True, comment="报价编号")
    customer_id: Mapped[int] = mapped_column(BigInteger, nullable=False, index=True, comment="客户ID(FK)")
    inquiry_ids: Mapped[dict | None] = mapped_column(JSONB, comment="询价ID列表(JSON)")
    total_amount: Mapped[Decimal | None] = mapped_column(Numeric(18, 2), comment="总金额")
    currency: Mapped[str] = mapped_column(String(8), default="CNY", server_default="CNY")
    valid_until: Mapped[date | None] = mapped_column(Date, comment="有效期")
    status: Mapped[str] = mapped_column(
        String(32), default="DRAFT", server_default="DRAFT",
        comment="DRAFT/SUBMITTED/APPROVED/REJECTED/CONVERTED"
    )
    sales_id: Mapped[int | None] = mapped_column(BigInteger)
    content: Mapped[dict | None] = mapped_column(JSONB, comment="报价内容(JSON)")
    file_url: Mapped[str | None] = mapped_column(Text, comment="报价文件URL")


class QuotationItem(BaseModel):
    """报价明细"""

    __tablename__ = "quotation_item"

    quotation_id: Mapped[int] = mapped_column(BigInteger, nullable=False, index=True, comment="报价单ID(FK)")
    segment_type: Mapped[str | None] = mapped_column(String(64))
    item_name: Mapped[str | None] = mapped_column(String(256))
    description: Mapped[str | None] = mapped_column(Text)
    unit_price: Mapped[Decimal | None] = mapped_column(Numeric(18, 4))
    quantity: Mapped[int | None] = mapped_column(Integer)
    total_price: Mapped[Decimal | None] = mapped_column(Numeric(18, 2))
    currency: Mapped[str] = mapped_column(String(8), default="CNY", server_default="CNY")
    supplier_id: Mapped[int | None] = mapped_column(BigInteger)
    remark: Mapped[str | None] = mapped_column(Text)


class SalesContract(BaseModel):
    """销售合同"""

    __tablename__ = "sales_contract"

    contract_no: Mapped[str] = mapped_column(String(32), unique=True, nullable=False, index=True, comment="合同编号")
    quotation_id: Mapped[int | None] = mapped_column(BigInteger, index=True, comment="报价单ID(FK)")
    customer_id: Mapped[int] = mapped_column(BigInteger, nullable=False, index=True, comment="客户ID(FK)")
    contract_amount: Mapped[Decimal | None] = mapped_column(Numeric(18, 2))
    currency: Mapped[str] = mapped_column(String(8), default="CNY", server_default="CNY")
    sign_date: Mapped[date | None] = mapped_column(Date, comment="签署日期")
    effective_date: Mapped[date | None] = mapped_column(Date, comment="生效日期")
    expiry_date: Mapped[date | None] = mapped_column(Date, comment="到期日")
    business_scope: Mapped[dict | None] = mapped_column(JSONB, comment="业务范围(JSON)")
    status: Mapped[str] = mapped_column(
        String(32), default="DRAFT", server_default="DRAFT",
        comment="DRAFT/PENDING_SIGN/SIGNED/EXECUTING/COMPLETED/TERMINATED"
    )
    contract_file_url: Mapped[str | None] = mapped_column(Text)
