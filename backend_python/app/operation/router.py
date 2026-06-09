# =============================================================================
# Chuanliang Supply Chain System — Operation Domain Router
# =============================================================================

from typing import Optional, Annotated

from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.shared.db import get_db
from app.shared.security import get_current_user
from app.shared.base_schema import ApiResponse, PageResult
from app.shared.pagination import PaginationParams, get_pagination
from app.auth.models import SystemUser
from app.operation.schemas import (
    BusinessOrderCreateRequest,
    BusinessOrderQueryRequest,
    BusinessOrderStatusUpdateRequest,
    BusinessOrderResponse,
    BusinessOrderDetailResponse,
    TimelineEntryResponse,
    WorkbenchDataResponse,
    InternationalTransportCreateRequest,
    InternationalTransportResponse,
    DomesticTransportCreateRequest,
    DomesticTransportResponse,
    CustomsDeclarationCreateRequest,
    CustomsDeclarationResponse,
    WarehouseRecordCreateRequest,
    WarehouseRecordResponse,
    CertificateRecordCreateRequest,
    CertificateRecordResponse,
    AttachmentResponse,
)
from app.operation.services import (
    BusinessOrderService,
    TransportService,
    CustomsService,
    WarehouseService,
    CertificateService,
    AttachmentService,
)

router = APIRouter(tags=["业务操作"])


def _get_user_info(user: SystemUser) -> tuple[int, str]:
    return user.id, user.display_name or user.username


# =====================================================================
# Business Orders (Core)
# =====================================================================


