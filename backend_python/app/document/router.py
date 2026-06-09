# =============================================================================
# Chuanliang Supply Chain System — Document Router
# =============================================================================

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.shared.db import get_db
from app.shared.security import get_current_user
from app.shared.base_schema import ApiResponse
from app.auth.models import SystemUser

router = APIRouter(prefix="/api/v1/documents", tags=["文档"])


@router.get("", response_model=ApiResponse)
async def list_all_documents(
    business_no: str | None = None,
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    """文档列表（全部或按业务编号筛选）"""
    return ApiResponse.success([])


@router.post("/upload", response_model=ApiResponse)
async def upload_document(
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    """上传文档（占位）"""
    return ApiResponse.success({"file_url": "", "file_name": ""}, message="上传成功")


@router.get("/{business_no}", response_model=ApiResponse)
async def list_documents(
    business_no: str,
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    """文档列表"""
    return ApiResponse.success([])


@router.get("/{document_id}/download", response_model=ApiResponse)
async def download_document(
    document_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    """下载文档（占位）"""
    return ApiResponse.success({"download_url": ""}, message="下载链接已生成")


@router.delete("/{document_id}", response_model=ApiResponse)
async def delete_document(
    document_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    """删除文档"""
    return ApiResponse.success(message="文档已删除")


@router.post("/parse-excel", response_model=ApiResponse)
async def parse_excel(
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    """解析Excel（占位）"""
    return ApiResponse.success({"rows": 0})


@router.post("/archive/{business_no}", response_model=ApiResponse)
async def archive_business(
    business_no: str,
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    """归档业务"""
    return ApiResponse.success(message="归档成功")


@router.post("/export-pdfs", response_model=ApiResponse)
async def export_pdfs(
    db: AsyncSession = Depends(get_db),
    current_user: SystemUser = Depends(get_current_user),
):
    """批量导出PDF（占位）"""
    return ApiResponse.success({"url": ""})
