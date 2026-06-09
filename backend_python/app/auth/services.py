# =============================================================================
# Chuanliang Supply Chain System — Auth Service
# =============================================================================

import logging
from datetime import datetime, timezone

from sqlalchemy.ext.asyncio import AsyncSession

from app.config import settings
from app.shared.security import (
    hash_password,
    verify_password,
    create_access_token,
    create_refresh_token,
    generate_jti,
)
from app.shared.session import SessionManager
from app.shared.exceptions import (
    UnauthorizedException,
    NotFoundException,
    DuplicateResourceException,
    ForbiddenException,
    ValidationException,
)
from app.auth.models import SystemUser
from app.auth.repositories import UserRepository
from app.auth.schemas import (
    LoginRequest,
    RegisterRequest,
    LoginResponse,
    UserResponse,
    UserCreateRequest,
    UserUpdateRequest,
    TokenRefreshResponse,
)

logger = logging.getLogger(__name__)


class AuthService:
    """Authentication and user management service."""

    def __init__(self, db: AsyncSession, request_ip: str = ""):
        self.db = db
        self.user_repo = UserRepository(db)
        self.session_manager = SessionManager()
        self.request_ip = request_ip

    # ========================
    # Login
    # ========================

    async def login(self, request: LoginRequest) -> LoginResponse:
        user = await self.user_repo.get_by_username(request.username)
        if not user:
            raise UnauthorizedException("用户名或密码错误")
        if not user.is_active:
            raise UnauthorizedException("账户已被禁用，请联系管理员")
        if not verify_password(request.password, user.password_hash):
            raise UnauthorizedException("用户名或密码错误")

        # Create session in Redis
        jti = await self.session_manager.create_session(
            user_id=user.id,
            username=user.username,
            role=user.role_type,
            login_ip=self.request_ip,
            device="web",
        )

        # Generate tokens
        access_token = create_access_token(user.id, user.username, user.role_type, jti)
        refresh_token = create_refresh_token(user.id, user.username, jti)
        expires_in = settings.JWT_ACCESS_TOKEN_EXPIRE_MINUTES * 60

        # Update last login time
        user.last_login_at = datetime.now(timezone.utc).isoformat()
        await self.user_repo.update(user)

        logger.info("User logged in", extra={"user_id": user.id, "username": user.username})

        return LoginResponse(
            access_token=access_token,
            refresh_token=refresh_token,
            expires_in=expires_in,
            user=UserResponse.model_validate(user),
        )

    # ========================
    # Register
    # ========================

    async def register(self, request: RegisterRequest) -> UserResponse:
        if await self.user_repo.username_exists(request.username):
            raise DuplicateResourceException(f"用户名 '{request.username}' 已被注册")

        import uuid
        user_no = "USR" + uuid.uuid4().hex[:12].upper()

        user = await self.user_repo.create(
            user_no=user_no,
            username=request.username,
            password_hash=hash_password(request.password),
            display_name=request.display_name,
            role_type="OPERATOR",
            email=request.email,
            phone=request.phone,
            is_active=True,
        )

        logger.info("User registered", extra={"user_id": user.id, "username": user.username})
        return UserResponse.model_validate(user)

    # ========================
    # Token Refresh
    # ========================

    async def refresh_token(self, refresh_token_str: str) -> TokenRefreshResponse:
        from app.shared.security import decode_token
        from jose import JWTError

        try:
            payload = decode_token(refresh_token_str)
        except JWTError:
            raise UnauthorizedException("刷新令牌无效或已过期")

        if payload.get("type") != "refresh":
            raise UnauthorizedException("请使用刷新令牌")

        user_id = payload.get("user_id")
        username = payload.get("sub")
        old_jti = payload.get("jti")

        user = await self.user_repo.get_by_id(user_id)
        if not user or not user.is_active:
            raise UnauthorizedException("用户不存在或已被禁用")

        # Revoke old session
        if old_jti:
            await self.session_manager.revoke_session(user_id, old_jti)

        # Create new session
        new_jti = await self.session_manager.create_session(
            user_id=user.id,
            username=user.username,
            role=user.role_type,
            login_ip=self.request_ip,
            device="web",
        )

        access_token = create_access_token(user.id, user.username, user.role_type, new_jti)
        new_refresh_token = create_refresh_token(user.id, user.username, new_jti)
        expires_in = settings.JWT_ACCESS_TOKEN_EXPIRE_MINUTES * 60

        logger.info("Token refreshed", extra={"user_id": user_id})
        return TokenRefreshResponse(
            access_token=access_token,
            refresh_token=new_refresh_token,
            expires_in=expires_in,
        )

    # ========================
    # Logout
    # ========================

    async def logout(self, user: SystemUser, jti: str) -> None:
        await self.session_manager.revoke_session(user.id, jti)
        logger.info("User logged out", extra={"user_id": user.id})

    # ========================
    # Password Change
    # ========================

    async def change_password(self, user: SystemUser, old_password: str, new_password: str) -> None:
        if not verify_password(old_password, user.password_hash):
            raise ValidationException("原密码不正确")

        user.password_hash = hash_password(new_password)
        await self.user_repo.update(user)

        # Force logout on all devices after password change
        await self.session_manager.on_password_changed(user.id)
        logger.info("Password changed, all sessions revoked", extra={"user_id": user.id})

    # ========================
    # User CRUD (admin)
    # ========================

    async def create_user(self, request: UserCreateRequest) -> UserResponse:
        if await self.user_repo.username_exists(request.username):
            raise DuplicateResourceException(f"用户名 '{request.username}' 已存在")

        import uuid
        user_no = "USR" + uuid.uuid4().hex[:12].upper()

        user = await self.user_repo.create(
            user_no=user_no,
            username=request.username,
            password_hash=hash_password(request.password),
            display_name=request.display_name,
            role_type=request.role_type,
            department=request.department,
            phone=request.phone,
            email=request.email,
            is_active=request.is_active,
        )
        return UserResponse.model_validate(user)

    async def update_user(self, user_id: int, request: UserUpdateRequest) -> UserResponse:
        user = await self.user_repo.get_by_id(user_id)
        if not user:
            raise NotFoundException("用户", user_id)

        update_data = request.model_dump(exclude_unset=True)
        user = await self.user_repo.update(user, **update_data)
        return UserResponse.model_validate(user)

    async def toggle_user_status(self, user_id: int, is_active: bool) -> UserResponse:
        user = await self.user_repo.get_by_id(user_id)
        if not user:
            raise NotFoundException("用户", user_id)

        user = await self.user_repo.update(user, is_active=is_active)

        # If disabling, revoke all sessions
        if not is_active:
            await self.session_manager.on_password_changed(user_id)

        return UserResponse.model_validate(user)

    async def get_user(self, user_id: int) -> UserResponse:
        user = await self.user_repo.get_by_id(user_id)
        if not user:
            raise NotFoundException("用户", user_id)
        return UserResponse.model_validate(user)

    async def list_users(
        self,
        keyword: str | None = None,
        role: str | None = None,
        is_active: bool | None = None,
        page: int = 0,
        size: int = 20,
    ) -> tuple[list[UserResponse], int]:
        users, total = await self.user_repo.search_users(
            keyword=keyword, role=role, is_active=is_active, page=page, size=size,
        )
        return [UserResponse.model_validate(u) for u in users], total
