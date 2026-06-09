# =============================================================================
# Chuanliang Supply Chain System — Analytics Router
# =============================================================================

from typing import Optional
from datetime import date

from fastapi import APIRouter, Depends, Query
from sqlalchemy import func, select, case
from sqlalchemy.ext.asyncio import AsyncSession

from app.shared.db import get_db
from app.shared.security import get_current_user
from app.shared.base_schema import ApiResponse, PageResult
from app.shared.pagination import PaginationParams, get_pagination
from app.auth.models import SystemUser
from app.operation.models import BusinessOrder

router = APIRouter(prefix="/api/v1/analytics", tags=["分析报表"])


@router.get("/full-query", response_model=ApiResponse)
async def full_query(
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
    keyword: Optional[str] = Query(None),
    status: Optional[str] = Query(None),
    start_date: Optional[str] = Query(None),
    end_date: Optional[str] = Query(None),
    pagination: PaginationParams = Depends(get_pagination),
):
    """全量数据查询"""
    query = select(BusinessOrder).where(BusinessOrder.is_deleted == False)
    if keyword:
        query = query.where(
            (BusinessOrder.business_no.ilike(f"%{keyword}%"))
            | (BusinessOrder.product_name.ilike(f"%{keyword}%"))
        )
    if status:
        query = query.where(BusinessOrder.status == status)
    count_query = select(func.count()).select_from(query.subquery())
    total = (await db.execute(count_query)).scalar() or 0
    query = query.offset((pagination.page) * pagination.size).limit(pagination.size).order_by(BusinessOrder.created_at.desc())
    result = await db.execute(query)
    orders = result.scalars().all()
    return ApiResponse.success(PageResult(
        content=[_serialize_order(o) for o in orders],
        page=pagination.page, size=pagination.size,
        total_elements=total,
        total_pages=(total + pagination.size - 1) // pagination.size if total > 0 else 0,
    ))


@router.get("/dashboard-stats", response_model=ApiResponse)
async def dashboard_stats(
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    """仪表盘统计"""
    # Total orders
    total = (await db.execute(
        select(func.count()).select_from(BusinessOrder).where(BusinessOrder.is_deleted == False)
    )).scalar() or 0

    # Today's orders
    today_count = (await db.execute(
        select(func.count()).select_from(BusinessOrder).where(
            BusinessOrder.is_deleted == False,
            func.date(BusinessOrder.created_at) == func.current_date(),
        )
    )).scalar() or 0

    # By status
    completed = (await db.execute(
        select(func.count()).select_from(BusinessOrder).where(
            BusinessOrder.is_deleted == False, BusinessOrder.status == "COMPLETED"
        )
    )).scalar() or 0

    anomaly = (await db.execute(
        select(func.count()).select_from(BusinessOrder).where(
            BusinessOrder.is_deleted == False, BusinessOrder.status == "ABNORMAL"
        )
    )).scalar() or 0

    pending = (await db.execute(
        select(func.count()).select_from(BusinessOrder).where(
            BusinessOrder.is_deleted == False, BusinessOrder.status == "CREATED"
        )
    )).scalar() or 0

    in_progress = total - completed - anomaly - pending

    # Recent orders
    recent_query = (
        select(BusinessOrder)
        .where(BusinessOrder.is_deleted == False)
        .order_by(BusinessOrder.created_at.desc())
        .limit(10)
    )
    recent_result = await db.execute(recent_query)
    recent_orders = [_serialize_order(o) for o in recent_result.scalars().all()]

    return ApiResponse.success({
        "total": total,
        "todayCount": today_count,
        "completed": completed,
        "anomaly": anomaly,
        "pending": pending,
        "inProgress": in_progress,
        "recentOrders": recent_orders,
    })


def _serialize_order(order: BusinessOrder) -> dict:
    return {
        "id": order.id,
        "business_no": order.business_no,
        "customer_id": order.customer_id,
        "business_type": order.business_type,
        "product_name": order.product_name,
        "status": order.status,
        "current_node": order.current_node,
        "created_at": order.created_at.isoformat() if order.created_at else None,
    }
