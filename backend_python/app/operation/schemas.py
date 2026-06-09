# =============================================================================
# Chuanliang Supply Chain System — Operation Domain Schemas
# =============================================================================

from datetime import date, datetime
from decimal import Decimal
from typing import Optional
from pydantic import BaseModel, Field


# =====================================================================
# Business Order
# =====================================================================


class BusinessOrderCreateRequest(BaseModel):
    contract_id: Optional[int] = None
    customer_id: int = Field(..., description="客户ID")
    inquiry_ids: Optional[list[int]] = None
    quotation_id: Optional[int] = None
    business_type: str = Field(..., description="业务类型: IMPORT/EXPORT/AGENT_PURCHASE/WAREHOUSE/CERTIFICATE")
    product_name: Optional[str] = Field(None, max_length=256)
    product_name_en: Optional[str] = Field(None, max_length=256)
    hs_code: Optional[str] = Field(None, max_length=13)
    quantity: Optional[int] = None
    unit: Optional[str] = Field(None, max_length=32)
    gross_weight: Optional[Decimal] = None
    net_weight: Optional[Decimal] = None
    volume: Optional[Decimal] = None
    package_count: Optional[int] = None
    package_type: Optional[str] = Field(None, max_length=32)
    container_type: Optional[str] = Field(None, max_length=32)
    container_no: Optional[str] = Field(None, max_length=64)
    origin_country: Optional[str] = Field(None, max_length=64)
    destination_country: Optional[str] = Field(None, max_length=64)
    port_of_loading: Optional[str] = Field(None, max_length=128)
    port_of_discharge: Optional[str] = Field(None, max_length=128)
    is_agent_purchase: bool = False
    need_foreign_exchange: bool = False
    need_sales_invoice: bool = False
    operator_id: Optional[int] = None
    remark: Optional[str] = None


class BusinessOrderQueryRequest(BaseModel):
    keyword: Optional[str] = None
    status: Optional[str] = None
    customer_id: Optional[int] = None
    operator_id: Optional[int] = None
    business_type: Optional[str] = None
    start_date: Optional[date] = None
    end_date: Optional[date] = None


class BusinessOrderStatusUpdateRequest(BaseModel):
    status: str = Field(..., description="目标状态")
    comment: Optional[str] = Field(None, description="状态变更备注")


class BusinessOrderResponse(BaseModel):
    id: int
    business_no: str
    contract_id: Optional[int] = None
    customer_id: int
    business_type: Optional[str] = None
    product_name: Optional[str] = None
    hs_code: Optional[str] = None
    quantity: Optional[int] = None
    unit: Optional[str] = None
    gross_weight: Optional[Decimal] = None
    net_weight: Optional[Decimal] = None
    volume: Optional[Decimal] = None
    package_count: Optional[int] = None
    origin_country: Optional[str] = None
    destination_country: Optional[str] = None
    port_of_loading: Optional[str] = None
    port_of_discharge: Optional[str] = None
    status: str
    current_node: Optional[str] = None
    operator_id: Optional[int] = None
    remark: Optional[str] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    model_config = {"from_attributes": True}


class TimelineEntryResponse(BaseModel):
    id: int
    node_type: Optional[str] = None
    node_status: str
    operator_name: Optional[str] = None
    comment: Optional[str] = None
    created_at: Optional[datetime] = None

    model_config = {"from_attributes": True}


class BusinessOrderDetailResponse(BaseModel):
    order_info: BusinessOrderResponse
    timeline: list[TimelineEntryResponse] = []
    international_transports: list["InternationalTransportResponse"] = []
    domestic_transports: list["DomesticTransportResponse"] = []
    customs_declarations: list["CustomsDeclarationResponse"] = []
    warehouse_records: list["WarehouseRecordResponse"] = []
    certificate_records: list["CertificateRecordResponse"] = []
    attachments: list["AttachmentResponse"] = []


class WorkbenchDataResponse(BaseModel):
    pending_count: int = 0
    in_progress_count: int = 0
    abnormal_count: int = 0
    completed_count: int = 0
    recent_orders: list[BusinessOrderResponse] = []


# =====================================================================
# Transport
# =====================================================================


class InternationalTransportCreateRequest(BaseModel):
    business_no: str = Field(..., description="关联业务编号")
    transport_no: Optional[str] = None
    carrier: Optional[str] = Field(None, max_length=128)
    vessel_name: Optional[str] = Field(None, max_length=128)
    voyage_no: Optional[str] = Field(None, max_length=64)
    container_type: Optional[str] = None
    container_no: Optional[str] = None
    port_of_loading: Optional[str] = None
    port_of_discharge: Optional[str] = None
    etd: Optional[date] = None
    eta: Optional[date] = None
    freight_charge: Optional[Decimal] = None
    freight_currency: str = "CNY"
    supplier_id: Optional[int] = None


