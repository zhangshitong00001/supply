# =============================================================================
# Chuanliang Supply Chain System — Customer Domain Repositories
# =============================================================================

from typing import Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func, or_, and_

from app.shared.base_repository import BaseRepository
from app.customer.models import (
    CustomerInfo,
    CustomerFinance,
    CustomerSpecialRequirement,
    DeliveryAddress,
    CustomsInfo,
    SupplierInfo,
    SupplierPrice,
)


class CustomerRepository(BaseRepository[CustomerInfo]):
    def __init__(self, db: AsyncSession):
        super().__init__(CustomerInfo, db)

    async def get_by_customer_no(self, customer_no: str) -> Optional[CustomerInfo]:
        return await self.get_one(customer_no=customer_no)

    async def search(
        self,
        keyword: Optional[str] = None,
        level: Optional[str] = None,
        is_active: Optional[bool] = None,
        page: int = 0,
        size: int = 20,
    ) -> tuple[list[CustomerInfo], int]:
        stmt = select(CustomerInfo).where(CustomerInfo.is_deleted == False)

        if keyword:
            stmt = stmt.where(
                or_(
                    CustomerInfo.name_cn.ilike(f"%{keyword}%"),
                    CustomerInfo.name_en.ilike(f"%{keyword}%"),
                    CustomerInfo.customer_no.ilike(f"%{keyword}%"),
                    CustomerInfo.credit_code.ilike(f"%{keyword}%"),
                )
            )
        if level:
            stmt = stmt.where(CustomerInfo.customer_level == level)
        if is_active is not None:
            stmt = stmt.where(CustomerInfo.is_active == is_active)

        stmt = stmt.order_by(CustomerInfo.created_at.desc())
        return await self.paginate(stmt, page=page, size=size)


class CustomerFinanceRepository(BaseRepository[CustomerFinance]):
    def __init__(self, db: AsyncSession):
        super().__init__(CustomerFinance, db)

    async def get_by_customer_id(self, customer_id: int) -> Optional[CustomerFinance]:
        return await self.get_one(customer_id=customer_id, is_deleted=False)


class DeliveryAddressRepository(BaseRepository[DeliveryAddress]):
    def __init__(self, db: AsyncSession):
        super().__init__(DeliveryAddress, db)

    async def get_by_customer_id(self, customer_id: int) -> list[DeliveryAddress]:
        return await self.get_all(customer_id=customer_id, is_deleted=False, order_by=DeliveryAddress.created_at.desc())

    async def clear_default(self, customer_id: int) -> None:
        """Remove default flag from all addresses of a customer."""
        from sqlalchemy import update
        stmt = (
            update(DeliveryAddress)
            .where(DeliveryAddress.customer_id == customer_id, DeliveryAddress.is_deleted == False)
            .values(is_default=False)
        )
        await self.db.execute(stmt)


class SpecialRequirementRepository(BaseRepository[CustomerSpecialRequirement]):
    def __init__(self, db: AsyncSession):
        super().__init__(CustomerSpecialRequirement, db)

    async def get_by_customer_id(self, customer_id: int) -> list[CustomerSpecialRequirement]:
        return await self.get_all(customer_id=customer_id, is_deleted=False)


class CustomsInfoRepository(BaseRepository[CustomsInfo]):
    def __init__(self, db: AsyncSession):
        super().__init__(CustomsInfo, db)

    async def get_by_hs_code(self, hs_code: str) -> Optional[CustomsInfo]:
        return await self.get_one(hs_code=hs_code)

    async def search(
        self,
        keyword: Optional[str] = None,
        origin_country: Optional[str] = None,
        page: int = 0,
        size: int = 20,
    ) -> tuple[list[CustomsInfo], int]:
        stmt = select(CustomsInfo).where(CustomsInfo.is_active == True)

        if keyword:
            stmt = stmt.where(
                or_(
                    CustomsInfo.hs_code.ilike(f"%{keyword}%"),
                    CustomsInfo.product_name_cn.ilike(f"%{keyword}%"),
                    CustomsInfo.product_name_en.ilike(f"%{keyword}%"),
                )
            )
        if origin_country:
            stmt = stmt.where(CustomsInfo.origin_country == origin_country)

        stmt = stmt.order_by(CustomsInfo.hs_code)
        return await self.paginate(stmt, page=page, size=size)


class SupplierRepository(BaseRepository[SupplierInfo]):
    def __init__(self, db: AsyncSession):
        super().__init__(SupplierInfo, db)

    async def get_by_supplier_no(self, supplier_no: str) -> Optional[SupplierInfo]:
        return await self.get_one(supplier_no=supplier_no)

    async def search(
        self,
        keyword: Optional[str] = None,
        supplier_type: Optional[str] = None,
        is_active: Optional[bool] = None,
        page: int = 0,
        size: int = 20,
    ) -> tuple[list[SupplierInfo], int]:
        stmt = select(SupplierInfo).where(SupplierInfo.is_deleted == False)

        if keyword:
            stmt = stmt.where(
                or_(
                    SupplierInfo.name_cn.ilike(f"%{keyword}%"),
                    SupplierInfo.name_en.ilike(f"%{keyword}%"),
                    SupplierInfo.supplier_no.ilike(f"%{keyword}%"),
                    SupplierInfo.contact_person.ilike(f"%{keyword}%"),
                )
            )
        if supplier_type:
            stmt = stmt.where(SupplierInfo.supplier_type == supplier_type)
        if is_active is not None:
            stmt = stmt.where(SupplierInfo.is_active == is_active)

        stmt = stmt.order_by(SupplierInfo.created_at.desc())
        return await self.paginate(stmt, page=page, size=size)


class SupplierPriceRepository(BaseRepository[SupplierPrice]):
    def __init__(self, db: AsyncSession):
        super().__init__(SupplierPrice, db)

    async def get_by_supplier_id(self, supplier_id: int) -> list[SupplierPrice]:
        return await self.get_all(supplier_id=supplier_id, is_deleted=False)
