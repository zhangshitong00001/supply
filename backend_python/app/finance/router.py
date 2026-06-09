# =============================================================================
# Chuanliang Supply Chain System — Finance Domain Router
# =============================================================================

from typing import Optional

from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.shared.db import get_db
from app.shared.security import get_current_user
from app.shared.base_schema import ApiResponse, PageResult
from app.shared.pagination import PaginationParams, get_pagination
from app.auth.models import SystemUser
from app.finance.schemas import (
    ARCreateRequest,
    ARStatusUpdateRequest,
    APStatusUpdateRequest,
    ARResponse,
    APCreateRequest,
    APResponse,
    SettlementResponse,
    ForeignExchangeCreateRequest,
    ForeignExchangeResponse,
    InvoiceGenerateRequest,
    InvoiceResponse,
)
from app.finance.services import FinanceService

router = APIRouter(tags=["财务管理"])


# =====================================================================
# Accounts Receivable
# =====================================================================


@router.get("/api/v1/finance/accounts-receivable", response_model=ApiResponse[PageResult[ARResponse]])
async def list_receivables(
    status: Optional[str] = Query(None),
    customer_id: Optional[int] = Query(None),
    business_no: Optional[str] = Query(None),
    pagination: PaginationParams = Depends(get_pagination),
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    """应收列表"""
    service = FinanceService(db)
    ars, total = await service.list_ar(
        status=status, customer_id=customer_id, business_no=business_no,
        page=pagination.page, size=pagination.size,
    )
    return ApiResponse.success(PageResult.of(ars, total, pagination.page, pagination.size))


@router.post("/api/v1/finance/accounts-receivable", response_model=ApiResponse[ARResponse], status_code=201)
async def create_receivable(
    request_data: ARCreateRequest,
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    """创建应收"""
    service = FinanceService(db)
    result = await service.create_ar(request_data)
    return ApiResponse.created(result)


@router.put("/api/v1/finance/accounts-receivable/{ar_id}/status", response_model=ApiResponse[ARResponse])
async def update_receivable_status(
    ar_id: int,
    request_data: ARStatusUpdateRequest,
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    """更新应收状态（状态机校验）"""
    service = FinanceService(db)
    result = await service.update_ar_status(ar_id, request_data)
    return ApiResponse.success(result)


# =====================================================================
# Accounts Payable
# =====================================================================


@router.get("/api/v1/finance/accounts-payable", response_model=ApiResponse[PageResult[APResponse]])
async def list_payables(
    status: Optional[str] = Query(None),
    supplier_id: Optional[int] = Query(None),
    business_no: Optional[str] = Query(None),
    pagination: PaginationParams = Depends(get_pagination),
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    """应付列表"""
    service = FinanceService(db)
    aps, total = await service.list_ap(
        status=status, supplier_id=supplier_id, business_no=business_no,
        page=pagination.page, size=pagination.size,
    )
    return ApiResponse.success(PageResult.of(aps, total, pagination.page, pagination.size))


@router.post("/api/v1/finance/accounts-payable", response_model=ApiResponse[APResponse], status_code=201)
async def create_payable(
    request_data: APCreateRequest,
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    """创建应付"""
    service = FinanceService(db)
    result = await service.create_ap(request_data)
    return ApiResponse.created(result)


@router.put("/api/v1/finance/accounts-payable/{ap_id}/status", response_model=ApiResponse[APResponse])
async def update_payable_status(
    ap_id: int,
    request_data: APStatusUpdateRequest,
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    """更新应付状态"""
    service = FinanceService(db)
    result = await service.update_ap_status(ap_id, request_data)
    return ApiResponse.success(result)


@router.post("/api/v1/finance/accounts-payable/{ap_id}/copy-to-receivable", response_model=ApiResponse[ARResponse])
async def copy_payable_to_receivable(
    ap_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    """一键复制 AP→AR（应付转应收）"""
    service = FinanceService(db)
    result = await service.copy_ap_to_ar(ap_id)
    return ApiResponse.success(result, message="已复制为应收")


# =====================================================================
# Settlement
# =====================================================================


@router.get("/api/v1/finance/settlement/{business_no}", response_model=ApiResponse[SettlementResponse])
async def get_settlement(
    business_no: str,
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    """结算汇总 — 按业务号查询 AR+AP 双表"""
    service = FinanceService(db)
    result = await service.get_settlement(business_no)
    return ApiResponse.success(result)


# =====================================================================
# Price Warnings
# =====================================================================


@router.get("/api/v1/finance/price-warnings", response_model=ApiResponse)
async def get_price_warnings(
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    """价格偏离预警"""
    service = FinanceService(db)
    result = await service.get_price_warnings()
    return ApiResponse.success(result)


# =====================================================================
# Foreign Exchange
# =====================================================================


@router.post("/api/v1/finance/foreign-exchange", response_model=ApiResponse[ForeignExchangeResponse], status_code=201)
async def create_foreign_exchange(
    request_data: ForeignExchangeCreateRequest,
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    """创建外汇记录"""
    service = FinanceService(db)
    result = await service.create_forex(request_data)
    return ApiResponse.created(result)


@router.get("/api/v1/finance/foreign-exchange/{business_no}", response_model=ApiResponse[list[ForeignExchangeResponse]])
async def list_foreign_exchange(
    business_no: str,
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    """查询外汇记录"""
    service = FinanceService(db)
    result = await service.list_forex(business_no)
    return ApiResponse.success(result)


# =====================================================================
# Invoices
# =====================================================================


@router.post("/api/v1/invoices/generate", response_model=ApiResponse[list[InvoiceResponse]])
async def generate_invoices(
    request_data: InvoiceGenerateRequest,
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    """批量生成发票"""
    service = FinanceService(db)
    result = await service.generate_invoices(request_data)
    return ApiResponse.success(result, message=f"已生成 {len(result)} 张发票")


@router.get("/api/v1/invoices", response_model=ApiResponse[PageResult[InvoiceResponse]])
async def list_invoices(
    invoice_type: Optional[str] = Query(None),
    pagination: PaginationParams = Depends(get_pagination),
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    """发票列表"""
    service = FinanceService(db)
    invs, total = await service.list_invoices(
        invoice_type=invoice_type, page=pagination.page, size=pagination.size,
    )
    return ApiResponse.success(PageResult.of(invs, total, pagination.page, pagination.size))