class InternationalTransportResponse(BaseModel):
    id: int
    business_no: str
    transport_no: Optional[str] = None
    carrier: Optional[str] = None
    vessel_name: Optional[str] = None
    voyage_no: Optional[str] = None
    container_type: Optional[str] = None
    container_no: Optional[str] = None
    port_of_loading: Optional[str] = None
    port_of_discharge: Optional[str] = None
    etd: Optional[date] = None
    eta: Optional[date] = None
    actual_etd: Optional[date] = None
    actual_eta: Optional[date] = None
    freight_charge: Optional[Decimal] = None
    freight_currency: str = "CNY"
    status: str
    created_at: Optional[datetime] = None

    model_config = {"from_attributes": True}


class DomesticTransportCreateRequest(BaseModel):
    business_no: str = Field(..., description="关联业务编号")
    transport_type: str = "TRUCK"
    vehicle_plate: Optional[str] = None
    driver_name: Optional[str] = None
    driver_phone: Optional[str] = None
    pickup_address: Optional[str] = None
    pickup_contact: Optional[str] = None
    pickup_phone: Optional[str] = None
    pickup_time: Optional[datetime] = None
    delivery_address: Optional[str] = None
    delivery_contact: Optional[str] = None
    delivery_phone: Optional[str] = None
    estimated_fee: Optional[Decimal] = None
    package_count: Optional[int] = None
    weight: Optional[Decimal] = None
    supplier_id: Optional[int] = None


class DomesticTransportResponse(BaseModel):
    id: int
    business_no: str
    transport_type: str = "TRUCK"
    vehicle_plate: Optional[str] = None
    driver_name: Optional[str] = None
    driver_phone: Optional[str] = None
    pickup_address: Optional[str] = None
    delivery_address: Optional[str] = None
    pickup_time: Optional[datetime] = None
    delivery_time: Optional[datetime] = None
    estimated_fee: Optional[Decimal] = None
    actual_fee: Optional[Decimal] = None
    status: str
    created_at: Optional[datetime] = None

    model_config = {"from_attributes": True}


# =====================================================================
# Customs
# =====================================================================


class CustomsDeclarationCreateRequest(BaseModel):
    business_no: str = Field(..., description="关联业务编号")
    declaration_no: Optional[str] = None
    customs_type: Optional[str] = None
    port: Optional[str] = None
    transport_mode: Optional[str] = None
    declared_amount: Optional[Decimal] = None
    declared_currency: str = "CNY"


class CustomsDeclarationResponse(BaseModel):
    id: int
    business_no: str
    declaration_no: Optional[str] = None
    customs_type: Optional[str] = None
    port: Optional[str] = None
    declared_amount: Optional[Decimal] = None
    tax_amount: Optional[Decimal] = None
    duty_amount: Optional[Decimal] = None
    vat_amount: Optional[Decimal] = None
    tax_payment_status: str
    customs_status: str
    created_at: Optional[datetime] = None

    model_config = {"from_attributes": True}


# =====================================================================
# Warehouse
# =====================================================================


class WarehouseRecordCreateRequest(BaseModel):
    business_no: str
    warehouse_id: Optional[int] = None
    operation_type: Optional[str] = None
    product_name: Optional[str] = None
    quantity: Optional[int] = None
    unit: Optional[str] = None
    weight: Optional[Decimal] = None
    in_date: Optional[date] = None


class WarehouseRecordResponse(BaseModel):
    id: int
    business_no: str
    warehouse_id: Optional[int] = None
    operation_type: Optional[str] = None
    product_name: Optional[str] = None
    quantity: Optional[int] = None
    unit: Optional[str] = None
    in_date: Optional[date] = None
    out_date: Optional[datetime] = None
    total_fee: Optional[Decimal] = None
    created_at: Optional[datetime] = None

    model_config = {"from_attributes": True}


# =====================================================================
# Certificate
# =====================================================================


class CertificateRecordCreateRequest(BaseModel):
    business_no: str
    certificate_type: Optional[str] = None
    certificate_no: Optional[str] = None
    apply_date: Optional[date] = None
    issuing_authority: Optional[str] = None


class CertificateRecordResponse(BaseModel):
    id: int
    business_no: str
    certificate_type: Optional[str] = None
    certificate_no: Optional[str] = None
    apply_date: Optional[date] = None
    issue_date: Optional[date] = None
    issuing_authority: Optional[str] = None
    status: str
    created_at: Optional[datetime] = None

    model_config = {"from_attributes": True}


# =====================================================================
# Attachment
# =====================================================================


class AttachmentResponse(BaseModel):
    id: int
    business_no: Optional[str] = None
    attachment_type: Optional[str] = None
    category: Optional[str] = None
    file_name: Optional[str] = None
    file_size: Optional[int] = None
    file_url: Optional[str] = None
    created_at: Optional[datetime] = None

    model_config = {"from_attributes": True}
