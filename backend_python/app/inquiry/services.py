# =============================================================================
# Chuanliang Supply Chain System — Inquiry Domain Services
# =============================================================================

import logging
from datetime import date, datetime
from typing import Optional

from sqlalchemy.ext.asyncio import AsyncSession

from app.shared.exceptions import NotFoundException, InvalidStateTransitionException
from app.inquiry.models import (
    InquiryOrder,
    InquiryDetail,
    Quotation,
    QuotationItem,
    SalesContract,
)
from app.inquiry.repositories import (
    InquiryRepository,
    InquiryDetailRepository,
    QuotationRepository,
    ContractRepository,
)
from app.inquiry.schemas import (
    InquiryCreateRequest,
    InquiryReplyRequest,
    InquiryResponse,
    QuotationCreateRequest,
    QuotationResponse,
    ContractCreateRequest,
    ContractStatusUpdateRequest,
    ContractResponse,
)

logger = logging.getLogger(__name__)


# =====================================================================
# Inquiry Service
# =====================================================================


class InquiryService:
    def __init__(self, db: AsyncSession):
        self.db = db
        self.repo = InquiryRepository(db)
        self.detail_repo = InquiryDetailRepository(db)

    @staticmethod
    def _generate_no(prefix: str) -> str:
        import random
        now = datetime.now()
        seq = str(random.randint(0, 999999)).zfill(6)
        return f"{prefix}{now.strftime('%Y%m%d')}{seq}"

    async def create(self, request: InquiryCreateRequest) -> InquiryResponse:
        inquiry_no = self._generate_no("IN")
        inquiry = await self.repo.create(
            inquiry_no=inquiry_no,
            customer_id=request.customer_id,
            inquiry_type=request.inquiry_type,
            hs_code=request.hs_code,
            product_name=request.product_name,
            product_name_en=request.product_name_en,
            origin_country=request.origin_country,
            destination_country=request.destination_country,
            volume=request.volume,
            weight=request.weight,
            quantity=request.quantity,
            package_count=request.package_count,
            transport_mode=request.transport_mode,
            port_of_loading=request.port_of_loading,
            port_of_discharge=request.port_of_discharge,
            sales_id=request.sales_id,
            remark=request.remark,
        )
        logger.info("Inquiry created", extra={"inquiry_no": inquiry_no})
        return InquiryResponse.model_validate(inquiry)

    async def list_inquiries(
        self,
        keyword: str | None = None,
        status: str | None = None,
        customer_id: int | None = None,
        page: int = 0,
        size: int = 20,
    ) -> tuple[list[InquiryResponse], int]:
        inquiries, total = await self.repo.search(
            keyword=keyword, status=status, customer_id=customer_id, page=page, size=size,
        )
        return [InquiryResponse.model_validate(i) for i in inquiries], total

    async def get_by_inquiry_no(self, inquiry_no: str) -> InquiryResponse:
        inquiry = await self.repo.get_by_inquiry_no(inquiry_no)
        if not inquiry:
            raise NotFoundException("询价单", inquiry_no)
        return InquiryResponse.model_validate(inquiry)

    async def reply(self, inquiry_no: str, request: InquiryReplyRequest) -> dict:
        inquiry = await self.repo.get_by_inquiry_no(inquiry_no)
        if not inquiry:
            raise NotFoundException("询价单", inquiry_no)

        detail = await self.detail_repo.create(
            inquiry_id=inquiry.id,
            segment_type=request.segment_type,
            origin=request.origin,
            destination=request.destination,
            volume=request.volume,
            weight=request.weight,
            transport_mode=request.transport_mode,
            price_amount=request.price_amount,
            currency=request.currency,
            supplier_id=request.supplier_id,
            quote_content=request.quote_content,
        )

        # Update status to QUOTING
        if inquiry.status == "PENDING":
            await self.repo.update(inquiry, status="QUOTING")

        logger.info("Inquiry replied", extra={"inquiry_no": inquiry_no, "detail_id": detail.id})
        return {"detail_id": detail.id, "inquiry_no": inquiry_no}

    async def convert_to_quotation(self, inquiry_no: str) -> dict:
        inquiry = await self.repo.get_by_inquiry_no(inquiry_no)
        if not inquiry:
            raise NotFoundException("询价单", inquiry_no)

        # Sum all detail prices
        details = await self.detail_repo.get_by_inquiry_id(inquiry.id)
        total = sum((d.price_amount or 0 for d in details), start=0)

        await self.repo.update(inquiry, status="QUOTED")
        logger.info("Inquiry converted to quotation", extra={"inquiry_no": inquiry_no})
        return {"inquiry_no": inquiry_no, "total_amount": float(total), "detail_count": len(details)}


# =====================================================================
# Quotation Service
# =====================================================================


