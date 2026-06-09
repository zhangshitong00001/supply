# =============================================================================
# Chuanliang Supply Chain System — Finance Domain Schemas
# =============================================================================

from datetime import date, datetime
from decimal import Decimal
from typing import Optional
from pydantic import BaseModel, Field


# =====================================================================
# Accounts Receivable
# =====================================================================


class ARCreateRequest(BaseModel):
    business_no: str = Field(..., description="业务编号")
    customer_id: int = Field(..., description="客户ID")
    fee_type: str = Field(..., description="费用类型")
    fee_description: Optional[str] = None
    amount: Decimal = Field(..., description="金额")
    currency: str = "CNY"
    contract_price: Optional[Decimal] = None
    quotation_price: Optional[Decimal] = None


class ARStatusUpdateRequest(BaseModel):
    status: str = Field(..., description="目标状态")


class APStatusUpdateRequest(BaseModel):
    status: str = Field(..., description="目标状态")


class ARResponse(BaseModel):
    id: int
    business_no: str
    ar_no: str
    customer_id: int
    fee_type: str
    fee_description: Optional[str] = None
    amount: Decimal
    currency: str
    contract_price: Optional[Decimal] = None
    quotation_price: Optional[Decimal] = None
    status: str
    invoice_no: Optional[str] = None
    collected_amount: Decimal = Decimal("0")
    is_collection_copy: bool = False
    created_at: Optional[datetime] = None

    model_config = {"from_attributes": True}


# =====================================================================
# Accounts Payable
# =====================================================================


class APCreateRequest(BaseModel):
    business_no: str = Field(..., description="业务编号")
    supplier_id: Optional[int] = None
    fee_type: str = Field(..., description="费用类型")
    fee_description: Optional[str] = None
    amount: Decimal = Field(..., description="金额")
    currency: str = "CNY"
    contract_price: Optional[Decimal] = None
    is_collection: bool = False


class APResponse(BaseModel):
    id: int
    business_no: str
    ap_no: str
    supplier_id: Optional[int] = None
    fee_type: str
    fee_description: Optional[str] = None
    amount: Decimal
    currency: str
    contract_price: Optional[Decimal] = None
    status: str
    invoice_no: Optional[str] = None
    paid_amount: Decimal = Decimal("0")
    is_collection: bool = False
    created_at: Optional[datetime] = None

    model_config = {"from_attributes": True}


# =====================================================================
# Settlement
# =====================================================================


class SettlementResponse(BaseModel):
    business_no: str
    receivables: list[ARResponse] = []
    payables: list[APResponse] = []
    total_receivable: Decimal = Decimal("0")
    total_payable: Decimal = Decimal("0")
    balance: Decimal = Decimal("0")
    receivable_count: int = 0
    payable_count: int = 0


# =====================================================================
# Foreign Exchange
# =====================================================================


class ForeignExchangeCreateRequest(BaseModel):
    business_no: str
    exchange_type: Optional[str] = None
    foreign_amount: Optional[Decimal] = None
    foreign_currency: Optional[str] = None
    exchange_rate: Optional[Decimal] = None
    bank_reference: Optional[str] = None
    exchange_date: Optional[date] = None


class ForeignExchangeResponse(BaseModel):
    id: int
    business_no: str
    exchange_type: Optional[str] = None
    foreign_amount: Optional[Decimal] = None
    foreign_currency: Optional[str] = None
    exchange_rate: Optional[Decimal] = None
    cny_amount: Optional[Decimal] = None
    bank_reference: Optional[str] = None
    exchange_date: Optional[date] = None
    status: str
    created_at: Optional[datetime] = None

    model_config = {"from_attributes": True}


# =====================================================================
# Invoice
# =====================================================================


class InvoiceGenerateRequest(BaseModel):
    ar_ids: Optional[list[int]] = None
    ap_ids: Optional[list[int]] = None


class InvoiceResponse(BaseModel):
    id: int
    invoice_no: str
    invoice_type: Optional[str] = None
    business_no: Optional[str] = None
    invoice_amount: Optional[Decimal] = None
    currency: str
    invoice_date: Optional[date] = None
    is_synced_to_kingdee: bool = False

    model_config = {"from_attributes": True}
