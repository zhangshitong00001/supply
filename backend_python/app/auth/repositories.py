# =============================================================================
# Chuanliang Supply Chain System — Auth Repositories
# =============================================================================

from typing import Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func, or_

from app.shared.base_repository import BaseRepository
from app.auth.models import SystemUser, SystemRole


class UserRepository(BaseRepository[SystemUser]):
    """Repository for SystemUser."""

    def __init__(self, db: AsyncSession):
        super().__init__(SystemUser, db)

    async def get_by_username(self, username: str) -> Optional[SystemUser]:
        stmt = (
            select(SystemUser)
            .where(SystemUser.username == username, SystemUser.is_deleted == False)
        )
        result = await self.db.execute(stmt)
        return result.scalar_one_or_none()

    async def get_by_user_no(self, user_no: str) -> Optional[SystemUser]:
        return await self.get_one(user_no=user_no)

    async def get_by_email(self, email: str) -> Optional[SystemUser]:
        return await self.get_one(email=email)

    async def search_users(
        self,
        keyword: Optional[str] = None,
        role: Optional[str] = None,
        is_active: Optional[bool] = None,
        page: int = 0,
        size: int = 20,
    ) -> tuple[list[SystemUser], int]:
        stmt = select(SystemUser).where(SystemUser.is_deleted == False)

        if keyword:
            stmt = stmt.where(
                or_(
                    SystemUser.username.ilike(f"%{keyword}%"),
                    SystemUser.display_name.ilike(f"%{keyword}%"),
                    SystemUser.email.ilike(f"%{keyword}%"),
                )
            )
        if role:
            stmt = stmt.where(SystemUser.role_type == role)
        if is_active is not None:
            stmt = stmt.where(SystemUser.is_active == is_active)

        stmt = stmt.order_by(SystemUser.created_at.desc())
        return await self.paginate(stmt, page=page, size=size)

    async def username_exists(self, username: str) -> bool:
        return await self.exists(username=username, is_deleted=False)


class RoleRepository(BaseRepository[SystemRole]):
    """Repository for SystemRole."""

    def __init__(self, db: AsyncSession):
        super().__init__(SystemRole, db)

    async def get_by_role_code(self, role_code: str) -> Optional[SystemRole]:
        return await self.get_one(role_code=role_code)