@router.post("/api/v1/business-orders", response_model=ApiResponse[BusinessOrderResponse], status_code=201)
async def create_business_order(
    request_data: BusinessOrderCreateRequest,
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    """创建业务订单 — 自动生成 BO 编号并记录时间线"""
    uid, uname = _get_user_info(current_user)
    service = BusinessOrderService(db, uid, uname)
    result = await service.create_order(request_data)
    return ApiResponse.created(result)


@router.get("/api/v1/business-orders", response_model=ApiResponse[PageResult[BusinessOrderResponse]])
async def list_business_orders(
    keyword: Optional[str] = Query(None),
    status: Optional[str] = Query(None),
    customer_id: Optional[int] = Query(None),
    operator_id: Optional[int] = Query(None),
    business_type: Optional[str] = Query(None),
    start_date: Optional[str] = Query(None),
    end_date: Optional[str] = Query(None),
    pagination: PaginationParams = Depends(get_pagination),
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    """业务订单列表 — 多条件筛选"""
    from datetime import date as dt_date
    query = BusinessOrderQueryRequest(
        keyword=keyword, status=status, customer_id=customer_id,
        operator_id=operator_id, business_type=business_type,
        start_date=dt_date.fromisoformat(start_date) if start_date else None,
        end_date=dt_date.fromisoformat(end_date) if end_date else None,
    )
    uid, uname = _get_user_info(current_user)
    service = BusinessOrderService(db, uid, uname)
    orders, total = await service.list_orders(query, page=pagination.page, size=pagination.size)
    return ApiResponse.success(PageResult.of(orders, total, pagination.page, pagination.size))


@router.get("/api/v1/business-orders/workbench", response_model=ApiResponse[WorkbenchDataResponse])
async def get_workbench(
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    """工作台数据"""
    uid, uname = _get_user_info(current_user)
    service = BusinessOrderService(db, uid, uname)
    result = await service.get_workbench()
    return ApiResponse.success(result)


@router.get("/api/v1/business-orders/reminders", response_model=ApiResponse)
async def get_reminders(
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    """操作员提醒（占位）"""
    return ApiResponse.success({"reminders": []})


@router.get("/api/v1/business-orders/{business_no}", response_model=ApiResponse[BusinessOrderResponse])
async def get_business_order(
    business_no: str,
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    """业务订单基本信息"""
    uid, uname = _get_user_info(current_user)
    service = BusinessOrderService(db, uid, uname)
    result = await service.get_by_business_no(business_no)
    return ApiResponse.success(result)


@router.get("/api/v1/business-orders/{business_no}/detail", response_model=ApiResponse[BusinessOrderDetailResponse])
async def get_business_order_detail(
    business_no: str,
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    """业务订单完整详情（含所有子表）"""
    uid, uname = _get_user_info(current_user)
    service = BusinessOrderService(db, uid, uname)
    result = await service.get_detail(business_no)
    return ApiResponse.success(result)


@router.put("/api/v1/business-orders/{business_no}/status", response_model=ApiResponse[BusinessOrderResponse])
async def update_order_status(
    business_no: str,
    request_data: BusinessOrderStatusUpdateRequest,
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    """更新订单状态（状态机校验）"""
    uid, uname = _get_user_info(current_user)
    service = BusinessOrderService(db, uid, uname)
    result = await service.update_status(business_no, request_data)
    return ApiResponse.success(result, message="状态更新成功")


@router.get("/api/v1/business-orders/{business_no}/timeline", response_model=ApiResponse[list[TimelineEntryResponse]])
async def get_timeline(
    business_no: str,
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    """业务订单时间线"""
    uid, uname = _get_user_info(current_user)
    service = BusinessOrderService(db, uid, uname)
    result = await service.get_timeline(business_no)
    return ApiResponse.success(result)


# =====================================================================
# Transport
# =====================================================================


@router.post("/api/v1/transport/international", response_model=ApiResponse[InternationalTransportResponse], status_code=201)
async def create_international_transport(
    request_data: InternationalTransportCreateRequest,
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    service = TransportService(db)
    result = await service.create_international(request_data)
    return ApiResponse.created(result)


@router.get("/api/v1/transport/international", response_model=ApiResponse[PageResult[InternationalTransportResponse]])
async def list_international_transport(
    business_no: Optional[str] = Query(None),
    pagination: PaginationParams = Depends(get_pagination),
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    """国际运输列表"""
    service = TransportService(db)
    if business_no:
        transports = await service.get_international(business_no)
        return ApiResponse.success(PageResult.of(transports, len(transports), 0, len(transports)))
    result = await service.list_international(page=pagination.page, size=pagination.size)
    return ApiResponse.success(PageResult.of(result[0], result[1], pagination.page, pagination.size))


@router.get("/api/v1/transport/international/{business_no}", response_model=ApiResponse[list[InternationalTransportResponse]])
async def get_international_transport(
    business_no: str,
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    service = TransportService(db)
    result = await service.get_international(business_no)
    return ApiResponse.success(result)


@router.post("/api/v1/transport/domestic", response_model=ApiResponse[DomesticTransportResponse], status_code=201)
async def create_domestic_transport(
    request_data: DomesticTransportCreateRequest,
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    service = TransportService(db)
    result = await service.create_domestic(request_data)
    return ApiResponse.created(result)


@router.get("/api/v1/transport/domestic", response_model=ApiResponse[PageResult[DomesticTransportResponse]])
async def list_domestic_transport(
    business_no: Optional[str] = Query(None),
    pagination: PaginationParams = Depends(get_pagination),
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    """国内运输列表"""
    service = TransportService(db)
    if business_no:
        transports = await service.get_domestic(business_no)
        return ApiResponse.success(PageResult.of(transports, len(transports), 0, len(transports)))
    result = await service.list_domestic(page=pagination.page, size=pagination.size)
    return ApiResponse.success(PageResult.of(result[0], result[1], pagination.page, pagination.size))


@router.get("/api/v1/transport/domestic/{business_no}", response_model=ApiResponse[list[DomesticTransportResponse]])
async def get_domestic_transport(
    business_no: str,
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    service = TransportService(db)
    result = await service.get_domestic(business_no)
    return ApiResponse.success(result)


# =====================================================================
# Customs
# =====================================================================


@router.post("/api/v1/customs/declarations", response_model=ApiResponse[CustomsDeclarationResponse], status_code=201)
async def create_customs_declaration(
    request_data: CustomsDeclarationCreateRequest,
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    service = CustomsService(db)
    result = await service.create_declaration(request_data)
    return ApiResponse.created(result)


@router.get("/api/v1/customs/declarations", response_model=ApiResponse[PageResult[CustomsDeclarationResponse]])
async def list_customs_declarations(
    business_no: Optional[str] = Query(None),
    pagination: PaginationParams = Depends(get_pagination),
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    """报关单列表"""
    service = CustomsService(db)
    if business_no:
        decls = await service.get_declarations(business_no)
        return ApiResponse.success(PageResult.of(decls, len(decls), 0, len(decls)))
    result = await service.list_declarations(page=pagination.page, size=pagination.size)
    return ApiResponse.success(PageResult.of(result[0], result[1], pagination.page, pagination.size))


@router.get("/api/v1/customs/declarations/{business_no}", response_model=ApiResponse[list[CustomsDeclarationResponse]])
async def get_customs_declarations(
    business_no: str,
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    service = CustomsService(db)
    result = await service.get_declarations(business_no)
    return ApiResponse.success(result)


@router.post("/api/v1/customs/declarations/{declaration_id}/sync", response_model=ApiResponse)
async def sync_customs_to_cloud(
    declaration_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    service = CustomsService(db)
    result = await service.sync_to_cloud(declaration_id)
    return ApiResponse.success(result, message="同步成功")


@router.post("/api/v1/customs/declarations/{declaration_id}/send-tax-confirmation", response_model=ApiResponse)
async def send_tax_confirmation(
    declaration_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    service = CustomsService(db)
    result = await service.send_tax_confirmation(declaration_id)
    return ApiResponse.success(result, message="税单确认已发送")


# =====================================================================
# Warehouse
# =====================================================================


@router.post("/api/v1/warehouse/records", response_model=ApiResponse[WarehouseRecordResponse], status_code=201)
async def create_warehouse_record(
    request_data: WarehouseRecordCreateRequest,
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    service = WarehouseService(db)
    result = await service.create_record(request_data)
    return ApiResponse.created(result)


@router.get("/api/v1/warehouse/records", response_model=ApiResponse[PageResult[WarehouseRecordResponse]])
async def list_warehouse_records(
    business_no: Optional[str] = Query(None),
    pagination: PaginationParams = Depends(get_pagination),
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    """仓储记录列表"""
    service = WarehouseService(db)
    if business_no:
        records = await service.get_records(business_no)
        return ApiResponse.success(PageResult.of(records, len(records), 0, len(records)))
    result = await service.list_records(page=pagination.page, size=pagination.size)
    return ApiResponse.success(PageResult.of(result[0], result[1], pagination.page, pagination.size))


@router.get("/api/v1/warehouse/records/{business_no}", response_model=ApiResponse[list[WarehouseRecordResponse]])
async def get_warehouse_records(
    business_no: str,
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    service = WarehouseService(db)
    result = await service.get_records(business_no)
    return ApiResponse.success(result)


# =====================================================================
# Certificates
# =====================================================================


@router.get("/api/v1/certificates", response_model=ApiResponse[PageResult[CertificateRecordResponse]])
async def list_certificates(
    business_no: Optional[str] = Query(None),
    pagination: PaginationParams = Depends(get_pagination),
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    """证书记录列表"""
    service = CertificateService(db)
    if business_no:
        certs = await service.get_certificates(business_no)
        return ApiResponse.success(PageResult.of(certs, len(certs), 0, len(certs)))
    result = await service.list_certificates(page=pagination.page, size=pagination.size)
    return ApiResponse.success(PageResult.of(result[0], result[1], pagination.page, pagination.size))


@router.post("/api/v1/certificates", response_model=ApiResponse[CertificateRecordResponse], status_code=201)
async def create_certificate(
    request_data: CertificateRecordCreateRequest,
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    service = CertificateService(db)
    result = await service.create_certificate(request_data)
    return ApiResponse.created(result)


@router.get("/api/v1/certificates/{business_no}", response_model=ApiResponse[list[CertificateRecordResponse]])
async def get_certificates(
    business_no: str,
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    service = CertificateService(db)
    result = await service.get_certificates(business_no)
    return ApiResponse.success(result)


# =====================================================================
# Attachments
# =====================================================================


@router.get("/api/v1/attachments/{business_no}", response_model=ApiResponse[list[AttachmentResponse]])
async def list_attachments(
    business_no: str,
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    service = AttachmentService(db)
    result = await service.get_attachments(business_no)
    return ApiResponse.success(result)


@router.delete("/api/v1/attachments/{attachment_id}", response_model=ApiResponse)
async def delete_attachment(
    attachment_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    service = AttachmentService(db)
    await service.delete_attachment(attachment_id)
    return ApiResponse.success(message="附件已删除")
