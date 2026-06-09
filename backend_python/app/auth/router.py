# =============================================================================
# Chuanliang Supply Chain System — Auth Router
# =============================================================================

from typing import Optional

from fastapi import APIRouter, Depends, Request
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.ext.asyncio import AsyncSession

from app.shared.db import get_db
from app.shared.security import get_current_user, require_role
from app.shared.base_schema import ApiResponse, PageResult
from app.shared.pagination import PaginationParams, get_pagination
from app.auth.models import SystemUser
from app.auth.schemas import (
    LoginRequest,
    RegisterRequest,
    RefreshRequest,
    ChangePasswordRequest,
    LoginResponse,
    TokenRefreshResponse,
    UserResponse,
    UserCreateRequest,
    UserUpdateRequest,
    UserStatusRequest,
)
from app.auth.services import AuthService

router = APIRouter(prefix="/api/v1/auth", tags=["认证"])

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/v1/auth/login", auto_error=False)


def _get_client_ip(request: Request) -> str:
    return request.client.host if request.client else "unknown"


def _get_jti_from_token(token: str | None) -> str:
    if not token:
        return ""
    try:
        from app.shared.security import decode_token
        payload = decode_token(token)
        return payload.get("jti", "")
    except Exception:
        return ""


# ========================
# Public endpoints
# ========================


@router.post("/login", response_model=ApiResponse[LoginResponse])
async def login(
    request_data: LoginRequest,
    request: Request,
    db: AsyncSession = Depends(get_db),
):
    """用户登录 — 返回 JWT access token + refresh token"""
    service = AuthService(db, _get_client_ip(request))
    result = await service.login(request_data)
    return ApiResponse.success(result, message="登录成功")


@router.post("/register", response_model=ApiResponse[UserResponse])
async def register(
    request_data: RegisterRequest,
    db: AsyncSession = Depends(get_db),
):
    """用户注册 — 默认角色为 OPERATOR"""
    service = AuthService(db)
    result = await service.register(request_data)
    return ApiResponse.created(result, message="注册成功")


@router.post("/refresh", response_model=ApiResponse[TokenRefreshResponse])
async def refresh_token(
    request_data: RefreshRequest,
    request: Request,
    db: AsyncSession = Depends(get_db),
):
    """刷新令牌 — 旧 token 加入黑名单，发放新 token"""
    service = AuthService(db, _get_client_ip(request))
    result = await service.refresh_token(request_data.refresh_token)
    return ApiResponse.success(result, message="令牌刷新成功")


# ========================
# Authenticated endpoints
# ========================


@router.get("/me", response_model=ApiResponse[UserResponse])
async def get_current_user_info(
    current_user: SystemUser = Depends(get_current_user),
):
    """获取当前登录用户信息"""
    return ApiResponse.success(UserResponse.model_validate(current_user))


@router.post("/logout")
async def logout(
    request: Request,
    current_user: SystemUser = Depends(get_current_user),
    token: str | None = Depends(oauth2_scheme),
    db: AsyncSession = Depends(get_db),
):
    """退出登录 — 将当前 token 加入 Redis 黑名单"""
    jti = _get_jti_from_token(token)
    service = AuthService(db)
    await service.logout(current_user, jti)
    return ApiResponse.success(message="已退出登录")


@router.post("/change-password", response_model=ApiResponse)
async def change_password(
    request_data: ChangePasswordRequest,
    current_user: SystemUser = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """修改密码 — 修改后所有设备强制下线"""
    service = AuthService(db)
    await service.change_password(current_user, request_data.old_password, request_data.new_password)
    return ApiResponse.success(message="密码修改成功，请重新登录")


# ========================
# Admin: User management
# ========================


@router.post("/users", response_model=ApiResponse[UserResponse])
async def create_user(
    request_data: UserCreateRequest,
    current_user: SystemUser = Depends(require_role("ADMIN")),
    db: AsyncSession = Depends(get_db),
):
    service = AuthService(db)
    result = await service.create_user(request_data)
    return ApiResponse.created(result, message="用户创建成功")


@router.get("/users", response_model=ApiResponse[PageResult[UserResponse]])
async def list_users(
    keyword: Optional[str] = None,
    role: Optional[str] = None,
    is_active: Optional[bool] = None,
    pagination: PaginationParams = Depends(get_pagination),
    current_user: SystemUser = Depends(require_role("ADMIN")),
    db: AsyncSession = Depends(get_db),
):
    """管理员获取用户列表"""
    service = AuthService(db)
    users, total = await service.list_users(
        keyword=keyword, role=role, is_active=is_active,
        page=pagination.page, size=pagination.size,
    )
    return ApiResponse.success(PageResult.of(users, total, pagination.page, pagination.size))


@router.get("/users/{user_id}", response_model=ApiResponse[UserResponse])
async def get_user(
    user_id: int,
    current_user: SystemUser = Depends(require_role("ADMIN")),
    db: AsyncSession = Depends(get_db),
):
    """管理员获取用户详情"""
    service = AuthService(db)
    result = await service.get_user(user_id)
    return ApiResponse.success(result)


@router.put("/users/{user_id}", response_model=ApiResponse[UserResponse])
async def update_user(
    user_id: int,
    request_data: UserUpdateRequest,
    current_user: SystemUser = Depends(require_role("ADMIN")),
    db: AsyncSession = Depends(get_db),
):
    """管理员更新用户"""
    service = AuthService(db)
    result = await service.update_user(user_id, request_data)
    return ApiResponse.success(result, message="用户更新成功")


@router.put("/users/{user_id}/status", response_model=ApiResponse[UserResponse])
async def toggle_user_status(
    user_id: int,
    request_data: UserStatusRequest,
    current_user: SystemUser = Depends(require_role("ADMIN")),
    db: AsyncSession = Depends(get_db),
):
    """管理员启用/禁用用户"""
    service = AuthService(db)
    result = await service.toggle_user_status(user_id, request_data.is_active)
    msg = "用户已启用" if request_data.is_active else "用户已禁用"
    return ApiResponse.success(result, message=msg)
