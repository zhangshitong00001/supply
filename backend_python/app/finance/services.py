# =============================================================================
# Chuanliang Supply Chain System — Finance Domain Services
# =============================================================================

import logging
from decimal import Decimal
from datetime import date, datetime
from typing import Optional

from sqlalchemy.ext.asyncio import AsyncSession

from app.shared.exceptions import NotFoundException, BusinessLogicException
from app.finance.models import (
    AccountsReceivable,
    AccountsPayable,
    ForeignExchange,
    InvoiceRecord,
)
from app.finance.repositories import (
    ARRepository,
    APRepository,
    ForexRepository,
    InvoiceRepository,
)
from app.finance.state_machine import validate_ar_transition, validate_ap_transition
from app.finance.schemas import (
    ARCreateRequest,
    ARStatusUpdateRequest,
    APStatusUpdateRequest,
    ARResponse,
    APCreateRequest,
    APResponse,
    SettlementResponse,
    ForeignExchangeCreateRequest,
    ForeignExchangeResponse,
    InvoiceGenerateRequest,
    InvoiceResponse,
)

logger = logging.getLogger(__name__)


def _generate_finance_no(prefix: str) -> str:
    import random
    now = datetime.now()
    seq = str(random.randint(0, 999999)).zfill(6)
    return f"{prefix}{now.strftime('%Y%m%d')}{seq}"


# =====================================================================
# Finance Service (AR + AP + Settlement + Forex + Invoices)
# =====================================================================