class QuotationService:
    def __init__(self, db: AsyncSession):
        self.db = db
        self.repo = QuotationRepository(db)

    async def create(self, request: QuotationCreateRequest) -> QuotationResponse:
        quotation_no = InquiryService._generate_no("QT")
        quotation = await self.repo.create(
            quotation_no=quotation_no,
            customer_id=request.customer_id,
            inquiry_ids=request.inquiry_ids,
            total_amount=request.total_amount,
            currency=request.currency,
            valid_until=request.valid_until,
            sales_id=request.sales_id,
            content=request.content,
        )
        logger.info("Quotation created", extra={"quotation_no": quotation_no})
        return QuotationResponse.model_validate(quotation)

    async def list_quotations(
        self,
        customer_id: int | None = None,
        status: str | None = None,
        page: int = 0,
        size: int = 20,
    ) -> tuple[list[QuotationResponse], int]:
        quotations, total = await self.repo.search(
            customer_id=customer_id, status=status, page=page, size=size,
        )
        return [QuotationResponse.model_validate(q) for q in quotations], total

    async def get_by_quotation_no(self, quotation_no: str) -> QuotationResponse:
        quotation = await self.repo.get_by_quotation_no(quotation_no)
        if not quotation:
            raise NotFoundException("报价单", quotation_no)
        return QuotationResponse.model_validate(quotation)

    async def convert_to_contract(self, quotation_no: str) -> ContractResponse:
        quotation = await self.repo.get_by_quotation_no(quotation_no)
        if not quotation:
            raise NotFoundException("报价单", quotation_no)

        contract_no = InquiryService._generate_no("SC")
        contract_repo = ContractRepository(self.db)
        contract = await contract_repo.create(
            contract_no=contract_no,
            quotation_id=quotation.id,
            customer_id=quotation.customer_id,
            contract_amount=quotation.total_amount,
            currency=quotation.currency,
            status="DRAFT",
        )

        await self.repo.update(quotation, status="CONVERTED")
        logger.info("Quotation converted to contract", extra={"quotation_no": quotation_no, "contract_no": contract_no})
        return ContractResponse.model_validate(contract)


# =====================================================================
# Contract Service
# =====================================================================


class ContractService:
    def __init__(self, db: AsyncSession):
        self.db = db
        self.repo = ContractRepository(db)

    VALID_STATUSES = ["DRAFT", "PENDING_SIGN", "SIGNED", "EXECUTING", "COMPLETED", "TERMINATED"]

    CONTRACT_TRANSITIONS: dict[str, list[str]] = {
        "DRAFT": ["PENDING_SIGN", "CANCELLED"],
        "PENDING_SIGN": ["SIGNED", "DRAFT", "CANCELLED"],
        "SIGNED": ["EXECUTING", "CANCELLED"],
        "EXECUTING": ["COMPLETED", "CANCELLED"],
        "COMPLETED": [],
        "TERMINATED": [],
        "CANCELLED": [],
    }

    async def create(self, request: ContractCreateRequest) -> ContractResponse:
        contract_no = InquiryService._generate_no("SC")
        contract = await self.repo.create(
            contract_no=contract_no,
            quotation_id=request.quotation_id,
            customer_id=request.customer_id,
            contract_amount=request.contract_amount,
            currency=request.currency,
            effective_date=request.effective_date,
            expiry_date=request.expiry_date,
            business_scope=request.business_scope,
        )
        return ContractResponse.model_validate(contract)

    async def list_contracts(
        self,
        customer_id: int | None = None,
        status: str | None = None,
        page: int = 0,
        size: int = 20,
    ) -> tuple[list[ContractResponse], int]:
        contracts, total = await self.repo.search(
            customer_id=customer_id, status=status, page=page, size=size,
        )
        return [ContractResponse.model_validate(c) for c in contracts], total

    async def get_by_contract_no(self, contract_no: str) -> ContractResponse:
        contract = await self.repo.get_by_contract_no(contract_no)
        if not contract:
            raise NotFoundException("合同", contract_no)
        return ContractResponse.model_validate(contract)

    async def update_status(self, contract_no: str, request: ContractStatusUpdateRequest) -> ContractResponse:
        if request.status not in self.VALID_STATUSES:
            raise InvalidStateTransitionException("当前", request.status)

        contract = await self.repo.get_by_contract_no(contract_no)
        if not contract:
            raise NotFoundException("合同", contract_no)

        # Validate state transition
        current = contract.status
        if current not in self.CONTRACT_TRANSITIONS:
            raise InvalidStateTransitionException(current, request.status)
        allowed = self.CONTRACT_TRANSITIONS[current]
        if request.status not in allowed:
            raise InvalidStateTransitionException(current, request.status)

        contract = await self.repo.update(contract, status=request.status)
        logger.info("Contract status updated", extra={"contract_no": contract_no, "status": request.status})
        return ContractResponse.model_validate(contract)
