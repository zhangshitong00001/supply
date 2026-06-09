# =============================================================================
# Chuanliang Supply Chain System — Operation Domain Repositories
# =============================================================================

from typing import Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func, or_, and_

from app.shared.base_repository import BaseRepository
from app.operation.models import (
    BusinessOrder,
    BusinessTimeline,
    InternationalTransport,
    DomesticTransport,
    CustomsDeclaration,
    WarehouseRecord,
    CertificateRecord,
    Attachment,
)
from app.operation.schemas import BusinessOrderQueryRequest


class BusinessOrderRepository(BaseRepository[BusinessOrder]):
    def __init__(self, db: AsyncSession):
        super().__init__(BusinessOrder, db)

    async def get_by_business_no(self, business_no: str) -> Optional[BusinessOrder]:
        return await self.get_one(business_no=business_no)

    async def search(
        self,
        query: BusinessOrderQueryRequest,
        page: int = 0,
        size: int = 20,
    ) -> tuple[list[BusinessOrder], int]:
        stmt = select(BusinessOrder).where(BusinessOrder.is_deleted == False)

        if query.keyword:
            stmt = stmt.where(
                or_(
                    BusinessOrder.business_no.ilike(f"%{query.keyword}%"),
                    BusinessOrder.product_name.ilike(f"%{query.keyword}%"),
                )
            )
        if query.status:
            stmt = stmt.where(BusinessOrder.status == query.status)
        if query.customer_id:
            stmt = stmt.where(BusinessOrder.customer_id == query.customer_id)
        if query.operator_id:
            stmt = stmt.where(BusinessOrder.operator_id == query.operator_id)
        if query.business_type:
            stmt = stmt.where(BusinessOrder.business_type == query.business_type)
        if query.start_date:
            stmt = stmt.where(BusinessOrder.created_at >= query.start_date)
        if query.end_date:
            stmt = stmt.where(BusinessOrder.created_at <= query.end_date)

        stmt = stmt.order_by(BusinessOrder.created_at.desc())
        return await self.paginate(stmt, page=page, size=size)

    async def count_by_status(self, status: str) -> int:
        return await self.count(status=status, is_deleted=False)


class BusinessTimelineRepository(BaseRepository[BusinessTimeline]):
    def __init__(self, db: AsyncSession):
        super().__init__(BusinessTimeline, db)

    async def get_by_business_no(self, business_no: str) -> list[BusinessTimeline]:
        return await self.get_all(
            business_no=business_no,
            order_by=BusinessTimeline.created_at.asc(),
            limit=200,
        )


class InternationalTransportRepository(BaseRepository[InternationalTransport]):
    def __init__(self, db: AsyncSession):
        super().__init__(InternationalTransport, db)

    async def get_by_business_no(self, business_no: str) -> list[InternationalTransport]:
        return await self.get_all(business_no=business_no, limit=50)


class DomesticTransportRepository(BaseRepository[DomesticTransport]):
    def __init__(self, db: AsyncSession):
        super().__init__(DomesticTransport, db)

    async def get_by_business_no(self, business_no: str) -> list[DomesticTransport]:
        return await self.get_all(business_no=business_no, limit=50)


class CustomsDeclarationRepository(BaseRepository[CustomsDeclaration]):
    def __init__(self, db: AsyncSession):
        super().__init__(CustomsDeclaration, db)

    async def get_by_business_no(self, business_no: str) -> list[CustomsDeclaration]:
        return await self.get_all(business_no=business_no, limit=50)


class WarehouseRecordRepository(BaseRepository[WarehouseRecord]):
    def __init__(self, db: AsyncSession):
        super().__init__(WarehouseRecord, db)

    async def get_by_business_no(self, business_no: str) -> list[WarehouseRecord]:
        return await self.get_all(business_no=business_no, limit=50)


class CertificateRecordRepository(BaseRepository[CertificateRecord]):
    def __init__(self, db: AsyncSession):
        super().__init__(CertificateRecord, db)

    async def get_by_business_no(self, business_no: str) -> list[CertificateRecord]:
        return await self.get_all(business_no=business_no, limit=50)


class AttachmentRepository(BaseRepository[Attachment]):
    def __init__(self, db: AsyncSession):
        super().__init__(Attachment, db)

    async def get_by_business_no(self, business_no: str) -> list[Attachment]:
        return await self.get_all(business_no=business_no, limit=100)
