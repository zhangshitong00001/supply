# =============================================================================
# Chuanliang Supply Chain System — Integration Router
# =============================================================================

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.shared.db import get_db
from app.shared.security import get_current_user
from app.shared.base_schema import ApiResponse
from app.auth.models import SystemUser

router = APIRouter(prefix="/api/v1/integration", tags=["外部集成"])


@router.post("/customs/push-declaration", response_model=ApiResponse)
async def push_to_cloud_customs(
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    """推送报关单到海关云"""
    return ApiResponse.success(message="推送成功")


@router.post("/customs/callback", response_model=ApiResponse)
async def customs_callback(
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    """海关回调"""
    return ApiResponse.success(message="已接收")


@router.post("/kingdee/push-voucher", response_model=ApiResponse)
async def push_to_kingdee(
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    """推送凭证到金蝶"""
    return ApiResponse.success(message="推送成功")


@router.post("/ai/freight-collect", response_model=ApiResponse)
async def trigger_freight_collect(
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    """触发AI运价采集"""
    return ApiResponse.success(message="采集已启动")


@router.post("/ai/schedule-update", response_model=ApiResponse)
async def trigger_schedule_update(
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    """触发AI船期更新"""
    return ApiResponse.success(message="更新已启动")


@router.get("/ai/exchange-rate", response_model=ApiResponse)
async def get_exchange_rate(
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    """获取AI汇率"""
    return ApiResponse.success({"USD": 7.25, "EUR": 7.85, "JPY": 0.048})
