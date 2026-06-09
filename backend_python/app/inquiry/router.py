# =============================================================================
# Chuanliang Supply Chain System — Inquiry Domain Router
# =============================================================================

from typing import Optional

from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.shared.db import get_db
from app.shared.security import get_current_user
from app.shared.base_schema import ApiResponse, PageResult
from app.shared.pagination import PaginationParams, get_pagination
from app.auth.models import SystemUser
from app.inquiry.schemas import (
    InquiryCreateRequest,
    InquiryReplyRequest,
    InquiryResponse,
    QuotationCreateRequest,
    QuotationResponse,
    ContractCreateRequest,
    ContractStatusUpdateRequest,
    ContractResponse,
)
from app.inquiry.services import InquiryService, QuotationService, ContractService

router = APIRouter(tags=["询价报价"])


# =====================================================================
# Inquiries
# =====================================================================


@router.post("/api/v1/inquiries", response_model=ApiResponse[InquiryResponse], status_code=201)
async def create_inquiry(
    request_data: InquiryCreateRequest,
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    """创建询价单 — 自动生成 IN 编号"""
    service = InquiryService(db)
    result = await service.create(request_data)
    return ApiResponse.created(result)


@router.get("/api/v1/inquiries", response_model=ApiResponse[PageResult[InquiryResponse]])
async def list_inquiries(
    keyword: Optional[str] = Query(None),
    status: Optional[str] = Query(None),
    customer_id: Optional[int] = Query(None),
    pagination: PaginationParams = Depends(get_pagination),
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    """询价列表"""
    service = InquiryService(db)
    inquiries, total = await service.list_inquiries(
        keyword=keyword, status=status, customer_id=customer_id,
        page=pagination.page, size=pagination.size,
    )
    return ApiResponse.success(PageResult.of(inquiries, total, pagination.page, pagination.size))


@router.get("/api/v1/inquiries/{inquiry_no}", response_model=ApiResponse[InquiryResponse])
async def get_inquiry(
    inquiry_no: str,
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    """询价详情"""
    service = InquiryService(db)
    result = await service.get_by_inquiry_no(inquiry_no)
    return ApiResponse.success(result)


@router.post("/api/v1/inquiries/{inquiry_no}/reply", response_model=ApiResponse)
async def reply_inquiry(
    inquiry_no: str,
    request_data: InquiryReplyRequest,
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    """回复询价（添加分段报价）"""
    service = InquiryService(db)
    result = await service.reply(inquiry_no, request_data)
    return ApiResponse.success(result, message="报价已回复")


@router.post("/api/v1/inquiries/{inquiry_no}/notify-suppliers", response_model=ApiResponse)
async def notify_suppliers(
    inquiry_no: str,
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    """通知供应商（占位）"""
    return ApiResponse.success(message="供应商已通知")


@router.post("/api/v1/inquiries/{inquiry_no}/convert-to-quotation", response_model=ApiResponse)
async def convert_inquiry_to_quotation(
    inquiry_no: str,
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    """询价转报价"""
    service = InquiryService(db)
    result = await service.convert_to_quotation(inquiry_no)
    return ApiResponse.success(result, message="已转为报价")


# =====================================================================
# Quotations
# =====================================================================


@router.post("/api/v1/quotations", response_model=ApiResponse[QuotationResponse], status_code=201)
async def create_quotation(
    request_data: QuotationCreateRequest,
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    """创建报价单 — 自动生成 QT 编号"""
    service = QuotationService(db)
    result = await service.create(request_data)
    return ApiResponse.created(result)


@router.get("/api/v1/quotations", response_model=ApiResponse[PageResult[QuotationResponse]])
async def list_quotations(
    customer_id: Optional[int] = Query(None),
    status: Optional[str] = Query(None),
    pagination: PaginationParams = Depends(get_pagination),
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    """报价列表"""
    service = QuotationService(db)
    quotations, total = await service.list_quotations(
        customer_id=customer_id, status=status,
        page=pagination.page, size=pagination.size,
    )
    return ApiResponse.success(PageResult.of(quotations, total, pagination.page, pagination.size))


@router.get("/api/v1/quotations/{quotation_no}", response_model=ApiResponse[QuotationResponse])
async def get_quotation(
    quotation_no: str,
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    """报价详情"""
    service = QuotationService(db)
    result = await service.get_by_quotation_no(quotation_no)
    return ApiResponse.success(result)


@router.get("/api/v1/quotations/{quotation_no}/history", response_model=ApiResponse)
async def get_quotation_history(
    quotation_no: str,
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    """历史报价（占位）"""
    return ApiResponse.success([])


@router.post("/api/v1/quotations/{quotation_no}/send-to-customer", response_model=ApiResponse)
async def send_quotation_to_customer(
    quotation_no: str,
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    """发送报价给客户（占位）"""
    return ApiResponse.success(message="已发送给客户")


@router.post("/api/v1/quotations/{quotation_no}/convert-to-contract", response_model=ApiResponse[ContractResponse])
async def convert_quotation_to_contract(
    quotation_no: str,
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    """报价转合同"""
    service = QuotationService(db)
    result = await service.convert_to_contract(quotation_no)
    return ApiResponse.success(result, message="已转为合同")


# =====================================================================
# Contracts
# =====================================================================


@router.post("/api/v1/contracts", response_model=ApiResponse[ContractResponse], status_code=201)
async def create_contract(
    request_data: ContractCreateRequest,
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    """创建合同"""
    service = ContractService(db)
    result = await service.create(request_data)
    return ApiResponse.created(result)


@router.get("/api/v1/contracts", response_model=ApiResponse[PageResult[ContractResponse]])
async def list_contracts(
    customer_id: Optional[int] = Query(None),
    status: Optional[str] = Query(None),
    pagination: PaginationParams = Depends(get_pagination),
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    """合同列表"""
    service = ContractService(db)
    contracts, total = await service.list_contracts(
        customer_id=customer_id, status=status,
        page=pagination.page, size=pagination.size,
    )
    return ApiResponse.success(PageResult.of(contracts, total, pagination.page, pagination.size))


@router.get("/api/v1/contracts/{contract_no}", response_model=ApiResponse[ContractResponse])
async def get_contract(
    contract_no: str,
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    """合同详情"""
    service = ContractService(db)
    result = await service.get_by_contract_no(contract_no)
    return ApiResponse.success(result)


@router.put("/api/v1/contracts/{contract_no}/status", response_model=ApiResponse[ContractResponse])
async def update_contract_status(
    contract_no: str,
    request_data: ContractStatusUpdateRequest,
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    """更新合同状态"""
    service = ContractService(db)
    result = await service.update_status(contract_no, request_data)
    return ApiResponse.success(result, message="合同状态已更新")