class FinanceService:
    def __init__(self, db: AsyncSession):
        self.db = db
        self.ar_repo = ARRepository(db)
        self.ap_repo = APRepository(db)
        self.forex_repo = ForexRepository(db)
        self.invoice_repo = InvoiceRepository(db)

    # ---- Accounts Receivable ----

    async def create_ar(self, request: ARCreateRequest) -> ARResponse:
        ar_no = _generate_finance_no("AR")
        ar = await self.ar_repo.create(ar_no=ar_no, **request.model_dump())
        self._check_price_warning(ar.amount, ar.contract_price, ar.quotation_price, "AR", ar_no)
        logger.info("AR created", extra={"ar_no": ar_no})
        return ARResponse.model_validate(ar)

    async def list_ar(
        self,
        status: str | None = None,
        customer_id: int | None = None,
        business_no: str | None = None,
        page: int = 0,
        size: int = 20,
    ) -> tuple[list[ARResponse], int]:
        ars, total = await self.ar_repo.search(
            status=status, customer_id=customer_id, business_no=business_no, page=page, size=size,
        )
        return [ARResponse.model_validate(a) for a in ars], total

    async def update_ar_status(self, ar_id: int, request: ARStatusUpdateRequest) -> ARResponse:
        ar = await self.ar_repo.get_by_id(ar_id)
        if not ar:
            raise NotFoundException("应收账", ar_id)
        validate_ar_transition(ar.status, request.status)
        ar = await self.ar_repo.update(ar, status=request.status)
        logger.info("AR status updated", extra={"ar_id": ar_id, "status": request.status})
        return ARResponse.model_validate(ar)

    # ---- Accounts Payable ----

    async def create_ap(self, request: APCreateRequest) -> APResponse:
        ap_no = _generate_finance_no("AP")
        ap = await self.ap_repo.create(ap_no=ap_no, **request.model_dump())
        self._check_price_warning(ap.amount, ap.contract_price, None, "AP", ap_no)
        logger.info("AP created", extra={"ap_no": ap_no})
        return APResponse.model_validate(ap)

    async def list_ap(
        self,
        status: str | None = None,
        supplier_id: int | None = None,
        business_no: str | None = None,
        page: int = 0,
        size: int = 20,
    ) -> tuple[list[APResponse], int]:
        aps, total = await self.ap_repo.search(
            status=status, supplier_id=supplier_id, business_no=business_no, page=page, size=size,
        )
        return [APResponse.model_validate(a) for a in aps], total

    async def update_ap_status(self, ap_id: int, request: APStatusUpdateRequest) -> APResponse:
        ap = await self.ap_repo.get_by_id(ap_id)
        if not ap:
            raise NotFoundException("应付账", ap_id)
        validate_ap_transition(ap.status, request.status)
        ap = await self.ap_repo.update(ap, status=request.status)
        return APResponse.model_validate(ap)

    # ---- One-Key Copy: AP → AR ----

    async def copy_ap_to_ar(self, ap_id: int) -> ARResponse:
        ap = await self.ap_repo.get_by_id(ap_id)
        if not ap:
            raise NotFoundException("应付账", ap_id)

        # Create AR from AP data
        ar_no = _generate_finance_no("AR")
        ar = await self.ar_repo.create(
            ar_no=ar_no,
            business_no=ap.business_no,
            customer_id=0,  # caller must link to actual customer
            fee_type=ap.fee_type,
            fee_description=ap.fee_description,
            amount=ap.amount,
            currency=ap.currency,
            contract_price=ap.contract_price,
            is_collection_copy=True,
            source_ap_id=ap.id,
        )
        logger.info("AP copied to AR", extra={"ap_id": ap_id, "ar_no": ar_no})
        return ARResponse.model_validate(ar)

    # ---- Settlement ----

    async def get_settlement(self, business_no: str) -> SettlementResponse:
        ars = await self.ar_repo.get_by_business_no(business_no)
        aps = await self.ap_repo.get_by_business_no(business_no)

        total_ar = sum((a.amount for a in ars), Decimal("0"))
        total_ap = sum((a.amount for a in aps), Decimal("0"))
        balance = total_ar - total_ap

        return SettlementResponse(
            business_no=business_no,
            receivables=[ARResponse.model_validate(a) for a in ars],
            payables=[APResponse.model_validate(a) for a in aps],
            total_receivable=total_ar,
            total_payable=total_ap,
            balance=balance,
            receivable_count=len(ars),
            payable_count=len(aps),
        )

    # ---- Price Warnings ----

    async def get_price_warnings(self) -> list[dict]:
        """Return all records where actual price deviates significantly from contract/quotation."""
        warnings = []
        ars, _ = await self.ar_repo.search()
        for ar in ars:
            if ar.contract_price and ar.amount < ar.contract_price * Decimal("0.99"):
                warnings.append({
                    "type": "AR", "ar_no": ar.ar_no, "amount": float(ar.amount),
                    "contract_price": float(ar.contract_price),
                    "deviation_pct": round(float((ar.contract_price - ar.amount) / ar.contract_price * 100), 2),
                })
        return warnings

    # ---- Foreign Exchange ----

    async def create_forex(self, request: ForeignExchangeCreateRequest) -> ForeignExchangeResponse:
        cny = None
        if request.foreign_amount and request.exchange_rate:
            cny = request.foreign_amount * request.exchange_rate

        forex = await self.forex_repo.create(
            cny_amount=cny,
            **request.model_dump(exclude={"cny_amount"}),
        )
        return ForeignExchangeResponse.model_validate(forex)

    async def list_forex(self, business_no: str) -> list[ForeignExchangeResponse]:
        records = await self.forex_repo.get_by_business_no(business_no)
        return [ForeignExchangeResponse.model_validate(r) for r in records]

    # ---- Invoices ----

    async def generate_invoices(self, request: InvoiceGenerateRequest) -> list[InvoiceResponse]:
        invoices = []
        now = datetime.now()

        if request.ar_ids:
            for ar_id in request.ar_ids:
                ar = await self.ar_repo.get_by_id(ar_id)
                if ar:
                    invoice_no = _generate_finance_no("INV")
                    inv = await self.invoice_repo.create(
                        invoice_no=invoice_no,
                        invoice_type="SALES_INVOICE",
                        business_no=ar.business_no,
                        customer_id=ar.customer_id,
                        invoice_amount=ar.amount,
                        currency=ar.currency,
                        invoice_date=now.date(),
                    )
                    await self.ar_repo.update(ar, invoice_no=invoice_no, invoiced_at=now, status="INVOICED")
                    invoices.append(InvoiceResponse.model_validate(inv))

        if request.ap_ids:
            for ap_id in request.ap_ids:
                ap = await self.ap_repo.get_by_id(ap_id)
                if ap:
                    invoice_no = _generate_finance_no("INV")
                    inv = await self.invoice_repo.create(
                        invoice_no=invoice_no,
                        invoice_type="PURCHASE_INVOICE",
                        business_no=ap.business_no,
                        supplier_id=ap.supplier_id,
                        invoice_amount=ap.amount,
                        currency=ap.currency,
                        invoice_date=now.date(),
                    )
                    await self.ap_repo.update(ap, invoice_no=invoice_no, invoiced_at=now, status="INVOICED")
                    invoices.append(InvoiceResponse.model_validate(inv))

        return invoices

    async def list_invoices(
        self,
        invoice_type: str | None = None,
        page: int = 0,
        size: int = 20,
    ) -> tuple[list[InvoiceResponse], int]:
        from sqlalchemy import select
        stmt = select(InvoiceRecord).where(InvoiceRecord.is_deleted == False)
        if invoice_type:
            stmt = stmt.where(InvoiceRecord.invoice_type == invoice_type)
        stmt = stmt.order_by(InvoiceRecord.created_at.desc())
        invs, total = await self.invoice_repo.paginate(stmt, page=page, size=size)
        return [InvoiceResponse.model_validate(i) for i in invs], total

    # ---- Helper ----

    @staticmethod
    def _check_price_warning(
        amount: Decimal,
        contract_price: Decimal | None,
        quotation_price: Decimal | None,
        entity_type: str,
        entity_no: str,
    ) -> None:
        if contract_price and amount < contract_price * Decimal("0.99"):
            logger.warning(
                f"Price warning: {entity_type} {entity_no} amount {amount} < contract {contract_price}"
            )
        if quotation_price and amount < quotation_price * Decimal("0.99"):
            logger.warning(
                f"Price warning: {entity_type} {entity_no} amount {amount} < quotation {quotation_price}"
            )
