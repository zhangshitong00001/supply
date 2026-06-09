# =============================================================================
# Chuanliang Supply Chain System — Inquiry Domain Repositories
# =============================================================================

from typing import Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, or_

from app.shared.base_repository import BaseRepository
from app.inquiry.models import (
    InquiryOrder,
    InquiryDetail,
    Quotation,
    QuotationItem,
    SalesContract,
)


class InquiryRepository(BaseRepository[InquiryOrder]):
    def __init__(self, db: AsyncSession):
        super().__init__(InquiryOrder, db)

    async def get_by_inquiry_no(self, inquiry_no: str) -> Optional[InquiryOrder]:
        return await self.get_one(inquiry_no=inquiry_no)

    async def search(
        self,
        keyword: Optional[str] = None,
        status: Optional[str] = None,
        customer_id: Optional[int] = None,
        page: int = 0,
        size: int = 20,
    ) -> tuple[list[InquiryOrder], int]:
        stmt = select(InquiryOrder).where(InquiryOrder.is_deleted == False)

        if keyword:
            stmt = stmt.where(
                or_(
                    InquiryOrder.inquiry_no.ilike(f"%{keyword}%"),
                    InquiryOrder.product_name.ilike(f"%{keyword}%"),
                )
            )
        if status:
            stmt = stmt.where(InquiryOrder.status == status)
        if customer_id:
            stmt = stmt.where(InquiryOrder.customer_id == customer_id)

        stmt = stmt.order_by(InquiryOrder.created_at.desc())
        return await self.paginate(stmt, page=page, size=size)


class InquiryDetailRepository(BaseRepository[InquiryDetail]):
    def __init__(self, db: AsyncSession):
        super().__init__(InquiryDetail, db)

    async def get_by_inquiry_id(self, inquiry_id: int) -> list[InquiryDetail]:
        return await self.get_all(inquiry_id=inquiry_id, limit=100)


class QuotationRepository(BaseRepository[Quotation]):
    def __init__(self, db: AsyncSession):
        super().__init__(Quotation, db)

    async def get_by_quotation_no(self, quotation_no: str) -> Optional[Quotation]:
        return await self.get_one(quotation_no=quotation_no)

    async def search(
        self,
        customer_id: Optional[int] = None,
        status: Optional[str] = None,
        page: int = 0,
        size: int = 20,
    ) -> tuple[list[Quotation], int]:
        stmt = select(Quotation).where(Quotation.is_deleted == False)

        if customer_id:
            stmt = stmt.where(Quotation.customer_id == customer_id)
        if status:
            stmt = stmt.where(Quotation.status == status)

        stmt = stmt.order_by(Quotation.created_at.desc())
        return await self.paginate(stmt, page=page, size=size)


class ContractRepository(BaseRepository[SalesContract]):
    def __init__(self, db: AsyncSession):
        super().__init__(SalesContract, db)

    async def get_by_contract_no(self, contract_no: str) -> Optional[SalesContract]:
        return await self.get_one(contract_no=contract_no)

    async def search(
        self,
        customer_id: Optional[int] = None,
        status: Optional[str] = None,
        page: int = 0,
        size: int = 20,
    ) -> tuple[list[SalesContract], int]:
        stmt = select(SalesContract).where(SalesContract.is_deleted == False)

        if customer_id:
            stmt = stmt.where(SalesContract.customer_id == customer_id)
        if status:
            stmt = stmt.where(SalesContract.status == status)

        stmt = stmt.order_by(SalesContract.created_at.desc())
        return await self.paginate(stmt, page=page, size=size)
