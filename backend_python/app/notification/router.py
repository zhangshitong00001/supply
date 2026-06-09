# =============================================================================
# Chuanliang Supply Chain System — Notification Router
# =============================================================================

from typing import Optional

from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.shared.db import get_db
from app.shared.security import get_current_user
from app.shared.base_schema import ApiResponse, PageResult
from app.shared.pagination import PaginationParams, get_pagination
from app.auth.models import SystemUser

router = APIRouter(prefix="/api/v1/notifications", tags=["通知"])


@router.post("/send", response_model=ApiResponse)
async def send_notification(
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    """发送通知（占位）"""
    return ApiResponse.success(message="通知已发送")


@router.get("", response_model=ApiResponse)
async def list_notifications(
    recipient_id: Optional[int] = Query(None),
    is_read: Optional[bool] = Query(None),
    pagination: PaginationParams = Depends(get_pagination),
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    """通知列表"""
    return ApiResponse.success(PageResult(content=[], page=0, size=20, total_elements=0, total_pages=0))


@router.put("/{notification_id}/read", response_model=ApiResponse)
async def mark_as_read(
    notification_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    """标记已读"""
    return ApiResponse.success(message="已标记为已读")


@router.post("/read-all", response_model=ApiResponse)
async def mark_all_read(
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    """全部标记已读"""
    return ApiResponse.success(message="已全部标记为已读")


@router.get("/unread-count", response_model=ApiResponse)
async def get_unread_count(
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    """未读计数"""
    return ApiResponse.success({"count": 0})
