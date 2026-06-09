# =============================================================================
# Chuanliang Supply Chain System — Auth Schemas (Pydantic)
# =============================================================================

from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field, EmailStr, field_validator


# ---- Request Schemas ----


class LoginRequest(BaseModel):
    username: str = Field(..., min_length=2, max_length=64, description="用户名")
    password: str = Field(..., min_length=6, max_length=128, description="密码")


class RegisterRequest(BaseModel):
    username: str = Field(..., min_length=2, max_length=64, description="用户名")
    password: str = Field(..., min_length=6, max_length=128, description="密码（至少6位）")
    display_name: str = Field(..., min_length=1, max_length=128, description="显示名称")
    email: Optional[EmailStr] = None
    phone: Optional[str] = Field(None, min_length=7, max_length=32)

    @field_validator("password")
    @classmethod
    def password_strength(cls, v: str) -> str:
        if len(v) < 6:
            raise ValueError("密码长度至少6位")
        if v.isdigit() or v.isalpha():
            raise ValueError("密码需包含字母和数字")
        return v


class RefreshRequest(BaseModel):
    refresh_token: str = Field(..., description="刷新令牌")


class ChangePasswordRequest(BaseModel):
    old_password: str = Field(..., description="原密码")
    new_password: str = Field(..., min_length=6, max_length=128, description="新密码（至少6位）")

    @field_validator("new_password")
    @classmethod
    def password_strength(cls, v: str) -> str:
        if len(v) < 6:
            raise ValueError("密码长度至少6位")
        if v.isdigit() or v.isalpha():
            raise ValueError("密码需包含字母和数字")
        return v


# ---- User Management ----


class UserCreateRequest(BaseModel):
    username: str = Field(..., min_length=2, max_length=64)
    password: str = Field(..., min_length=6, max_length=128)
    display_name: str = Field(..., min_length=1, max_length=128)
    role_type: str = Field(default="OPERATOR", description="角色类型")
    department: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[EmailStr] = None
    is_active: bool = True


class UserUpdateRequest(BaseModel):
    display_name: Optional[str] = Field(None, min_length=1, max_length=128)
    role_type: Optional[str] = None
    department: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[EmailStr] = None
    is_active: Optional[bool] = None


class UserStatusRequest(BaseModel):
    is_active: bool = Field(..., description="启用/禁用")


# ---- Response Schemas ----


class UserResponse(BaseModel):
    id: int
    user_no: str
    username: str
    display_name: Optional[str] = None
    role_type: str
    department: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[str] = None
    is_active: bool
    last_login_at: Optional[str] = None
    created_at: Optional[datetime] = None

    model_config = {"from_attributes": True}


class LoginResponse(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "Bearer"
    expires_in: int = Field(..., description="Access token 过期时间(秒)")
    user: UserResponse


class TokenRefreshResponse(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "Bearer"
    expires_in: int
