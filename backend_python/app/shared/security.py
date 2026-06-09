# =============================================================================
# Chuanliang Supply Chain System — JWT Security & Authentication
# =============================================================================

import uuid
import logging
from datetime import datetime, timedelta, timezone
from typing import Optional

import bcrypt
from jose import jwt, JWTError
from fastapi import Depends, Request
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.ext.asyncio import AsyncSession

from app.config import settings
from app.shared.db import get_db
from app.shared.exceptions import UnauthorizedException, TokenBlacklistedException, SessionExpiredException, ForbiddenException
from app.shared.redis import get_redis

logger = logging.getLogger(__name__)

# Password hashing — use bcrypt directly for compatibility with bcrypt 4.x

# OAuth2 scheme — extracts Bearer token from Authorization header
oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl=f"/api/v1/auth/login",
    auto_error=False,
)


# =============================================================================
# Token Helpers
# =============================================================================


def create_access_token(user_id: int, username: str, role: str, jti: str) -> str:
    """Create a JWT access token (24h expiry)."""
    now = datetime.now(timezone.utc)
    payload = {
        "sub": username,
        "user_id": user_id,
        "role": role,
        "jti": jti,
        "iat": now,
        "exp": now + timedelta(minutes=settings.JWT_ACCESS_TOKEN_EXPIRE_MINUTES),
        "type": "access",
    }
    return jwt.encode(payload, settings.JWT_SECRET, algorithm=settings.JWT_ALGORITHM)


def create_refresh_token(user_id: int, username: str, jti: str) -> str:
    """Create a JWT refresh token (7d expiry)."""
    now = datetime.now(timezone.utc)
    payload = {
        "sub": username,
        "user_id": user_id,
        "jti": jti,
        "iat": now,
        "exp": now + timedelta(minutes=settings.JWT_REFRESH_TOKEN_EXPIRE_MINUTES),
        "type": "refresh",
    }
    return jwt.encode(payload, settings.JWT_SECRET, algorithm=settings.JWT_ALGORITHM)


def decode_token(token: str) -> dict:
    """Decode and validate a JWT token. Raises JWTError on failure."""
    return jwt.decode(token, settings.JWT_SECRET, algorithms=[settings.JWT_ALGORITHM])


def hash_password(password: str) -> str:
    """Hash a plain-text password with bcrypt (truncates to 72 bytes)."""
    pwd_bytes = password.encode("utf-8")[:72]
    return bcrypt.hashpw(pwd_bytes, bcrypt.gensalt()).decode("utf-8")


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verify a plain-text password against its bcrypt hash."""
    try:
        return bcrypt.checkpw(
            plain_password.encode("utf-8")[:72],
            hashed_password.encode("utf-8"),
        )
    except Exception:
        return False


def generate_jti() -> str:
    """Generate a unique JWT ID for session tracking."""
    return str(uuid.uuid4())


# =============================================================================
# Auth Dependency — validates JWT + Redis session on every request
# =============================================================================


async def get_current_user(
    request: Request,
    token: Optional[str] = Depends(oauth2_scheme),
    db: AsyncSession = Depends(get_db),
):
    """FastAPI dependency: authenticate via JWT + Redis session validation.

    Returns the authenticated SystemUser ORM object.
    Raises UnauthorizedException on any auth failure.
    """
    if not token:
        raise UnauthorizedException("缺少认证令牌")

    # 1. Decode JWT
    try:
        payload = decode_token(token)
    except JWTError as e:
        raise UnauthorizedException(f"令牌无效或已过期: {str(e)}")

    # 2. Validate token type
    if payload.get("type") != "access":
        raise UnauthorizedException("请使用访问令牌而非刷新令牌")

    # 3. Redis session validation
    jti = payload.get("jti")
    if jti:
        try:
            redis = await get_redis()
            # Check blacklist
            if await redis.exists(f"blacklist:{jti}"):
                raise TokenBlacklistedException()
            # Check session existence
            if not await redis.exists(f"token:{jti}"):
                raise SessionExpiredException()
            # Update last access time
            await redis.expire(f"token:{jti}", settings.JWT_ACCESS_TOKEN_EXPIRE_MINUTES * 60)
        except (TokenBlacklistedException, SessionExpiredException):
            raise
        except Exception as e:
            # NOTE: Redis unavailable → fail open to preserve availability.
            # Revoked tokens would NOT be rejected during a Redis outage.
            # Monitor this log line to detect Redis issues early.
            logger.error(f"Redis session check failed — auth bypassed (non-fatal): {e}")

    # 4. Fetch user from DB
    user_id = payload.get("user_id")
    if not user_id:
        raise UnauthorizedException("令牌中缺少用户信息")

    # Lazy import to avoid circular dependency
    from app.auth.models import SystemUser
    from sqlalchemy import select

    result = await db.execute(select(SystemUser).where(SystemUser.id == user_id, SystemUser.is_deleted == False))
    user = result.scalar_one_or_none()

    if not user:
        raise UnauthorizedException("用户不存在")
    if not user.is_active:
        raise UnauthorizedException("账户已被禁用，请联系管理员")

    return user


def require_role(*allowed_roles: str):
    """Dependency factory: only allows users with specified roles.

    Usage:
        @router.post("")
        async def admin_only(user = Depends(require_role("ADMIN"))):
            ...
    """

    async def role_checker(current_user=Depends(get_current_user)):
        if current_user.role_type not in allowed_roles:
            raise ForbiddenException(f"需要以下角色之一: {', '.join(allowed_roles)}")
        return current_user

    return role_checker
