# =============================================================================
# Chuanliang Supply Chain System — Auth Models
# =============================================================================

from sqlalchemy import BigInteger, String, Boolean, Text, text
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column

from app.shared.base_model import Base, TimestampMixin, SoftDeleteMixin


class SystemUser(TimestampMixin, SoftDeleteMixin, Base):
    """System user account."""

    __tablename__ = "sys_user"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True, autoincrement=True)
    user_no: Mapped[str] = mapped_column(String(32), unique=True, nullable=False, comment="用户编号")
    username: Mapped[str] = mapped_column(String(64), unique=True, nullable=False, comment="用户名")
    password_hash: Mapped[str] = mapped_column(String(256), nullable=False, comment="密码哈希(bcrypt)")
    display_name: Mapped[str | None] = mapped_column(String(128), comment="显示名称")
    role_type: Mapped[str] = mapped_column(
        String(32), nullable=False, default="OPERATOR",
        comment="角色类型: ADMIN/经理/操作/财务/销售/客户/供应商/司机"
    )
    department: Mapped[str | None] = mapped_column(String(128), comment="部门")
    phone: Mapped[str | None] = mapped_column(String(32), comment="手机号")
    email: Mapped[str | None] = mapped_column(String(128), comment="邮箱")
    wechat_openid: Mapped[str | None] = mapped_column(String(128), comment="微信OpenID")
    wechat_work_userid: Mapped[str | None] = mapped_column(String(128), comment="企业微信UserID")
    operation_post: Mapped[dict | None] = mapped_column(
        JSONB, comment="操作岗位(JSON数组): ['国际段','国内段','报关','仓储','办证']"
    )
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, server_default=text("true"), comment="是否启用")
    last_login_at: Mapped[str | None] = mapped_column(Text, comment="最后登录时间")


class SystemRole(TimestampMixin, SoftDeleteMixin, Base):
    """System role with permission configuration."""

    __tablename__ = "system_role"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True, autoincrement=True)
    role_code: Mapped[str] = mapped_column(String(32), unique=True, nullable=False, comment="角色编码")
    role_name: Mapped[str] = mapped_column(String(128), nullable=False, comment="角色名称")
    permissions: Mapped[dict | None] = mapped_column(JSONB, comment="权限配置(JSON)")
    description: Mapped[str | None] = mapped_column(Text, comment="角色描述")
