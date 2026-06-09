# =============================================================================
# Chuanliang Supply Chain System — Customer Domain Schemas
# =============================================================================

from datetime import date, datetime
from decimal import Decimal
from typing import Optional
from pydantic import BaseModel, Field, EmailStr, field_validator


# =====================================================================
# Customer
# =====================================================================


class CustomerFinanceDto(BaseModel):
    invoice_title: Optional[str] = None
    tax_no: Optional[str] = None
    bank_name: Optional[str] = None
    bank_account: Optional[str] = None
    contract_validity: Optional[date] = None
    credit_limit: Optional[Decimal] = None
    release_permission: bool = False


class CustomerCreateRequest(BaseModel):
    name_cn: str = Field(..., min_length=1, max_length=256, description="客户中文名称")
    name_en: Optional[str] = Field(None, max_length=256)
    credit_code: Optional[str] = Field(None, max_length=18)
    customs_code: Optional[str] = Field(None, max_length=10)
    contact_person: Optional[str] = Field(None, max_length=128)
    contact_phone: Optional[str] = Field(None, max_length=32)
    contact_email: Optional[EmailStr] = None
    address: Optional[str] = None
    customer_level: str = Field(default="C", description="客户等级 A/B/C/D")
    business_scope: Optional[dict] = None
    finance: Optional[CustomerFinanceDto] = None


class CustomerUpdateRequest(BaseModel):
    name_cn: Optional[str] = Field(None, max_length=256)
    name_en: Optional[str] = Field(None, max_length=256)
    credit_code: Optional[str] = Field(None, max_length=18)
    customs_code: Optional[str] = Field(None, max_length=10)
    contact_person: Optional[str] = Field(None, max_length=128)
    contact_phone: Optional[str] = Field(None, max_length=32)
    contact_email: Optional[EmailStr] = None
    address: Optional[str] = None
    customer_level: Optional[str] = None
    business_scope: Optional[dict] = None
    is_active: Optional[bool] = None
    # Finance
    invoice_title: Optional[str] = None
    tax_no: Optional[str] = None
    bank_name: Optional[str] = None
    bank_account: Optional[str] = None
    credit_limit: Optional[Decimal] = None
    release_permission: Optional[bool] = None


class CustomerFinanceResponse(BaseModel):
    invoice_title: Optional[str] = None
    tax_no: Optional[str] = None
    bank_name: Optional[str] = None
    bank_account: Optional[str] = None
    contract_validity: Optional[date] = None
    credit_limit: Optional[Decimal] = None
    release_permission: bool = False


class CustomerResponse(BaseModel):
    id: int
    customer_no: str
    name_cn: str
    name_en: Optional[str] = None
    credit_code: Optional[str] = None
    customs_code: Optional[str] = None
    contact_person: Optional[str] = None
    contact_phone: Optional[str] = None
    contact_email: Optional[str] = None
    address: Optional[str] = None
    customer_level: str
    business_scope: Optional[dict] = None
    is_active: bool
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    # Finance (optional joined data)
    finance: Optional[CustomerFinanceResponse] = None

    model_config = {"from_attributes": True}


class CustomerDetailResponse(CustomerResponse):
    """Extended response with addresses and requirements."""
    addresses: list["DeliveryAddressResponse"] = []
    special_requirements: list["SpecialRequirementResponse"] = []


# =====================================================================
# Delivery Address
# =====================================================================


class DeliveryAddressCreateRequest(BaseModel):
    address_name: Optional[str] = Field(None, max_length=128)
    province: Optional[str] = Field(None, max_length=64)
    city: Optional[str] = Field(None, max_length=64)
    district: Optional[str] = Field(None, max_length=64)
    detail_address: Optional[str] = None
    contact_person: Optional[str] = Field(None, max_length=128)
    contact_phone: Optional[str] = Field(None, max_length=32)
    is_default: bool = False


class DeliveryAddressResponse(BaseModel):
    id: int
    address_name: Optional[str] = None
    province: Optional[str] = None
    city: Optional[str] = None
    district: Optional[str] = None
    detail_address: Optional[str] = None
    contact_person: Optional[str] = None
    contact_phone: Optional[str] = None
    is_default: bool = False

    model_config = {"from_attributes": True}


# =====================================================================
# Special Requirement
# =====================================================================


class SpecialRequirementCreateRequest(BaseModel):
    requirement_type: Optional[str] = Field(None, max_length=64)
    product_keywords: Optional[dict] = None
    content: Optional[str] = None


class SpecialRequirementResponse(BaseModel):
    id: int
    requirement_type: Optional[str] = None
    product_keywords: Optional[dict] = None
    content: Optional[str] = None

    model_config = {"from_attributes": True}


# =====================================================================
# Customs Info
# =====================================================================


class CustomsInfoResponse(BaseModel):
    id: int
    hs_code: str
    product_name_cn: Optional[str] = None
    product_name_en: Optional[str] = None
    supervision_conditions: Optional[str] = None
    import_tax_rate: Optional[Decimal] = None
    export_tax_rate: Optional[Decimal] = None
    vat_rate: Optional[Decimal] = None
    consumption_tax_rate: Optional[Decimal] = None
    unit: Optional[str] = None
    is_active: bool

    model_config = {"from_attributes": True}


# =====================================================================
# Supplier
# =====================================================================


class SupplierCreateRequest(BaseModel):
    name_cn: str = Field(..., min_length=1, max_length=256, description="供应商中文名称")
    name_en: Optional[str] = Field(None, max_length=256)
    supplier_type: Optional[str] = Field(None, max_length=64)
    credit_code: Optional[str] = Field(None, max_length=18)
    contact_person: Optional[str] = Field(None, max_length=128)
    contact_phone: Optional[str] = Field(None, max_length=32)
    contact_email: Optional[EmailStr] = None
    address: Optional[str] = None
    service_scope: Optional[dict] = None


class SupplierUpdateRequest(BaseModel):
    name_cn: Optional[str] = Field(None, max_length=256)
    name_en: Optional[str] = Field(None, max_length=256)
    supplier_type: Optional[str] = Field(None, max_length=64)
    credit_code: Optional[str] = Field(None, max_length=18)
    contact_person: Optional[str] = Field(None, max_length=128)
    contact_phone: Optional[str] = Field(None, max_length=32)
    contact_email: Optional[EmailStr] = None
    address: Optional[str] = None
    service_scope: Optional[dict] = None
    is_active: Optional[bool] = None


class SupplierPriceResponse(BaseModel):
    id: int
    service_type: Optional[str] = None
    transport_mode: Optional[str] = None
    origin: Optional[str] = None
    destination: Optional[str] = None
    price_per_unit: Optional[Decimal] = None
    unit_type: Optional[str] = None
    currency: str = "CNY"
    effective_from: Optional[date] = None
    effective_to: Optional[date] = None

    model_config = {"from_attributes": True}


class SupplierResponse(BaseModel):
    id: int
    supplier_no: str
    name_cn: str
    name_en: Optional[str] = None
    supplier_type: Optional[str] = None
    credit_code: Optional[str] = None
    contact_person: Optional[str] = None
    contact_phone: Optional[str] = None
    contact_email: Optional[str] = None
    address: Optional[str] = None
    service_scope: Optional[dict] = None
    is_active: bool
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    model_config = {"from_attributes": True}
