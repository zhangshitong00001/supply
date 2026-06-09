# =============================================================================
# Chuanliang Supply Chain System — Generic Async Repository
# =============================================================================

from typing import Generic, TypeVar, Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func, and_, or_
from sqlalchemy.sql import Select
from sqlalchemy import delete as sql_delete

ModelType = TypeVar("ModelType")


class BaseRepository(Generic[ModelType]):
    """Generic async CRUD repository with soft-delete support."""

    def __init__(self, model: type[ModelType], db: AsyncSession):
        self.model = model
        self.db = db

    # ---- Read ----

    async def get_by_id(self, obj_id: int) -> Optional[ModelType]:
        stmt = select(self.model).where(self.model.id == obj_id)
        # Auto-filter soft-deleted if the model has the attribute
        if hasattr(self.model, "is_deleted"):
            stmt = stmt.where(self.model.is_deleted == False)
        result = await self.db.execute(stmt)
        return result.scalar_one_or_none()

    async def get_one(self, **filters) -> Optional[ModelType]:
        stmt = select(self.model)
        if hasattr(self.model, "is_deleted"):
            stmt = stmt.where(self.model.is_deleted == False)
        for key, value in filters.items():
            stmt = stmt.where(getattr(self.model, key) == value)
        result = await self.db.execute(stmt)
        return result.scalar_one_or_none()

    async def get_all(
        self, skip: int = 0, limit: int = 100, order_by=None, **filters
    ) -> list[ModelType]:
        stmt = select(self.model)
        if hasattr(self.model, "is_deleted"):
            stmt = stmt.where(self.model.is_deleted == False)
        for key, value in filters.items():
            stmt = stmt.where(getattr(self.model, key) == value)
        if order_by is not None:
            stmt = stmt.order_by(order_by)
        stmt = stmt.offset(skip).limit(limit)
        result = await self.db.execute(stmt)
        return list(result.scalars().all())

    # ---- Create ----

    async def create(self, **kwargs) -> ModelType:
        obj = self.model(**kwargs)
        self.db.add(obj)
        await self.db.flush()
        await self.db.refresh(obj)
        return obj

    async def bulk_create(self, items: list[dict]) -> list[ModelType]:
        objs = [self.model(**item) for item in items]
        self.db.add_all(objs)
        await self.db.flush()
        return objs

    # ---- Update ----

    async def update(self, obj: ModelType, **kwargs) -> ModelType:
        for key, value in kwargs.items():
            if hasattr(obj, key) and value is not None:
                setattr(obj, key, value)
        # Auto-set updated_by if the model has the attribute
        if hasattr(obj, "updated_by") and "updated_by" not in kwargs:
            pass  # Caller must set updated_by explicitly
        self.db.add(obj)
        await self.db.flush()
        await self.db.refresh(obj)
        return obj

    # ---- Delete ----

    async def soft_delete(self, obj_id: int) -> None:
        if hasattr(self.model, "is_deleted"):
            obj = await self.get_by_id(obj_id)
            if obj:
                obj.is_deleted = True
                self.db.add(obj)
                await self.db.flush()

    async def hard_delete(self, obj_id: int) -> None:
        stmt = sql_delete(self.model).where(self.model.id == obj_id)
        await self.db.execute(stmt)
        await self.db.flush()

    # ---- Pagination ----

    async def paginate(
        self,
        stmt: Select,
        page: int = 0,
        size: int = 20,
    ) -> tuple[list[ModelType], int]:
        """Execute a paginated query. Returns (items, total_count)."""
        # Count total
        count_stmt = select(func.count()).select_from(stmt.subquery())
        total = await self.db.scalar(count_stmt) or 0

        # Fetch page
        page_stmt = stmt.offset(page * size).limit(size)
        result = await self.db.execute(page_stmt)
        items = list(result.scalars().all())

        return items, total

    # ---- Utilities ----

    async def count(self, **filters) -> int:
        stmt = select(func.count()).select_from(self.model)
        if hasattr(self.model, "is_deleted"):
            stmt = stmt.where(self.model.is_deleted == False)
        for key, value in filters.items():
            stmt = stmt.where(getattr(self.model, key) == value)
        result = await self.db.scalar(stmt)
        return result or 0

    async def exists(self, **filters) -> bool:
        cnt = await self.count(**filters)
        return cnt > 0
