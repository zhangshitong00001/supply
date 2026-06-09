# =============================================================================
# Chuanliang Supply Chain System — Finance Domain Repositories
# =============================================================================

from typing import Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.shared.base_repository import BaseRepository
from app.finance.models import (
    AccountsReceivable,
    AccountsPayable,
    ForeignExchange,
    InvoiceRecord,
)


class ARRepository(BaseRepository[AccountsReceivable]):
    def __init__(self, db: AsyncSession):
        super().__init__(AccountsReceivable, db)

    async def get_by_ar_no(self, ar_no: str) -> Optional[AccountsReceivable]:
        return await self.get_one(ar_no=ar_no)

    async def get_by_business_no(self, business_no: str) -> list[AccountsReceivable]:
        return await self.get_all(business_no=business_no, limit=200)

    async def search(
        self,
        status: Optional[str] = None,
        customer_id: Optional[int] = None,
        business_no: Optional[str] = None,
        page: int = 0,
        size: int = 20,
    ) -> tuple[list[AccountsReceivable], int]:
        stmt = select(AccountsReceivable).where(AccountsReceivable.is_deleted == False)
        if status:
            stmt = stmt.where(AccountsReceivable.status == status)
        if customer_id:
            stmt = stmt.where(AccountsReceivable.customer_id == customer_id)
        if business_no:
            stmt = stmt.where(AccountsReceivable.business_no == business_no)
        stmt = stmt.order_by(AccountsReceivable.created_at.desc())
        return await self.paginate(stmt, page=page, size=size)


class APRepository(BaseRepository[AccountsPayable]):
    def __init__(self, db: AsyncSession):
        super().__init__(AccountsPayable, db)

    async def get_by_ap_no(self, ap_no: str) -> Optional[AccountsPayable]:
        return await self.get_one(ap_no=ap_no)

    async def get_by_business_no(self, business_no: str) -> list[AccountsPayable]:
        return await self.get_all(business_no=business_no, limit=200)

    async def search(
        self,
        status: Optional[str] = None,
        supplier_id: Optional[int] = None,
        business_no: Optional[str] = None,
        page: int = 0,
        size: int = 20,
    ) -> tuple[list[AccountsPayable], int]:
        stmt = select(AccountsPayable).where(AccountsPayable.is_deleted == False)
        if status:
            stmt = stmt.where(AccountsPayable.status == status)
        if supplier_id:
            stmt = stmt.where(AccountsPayable.supplier_id == supplier_id)
        if business_no:
            stmt = stmt.where(AccountsPayable.business_no == business_no)
        stmt = stmt.order_by(AccountsPayable.created_at.desc())
        return await self.paginate(stmt, page=page, size=size)


class ForexRepository(BaseRepository[ForeignExchange]):
    def __init__(self, db: AsyncSession):
        super().__init__(ForeignExchange, db)

    async def get_by_business_no(self, business_no: str) -> list[ForeignExchange]:
        return await self.get_all(business_no=business_no, limit=50)


class InvoiceRepository(BaseRepository[InvoiceRecord]):
    def __init__(self, db: AsyncSession):
        super().__init__(InvoiceRecord, db)

    async def get_by_invoice_no(self, invoice_no: str) -> Optional[InvoiceRecord]:
        return await self.get_one(invoice_no=invoice_no)
