# =============================================================================
# Chuanliang Supply Chain System — Customer Domain Router
# =============================================================================

from typing import Optional, Annotated

from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.shared.db import get_db
from app.shared.security import get_current_user
from app.shared.base_schema import ApiResponse, PageResult
from app.shared.pagination import PaginationParams, get_pagination
from app.auth.models import SystemUser
from app.customer.schemas import (
    CustomerCreateRequest,
    CustomerUpdateRequest,
    CustomerResponse,
    CustomerFinanceResponse,
    DeliveryAddressCreateRequest,
    DeliveryAddressResponse,
    SpecialRequirementCreateRequest,
    SpecialRequirementResponse,
    SupplierCreateRequest,
    SupplierUpdateRequest,
    SupplierResponse,
    SupplierPriceResponse,
    CustomsInfoResponse,
)
from app.customer.services import CustomerService, SupplierService, CustomsInfoService

router = APIRouter(tags=["客户管理"])


# =====================================================================
# Customers
# =====================================================================


@router.post("/api/v1/customers", response_model=ApiResponse[CustomerResponse], status_code=201)
async def create_customer(
    request_data: CustomerCreateRequest,
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    """创建客户 — 自动生成 CUS 编号"""
    service = CustomerService(db)
    result = await service.create(request_data)
    return ApiResponse.created(result)


@router.get("/api/v1/customers", response_model=ApiResponse[PageResult[CustomerResponse]])
async def list_customers(
    keyword: Optional[str] = Query(None, description="关键字搜索"),
    level: Optional[str] = Query(None, description="客户等级 A/B/C/D"),
    is_active: Optional[bool] = Query(None, description="是否活跃"),
    pagination: PaginationParams = Depends(get_pagination),
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    """客户列表 — 支持关键字/等级/活跃状态筛选"""
    service = CustomerService(db)
    customers, total = await service.list_customers(
        keyword=keyword, level=level, is_active=is_active,
        page=pagination.page, size=pagination.size,
    )
    return ApiResponse.success(PageResult.of(customers, total, pagination.page, pagination.size))


@router.get("/api/v1/customers/{customer_no}", response_model=ApiResponse[CustomerResponse])
async def get_customer(
    customer_no: str,
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    """客户详情"""
    service = CustomerService(db)
    result = await service.get_by_customer_no(customer_no)
    return ApiResponse.success(result)


@router.put("/api/v1/customers/{customer_id}", response_model=ApiResponse[CustomerResponse])
async def update_customer(
    customer_id: int,
    request_data: CustomerUpdateRequest,
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    """更新客户"""
    service = CustomerService(db)
    result = await service.update(customer_id, request_data)
    return ApiResponse.success(result)


@router.delete("/api/v1/customers/{customer_id}", response_model=ApiResponse)
async def delete_customer(
    customer_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    """软删除客户"""
    service = CustomerService(db)
    await service.soft_delete(customer_id)
    return ApiResponse.success(message="客户已删除")


# ---- Customer Finance ----


@router.get("/api/v1/customers/{customer_no}/finance", response_model=ApiResponse[CustomerFinanceResponse])
async def get_customer_finance(
    customer_no: str,
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    """客户财务信息"""
    service = CustomerService(db)
    result = await service.get_finance(customer_no)
    return ApiResponse.success(result)


# ---- Delivery Addresses ----


@router.get("/api/v1/customers/{customer_no}/addresses", response_model=ApiResponse[list[DeliveryAddressResponse]])
async def get_customer_addresses(
    customer_no: str,
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    """客户收货地址列表"""
    service = CustomerService(db)
    result = await service.get_addresses(customer_no)
    return ApiResponse.success(result)


@router.post("/api/v1/customers/{customer_no}/addresses", response_model=ApiResponse[DeliveryAddressResponse])
async def add_customer_address(
    customer_no: str,
    request_data: DeliveryAddressCreateRequest,
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    """添加收货地址"""
    service = CustomerService(db)
    result = await service.add_address(customer_no, request_data)
    return ApiResponse.created(result)


# ---- Special Requirements ----


@router.get("/api/v1/customers/{customer_no}/requirements", response_model=ApiResponse[list[SpecialRequirementResponse]])
async def get_customer_requirements(
    customer_no: str,
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    """客户特殊要求列表"""
    service = CustomerService(db)
    result = await service.get_requirements(customer_no)
    return ApiResponse.success(result)


@router.post("/api/v1/customers/{customer_no}/requirements", response_model=ApiResponse[SpecialRequirementResponse])
async def add_customer_requirement(
    customer_no: str,
    request_data: SpecialRequirementCreateRequest,
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    """添加特殊要求"""
    service = CustomerService(db)
    result = await service.add_requirement(customer_no, request_data)
    return ApiResponse.created(result)


# =====================================================================
# Suppliers
# =====================================================================


@router.post("/api/v1/suppliers", response_model=ApiResponse[SupplierResponse], status_code=201)
async def create_supplier(
    request_data: SupplierCreateRequest,
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    """创建供应商 — 自动生成 SUP 编号"""
    service = SupplierService(db)
    result = await service.create(request_data)
    return ApiResponse.created(result)


@router.get("/api/v1/suppliers", response_model=ApiResponse[PageResult[SupplierResponse]])
async def list_suppliers(
    keyword: Optional[str] = Query(None),
    supplier_type: Optional[str] = Query(None, alias="type"),
    is_active: Optional[bool] = Query(None),
    pagination: PaginationParams = Depends(get_pagination),
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    """供应商列表"""
    service = SupplierService(db)
    suppliers, total = await service.list_suppliers(
        keyword=keyword, supplier_type=supplier_type, is_active=is_active,
        page=pagination.page, size=pagination.size,
    )
    return ApiResponse.success(PageResult.of(suppliers, total, pagination.page, pagination.size))


@router.get("/api/v1/suppliers/{supplier_no}", response_model=ApiResponse[SupplierResponse])
async def get_supplier(
    supplier_no: str,
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    """供应商详情"""
    service = SupplierService(db)
    result = await service.get_by_supplier_no(supplier_no)
    return ApiResponse.success(result)


@router.put("/api/v1/suppliers/{supplier_id}", response_model=ApiResponse[SupplierResponse])
async def update_supplier(
    supplier_id: int,
    request_data: SupplierUpdateRequest,
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    """更新供应商"""
    service = SupplierService(db)
    result = await service.update(supplier_id, request_data)
    return ApiResponse.success(result)


@router.delete("/api/v1/suppliers/{supplier_id}", response_model=ApiResponse)
async def delete_supplier(
    supplier_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    """软删除供应商"""
    service = SupplierService(db)
    await service.soft_delete(supplier_id)
    return ApiResponse.success(message="供应商已删除")


@router.get("/api/v1/suppliers/{supplier_no}/prices", response_model=ApiResponse[list[SupplierPriceResponse]])
async def get_supplier_prices(
    supplier_no: str,
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    """供应商报价列表"""
    service = SupplierService(db)
    result = await service.get_prices(supplier_no)
    return ApiResponse.success(result)


# =====================================================================
# Customs Info
# =====================================================================


@router.get("/api/v1/customs-info", response_model=ApiResponse[PageResult[CustomsInfoResponse]])
async def search_customs_info(
    keyword: Optional[str] = Query(None, alias="hs_code"),
    product_name: Optional[str] = Query(None),
    pagination: PaginationParams = Depends(get_pagination),
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    """HS编码搜索"""
    search_keyword = keyword or product_name
    service = CustomsInfoService(db)
    items, total = await service.search(
        keyword=search_keyword, page=pagination.page, size=pagination.size,
    )
    return ApiResponse.success(PageResult.of(items, total, pagination.page, pagination.size))


@router.get("/api/v1/customs-info/query", response_model=ApiResponse[PageResult[CustomsInfoResponse]])
async def query_customs_info(
    origin: Optional[str] = Query(None, description="原产国"),
    hs_code: Optional[str] = Query(None, description="HS编码"),
    keyword: Optional[str] = Query(None, description="关键词"),
    pagination: PaginationParams = Depends(get_pagination),
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    """按原产国+HS编码+关键词查询"""
    service = CustomsInfoService(db)
    items, total = await service.search(
        keyword=keyword or hs_code,
        origin_country=origin,
        page=pagination.page,
        size=pagination.size,
    )
    return ApiResponse.success(PageResult.of(items, total, pagination.page, pagination.size))


@router.get("/api/v1/customs-info/{hs_code}", response_model=ApiResponse[CustomsInfoResponse])
async def get_customs_info(
    hs_code: str,
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    """HS编码详情"""
    service = CustomsInfoService(db)
    result = await service.get_by_hs_code(hs_code)
    return ApiResponse.success(result)
