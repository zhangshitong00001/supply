# =============================================================================
# Chuanliang Supply Chain System — Customer Domain Services
# =============================================================================

import uuid
import logging
from typing import Optional

from sqlalchemy.ext.asyncio import AsyncSession

from app.shared.exceptions import NotFoundException, DuplicateResourceException
from app.customer.models import (
    CustomerInfo,
    CustomerFinance,
    SupplierInfo,
    CustomsInfo,
)
from app.customer.repositories import (
    CustomerRepository,
    CustomerFinanceRepository,
    DeliveryAddressRepository,
    SpecialRequirementRepository,
    CustomsInfoRepository,
    SupplierRepository,
    SupplierPriceRepository,
)
from app.customer.schemas import (
    CustomerCreateRequest,
    CustomerUpdateRequest,
    CustomerResponse,
    CustomerFinanceResponse,
    DeliveryAddressCreateRequest,
    DeliveryAddressResponse,
    SpecialRequirementCreateRequest,
    SpecialRequirementResponse,
    SupplierCreateRequest,
    SupplierUpdateRequest,
    SupplierResponse,
    SupplierPriceResponse,
    CustomsInfoResponse,
)

logger = logging.getLogger(__name__)


# =====================================================================
# Customer Service
# =====================================================================


class CustomerService:
    def __init__(self, db: AsyncSession):
        self.db = db
        self.repo = CustomerRepository(db)
        self.finance_repo = CustomerFinanceRepository(db)
        self.address_repo = DeliveryAddressRepository(db)
        self.requirement_repo = SpecialRequirementRepository(db)

    async def create(self, request: CustomerCreateRequest) -> CustomerResponse:
        customer_no = "CUS" + uuid.uuid4().hex[:12].upper()

        customer = await self.repo.create(
            customer_no=customer_no,
            name_cn=request.name_cn,
            name_en=request.name_en,
            credit_code=request.credit_code,
            customs_code=request.customs_code,
            contact_person=request.contact_person,
            contact_phone=request.contact_phone,
            contact_email=request.contact_email,
            address=request.address,
            customer_level=request.customer_level,
            business_scope=request.business_scope,
        )

        finance = None
        if request.finance:
            finance_obj = await self.finance_repo.create(
                customer_id=customer.id,
                invoice_title=request.finance.invoice_title,
                tax_no=request.finance.tax_no,
                bank_name=request.finance.bank_name,
                bank_account=request.finance.bank_account,
                credit_limit=request.finance.credit_limit,
                release_permission=request.finance.release_permission,
            )
            finance = CustomerFinanceResponse.model_validate(finance_obj)

        logger.info("Customer created", extra={"customer_no": customer_no})
        resp = CustomerResponse.model_validate(customer)
        resp.finance = finance
        return resp

    async def update(self, customer_id: int, request: CustomerUpdateRequest) -> CustomerResponse:
        customer = await self.repo.get_by_id(customer_id)
        if not customer:
            raise NotFoundException("客户", customer_id)

        # Update customer fields
        customer_fields = [
            "name_cn", "name_en", "credit_code", "customs_code",
            "contact_person", "contact_phone", "contact_email",
            "address", "customer_level", "business_scope", "is_active",
        ]
        update_data = {k: v for k, v in request.model_dump(exclude_unset=True).items() if k in customer_fields}
        customer = await self.repo.update(customer, **update_data)

        # Update finance fields if provided
        finance_fields = ["invoice_title", "tax_no", "bank_name", "bank_account", "credit_limit", "release_permission"]
        finance_data = {k: v for k, v in request.model_dump(exclude_unset=True).items() if k in finance_fields}
        if finance_data:
            finance = await self.finance_repo.get_by_customer_id(customer_id)
            if finance:
                await self.finance_repo.update(finance, **finance_data)
            else:
                await self.finance_repo.create(customer_id=customer_id, **finance_data)

        return CustomerResponse.model_validate(customer)

    async def get_by_customer_no(self, customer_no: str) -> CustomerResponse:
        customer = await self.repo.get_by_customer_no(customer_no)
        if not customer:
            raise NotFoundException("客户", customer_no)

        resp = CustomerResponse.model_validate(customer)
        finance = await self.finance_repo.get_by_customer_id(customer.id)
        if finance:
            resp.finance = CustomerFinanceResponse.model_validate(finance)
        return resp

    async def list_customers(
        self,
        keyword: str | None = None,
        level: str | None = None,
        is_active: bool | None = None,
        page: int = 0,
        size: int = 20,
    ) -> tuple[list[CustomerResponse], int]:
        customers, total = await self.repo.search(
            keyword=keyword, level=level, is_active=is_active, page=page, size=size,
        )
        return [CustomerResponse.model_validate(c) for c in customers], total

    async def soft_delete(self, customer_id: int) -> None:
        customer = await self.repo.get_by_id(customer_id)
        if not customer:
            raise NotFoundException("客户", customer_id)
        await self.repo.soft_delete(customer_id)
        logger.info("Customer soft-deleted", extra={"customer_id": customer_id})

    # ---- Customer Finance ----

    async def get_finance(self, customer_no: str) -> CustomerFinanceResponse:
        customer = await self.repo.get_by_customer_no(customer_no)
        if not customer:
            raise NotFoundException("客户", customer_no)
        finance = await self.finance_repo.get_by_customer_id(customer.id)
        if not finance:
            raise NotFoundException("客户财务信息", customer_no)
        return CustomerFinanceResponse.model_validate(finance)

    # ---- Delivery Addresses ----

    async def get_addresses(self, customer_no: str) -> list[DeliveryAddressResponse]:
        customer = await self.repo.get_by_customer_no(customer_no)
        if not customer:
            raise NotFoundException("客户", customer_no)
        addresses = await self.address_repo.get_by_customer_id(customer.id)
        return [DeliveryAddressResponse.model_validate(a) for a in addresses]

    async def add_address(self, customer_no: str, request: DeliveryAddressCreateRequest) -> DeliveryAddressResponse:
        customer = await self.repo.get_by_customer_no(customer_no)
        if not customer:
            raise NotFoundException("客户", customer_no)

        if request.is_default:
            await self.address_repo.clear_default(customer.id)

        addr = await self.address_repo.create(
            customer_id=customer.id,
            address_name=request.address_name,
            province=request.province,
            city=request.city,
            district=request.district,
            detail_address=request.detail_address,
            contact_person=request.contact_person,
            contact_phone=request.contact_phone,
            is_default=request.is_default,
        )
        return DeliveryAddressResponse.model_validate(addr)

    # ---- Special Requirements ----

    async def get_requirements(self, customer_no: str) -> list[SpecialRequirementResponse]:
        customer = await self.repo.get_by_customer_no(customer_no)
        if not customer:
            raise NotFoundException("客户", customer_no)
        reqs = await self.requirement_repo.get_by_customer_id(customer.id)
        return [SpecialRequirementResponse.model_validate(r) for r in reqs]

    async def add_requirement(self, customer_no: str, request: SpecialRequirementCreateRequest) -> SpecialRequirementResponse:
        customer = await self.repo.get_by_customer_no(customer_no)
        if not customer:
            raise NotFoundException("客户", customer_no)
        req = await self.requirement_repo.create(
            customer_id=customer.id,
            requirement_type=request.requirement_type,
            product_keywords=request.product_keywords,
            content=request.content,
        )
        return SpecialRequirementResponse.model_validate(req)


