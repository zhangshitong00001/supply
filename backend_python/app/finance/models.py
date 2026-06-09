# =============================================================================
# Chuanliang Supply Chain System — Finance Domain Models
# =============================================================================

from datetime import date, datetime
from decimal import Decimal
from sqlalchemy import BigInteger, String, Text, Boolean, Date, DateTime, Numeric, text
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column

from app.shared.base_model import BaseModel, TimestampMixin, Base


class AccountsReceivable(BaseModel):
    """应收账款"""

    __tablename__ = "accounts_receivable"

    business_no: Mapped[str] = mapped_column(String(32), nullable=False, index=True, comment="业务编号(FK)")
    ar_no: Mapped[str] = mapped_column(String(32), unique=True, nullable=False, index=True, comment="应收编号")
    customer_id: Mapped[int] = mapped_column(BigInteger, nullable=False, index=True, comment="客户ID(FK)")
    fee_type: Mapped[str] = mapped_column(String(64), nullable=False, comment="费用类型: 运费/报关费/仓储费/办证费/服务费/代收代付")
    fee_description: Mapped[str | None] = mapped_column(Text, comment="费用描述")
    amount: Mapped[Decimal] = mapped_column(Numeric(18, 2), nullable=False, comment="金额")
    currency: Mapped[str] = mapped_column(String(8), default="CNY", server_default="CNY")
    contract_price: Mapped[Decimal | None] = mapped_column(Numeric(18, 2), comment="合同价")
    quotation_price: Mapped[Decimal | None] = mapped_column(Numeric(18, 2), comment="报价价")
    status: Mapped[str] = mapped_column(
        String(32), default="PENDING_ENTRY", server_default="PENDING_ENTRY", index=True,
        comment="PENDING_ENTRY/PENDING_REVIEW/REVIEWED/INVOICED/COLLECTED/COMPLETED/CANCELLED"
    )
    invoice_no: Mapped[str | None] = mapped_column(String(64), index=True)
    invoice_url: Mapped[str | None] = mapped_column(Text)
    invoiced_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    collected_amount: Mapped[Decimal] = mapped_column(Numeric(18, 2), default=0, server_default=text("0"))
    collected_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    is_collection_copy: Mapped[bool] = mapped_column(Boolean, default=False, comment="是否由AP复制生成")
    source_ap_id: Mapped[int | None] = mapped_column(BigInteger, comment="来源AP ID")


class AccountsPayable(BaseModel):
    """应付账款"""

    __tablename__ = "accounts_payable"

    business_no: Mapped[str] = mapped_column(String(32), nullable=False, index=True, comment="业务编号(FK)")
    ap_no: Mapped[str] = mapped_column(String(32), unique=True, nullable=False, index=True, comment="应付编号")
    supplier_id: Mapped[int | None] = mapped_column(BigInteger, index=True, comment="供应商ID(FK)")
    fee_type: Mapped[str] = mapped_column(String(64), nullable=False, comment="费用类型")
    fee_description: Mapped[str | None] = mapped_column(Text)
    amount: Mapped[Decimal] = mapped_column(Numeric(18, 2), nullable=False)
    currency: Mapped[str] = mapped_column(String(8), default="CNY", server_default="CNY")
    contract_price: Mapped[Decimal | None] = mapped_column(Numeric(18, 2))
    is_collection: Mapped[bool] = mapped_column(Boolean, default=False, comment="是否代收代付")
    collection_source_ap_id: Mapped[int | None] = mapped_column(BigInteger)
    status: Mapped[str] = mapped_column(
        String(32), default="PENDING_ENTRY", server_default="PENDING_ENTRY", index=True,
        comment="PENDING_ENTRY/PENDING_REVIEW/REVIEWED/INVOICED/PAID/COMPLETED/CANCELLED"
    )
    invoice_no: Mapped[str | None] = mapped_column(String(64), index=True)
    invoice_url: Mapped[str | None] = mapped_column(Text)
    invoiced_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    paid_amount: Mapped[Decimal] = mapped_column(Numeric(18, 2), default=0, server_default=text("0"))
    paid_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))


class ForeignExchange(BaseModel):
    """外汇记录"""

    __tablename__ = "foreign_exchange"

    business_no: Mapped[str] = mapped_column(String(32), nullable=False, index=True, comment="业务编号(FK)")
    exchange_type: Mapped[str | None] = mapped_column(
        String(32), comment="SETTLEMENT/PAYMENT"
    )
    foreign_amount: Mapped[Decimal | None] = mapped_column(Numeric(18, 2), comment="外币金额")
    foreign_currency: Mapped[str | None] = mapped_column(String(8), comment="外币币种")
    exchange_rate: Mapped[Decimal | None] = mapped_column(Numeric(10, 6), comment="汇率")
    cny_amount: Mapped[Decimal | None] = mapped_column(Numeric(18, 2), comment="人民币金额")
    bank_reference: Mapped[str | None] = mapped_column(String(128), comment="银行参考号")
    exchange_date: Mapped[date | None] = mapped_column(Date, comment="结汇日期")
    status: Mapped[str] = mapped_column(String(32), default="PENDING", server_default="PENDING")


class InvoiceRecord(BaseModel):
    """发票记录"""

    __tablename__ = "invoice_record"

    invoice_no: Mapped[str] = mapped_column(String(64), unique=True, nullable=False, index=True)
    invoice_type: Mapped[str | None] = mapped_column(
        String(32), comment="SALES_INVOICE/PURCHASE_INVOICE"
    )
    business_no: Mapped[str | None] = mapped_column(String(32), index=True)
    related_nos: Mapped[dict | None] = mapped_column(JSONB, comment="关联编号(JSON)")
    customer_id: Mapped[int | None] = mapped_column(BigInteger)
    supplier_id: Mapped[int | None] = mapped_column(BigInteger)
    invoice_amount: Mapped[Decimal | None] = mapped_column(Numeric(18, 2))
    currency: Mapped[str] = mapped_column(String(8), default="CNY", server_default="CNY")
    invoice_date: Mapped[date | None] = mapped_column(Date)
    invoice_url: Mapped[str | None] = mapped_column(Text)
    is_synced_to_kingdee: Mapped[bool] = mapped_column(Boolean, default=False)
    synced_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
