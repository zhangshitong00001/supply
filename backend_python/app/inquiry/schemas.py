# =============================================================================
# Chuanliang Supply Chain System — Inquiry Domain Schemas
# =============================================================================

from datetime import date, datetime
from decimal import Decimal
from typing import Optional
from pydantic import BaseModel, Field


# =====================================================================
# Inquiry
# =====================================================================


class InquiryCreateRequest(BaseModel):
    customer_id: int = Field(..., description="客户ID")
    inquiry_type: Optional[str] = Field(None, description="IMPORT/EXPORT")
    hs_code: Optional[str] = Field(None, max_length=13)
    product_name: Optional[str] = Field(None, max_length=256)
    product_name_en: Optional[str] = Field(None, max_length=256)
    origin_country: Optional[str] = Field(None, max_length=64)
    destination_country: Optional[str] = Field(None, max_length=64)
    volume: Optional[Decimal] = None
    weight: Optional[Decimal] = None
    quantity: Optional[int] = None
    package_count: Optional[int] = None
    transport_mode: Optional[str] = Field(None, max_length=32)
    port_of_loading: Optional[str] = Field(None, max_length=128)
    port_of_discharge: Optional[str] = Field(None, max_length=128)
    sales_id: Optional[int] = None
    remark: Optional[str] = None


class InquiryReplyRequest(BaseModel):
    segment_type: Optional[str] = Field(None, description="分段类型")
    origin: Optional[str] = None
    destination: Optional[str] = None
    volume: Optional[Decimal] = None
    weight: Optional[Decimal] = None
    transport_mode: Optional[str] = None
    price_amount: Optional[Decimal] = None
    currency: str = "CNY"
    supplier_id: Optional[int] = None
    quote_content: Optional[str] = None


class InquiryResponse(BaseModel):
    id: int
    inquiry_no: str
    customer_id: int
    inquiry_type: Optional[str] = None
    product_name: Optional[str] = None
    origin_country: Optional[str] = None
    destination_country: Optional[str] = None
    quantity: Optional[int] = None
    status: str
    sales_id: Optional[int] = None
    remark: Optional[str] = None
    created_at: Optional[datetime] = None

    model_config = {"from_attributes": True}


# =====================================================================
# Quotation
# =====================================================================


class QuotationCreateRequest(BaseModel):
    customer_id: int = Field(..., description="客户ID")
    inquiry_ids: Optional[list[int]] = None
    total_amount: Optional[Decimal] = None
    currency: str = "CNY"
    valid_until: Optional[date] = None
    sales_id: Optional[int] = None
    content: Optional[dict] = None


class QuotationResponse(BaseModel):
    id: int
    quotation_no: str
    customer_id: int
    inquiry_ids: Optional[dict] = None
    total_amount: Optional[Decimal] = None
    currency: str
    valid_until: Optional[date] = None
    status: str
    sales_id: Optional[int] = None
    created_at: Optional[datetime] = None

    model_config = {"from_attributes": True}


# =====================================================================
# Contract
# =====================================================================


class ContractCreateRequest(BaseModel):
    quotation_id: Optional[int] = None
    customer_id: int = Field(..., description="客户ID")
    contract_amount: Optional[Decimal] = None
    currency: str = "CNY"
    effective_date: Optional[date] = None
    expiry_date: Optional[date] = None
    business_scope: Optional[dict] = None


class ContractStatusUpdateRequest(BaseModel):
    status: str = Field(..., description="目标状态")


class ContractResponse(BaseModel):
    id: int
    contract_no: str
    quotation_id: Optional[int] = None
    customer_id: int
    contract_amount: Optional[Decimal] = None
    currency: str
    sign_date: Optional[date] = None
    effective_date: Optional[date] = None
    expiry_date: Optional[date] = None
    status: str
    created_at: Optional[datetime] = None

    model_config = {"from_attributes": True}