# =====================================================================
# Supplier Service
# =====================================================================


class SupplierService:
    def __init__(self, db: AsyncSession):
        self.db = db
        self.repo = SupplierRepository(db)
        self.price_repo = SupplierPriceRepository(db)

    async def create(self, request: SupplierCreateRequest) -> SupplierResponse:
        supplier_no = "SUP" + uuid.uuid4().hex[:12].upper()
        supplier = await self.repo.create(
            supplier_no=supplier_no,
            name_cn=request.name_cn,
            name_en=request.name_en,
            supplier_type=request.supplier_type,
            credit_code=request.credit_code,
            contact_person=request.contact_person,
            contact_phone=request.contact_phone,
            contact_email=request.contact_email,
            address=request.address,
            service_scope=request.service_scope,
        )
        logger.info("Supplier created", extra={"supplier_no": supplier_no})
        return SupplierResponse.model_validate(supplier)

    async def update(self, supplier_id: int, request: SupplierUpdateRequest) -> SupplierResponse:
        supplier = await self.repo.get_by_id(supplier_id)
        if not supplier:
            raise NotFoundException("供应商", supplier_id)
        update_data = request.model_dump(exclude_unset=True)
        supplier = await self.repo.update(supplier, **update_data)
        return SupplierResponse.model_validate(supplier)

    async def get_by_supplier_no(self, supplier_no: str) -> SupplierResponse:
        supplier = await self.repo.get_by_supplier_no(supplier_no)
        if not supplier:
            raise NotFoundException("供应商", supplier_no)
        return SupplierResponse.model_validate(supplier)

    async def list_suppliers(
        self,
        keyword: str | None = None,
        supplier_type: str | None = None,
        is_active: bool | None = None,
        page: int = 0,
        size: int = 20,
    ) -> tuple[list[SupplierResponse], int]:
        suppliers, total = await self.repo.search(
            keyword=keyword, supplier_type=supplier_type, is_active=is_active, page=page, size=size,
        )
        return [SupplierResponse.model_validate(s) for s in suppliers], total

    async def soft_delete(self, supplier_id: int) -> None:
        supplier = await self.repo.get_by_id(supplier_id)
        if not supplier:
            raise NotFoundException("供应商", supplier_id)
        await self.repo.soft_delete(supplier_id)

    async def get_prices(self, supplier_no: str) -> list[SupplierPriceResponse]:
        supplier = await self.repo.get_by_supplier_no(supplier_no)
        if not supplier:
            raise NotFoundException("供应商", supplier_no)
        prices = await self.price_repo.get_by_supplier_id(supplier.id)
        return [SupplierPriceResponse.model_validate(p) for p in prices]


# =====================================================================
# Customs Info Service
# =====================================================================


class CustomsInfoService:
    def __init__(self, db: AsyncSession):
        self.db = db
        self.repo = CustomsInfoRepository(db)

    async def search(
        self,
        keyword: str | None = None,
        origin_country: str | None = None,
        page: int = 0,
        size: int = 20,
    ) -> tuple[list[CustomsInfoResponse], int]:
        items, total = await self.repo.search(
            keyword=keyword, origin_country=origin_country, page=page, size=size,
        )
        return [CustomsInfoResponse.model_validate(i) for i in items], total

    async def get_by_hs_code(self, hs_code: str) -> CustomsInfoResponse:
        item = await self.repo.get_by_hs_code(hs_code)
        if not item:
            raise NotFoundException("HS编码", hs_code)
        return CustomsInfoResponse.model_validate(item)
