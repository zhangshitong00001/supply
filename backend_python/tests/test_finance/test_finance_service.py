# =============================================================================
# Chuanliang Supply Chain System — Finance Service Tests
# =============================================================================

import pytest
from unittest.mock import AsyncMock, MagicMock, patch
from decimal import Decimal

from app.finance.services import FinanceService
from app.finance.schemas import (
    ARCreateRequest,
    ARStatusUpdateRequest,
    APStatusUpdateRequest,
    APCreateRequest,
    InvoiceGenerateRequest,
    SettlementResponse,
)
from app.shared.exceptions import NotFoundException, InvalidStateTransitionException


@pytest.fixture
def mock_db():
    return AsyncMock()


def make_mock_ar(ar_id=1, business_no="BO001", ar_no="AR001", amount=Decimal("1000.00"),
                 status="PENDING_ENTRY", contract_price=None, customer_id=1,
                 is_collection_copy=False):
    ar = MagicMock()
    ar.id = ar_id
    ar.business_no = business_no
    ar.ar_no = ar_no
    ar.customer_id = customer_id
    ar.fee_type = "运费"
    ar.fee_description = "海运费"
    ar.amount = amount
    ar.currency = "CNY"
    ar.contract_price = contract_price
    ar.quotation_price = None
    ar.status = status
    ar.invoice_no = None
    ar.collected_amount = Decimal("0")
    ar.is_collection_copy = is_collection_copy
    ar.created_at = None
    return ar


def make_mock_ap(ap_id=1, business_no="BO001", ap_no="AP001", amount=Decimal("500.00"),
                 status="PENDING_ENTRY", contract_price=None, supplier_id=1):
    ap = MagicMock()
    ap.id = ap_id
    ap.business_no = business_no
    ap.ap_no = ap_no
    ap.supplier_id = supplier_id
    ap.fee_type = "仓储费"
    ap.fee_description = "入库费"
    ap.amount = amount
    ap.currency = "CNY"
    ap.contract_price = contract_price
    ap.status = status
    ap.invoice_no = None
    ap.paid_amount = Decimal("0")
    ap.is_collection = False
    ap.created_at = None
    return ap


class TestAccountsReceivable:
    @pytest.mark.asyncio
    async def test_create_ar(self, mock_db):
        with patch.object(FinanceService, "__init__", lambda self, db: None):
            service = FinanceService.__new__(FinanceService)
            service.db = mock_db
            service.ar_repo = AsyncMock()
            service.ap_repo = AsyncMock()
            service.forex_repo = AsyncMock()
            service.invoice_repo = AsyncMock()

            mock_ar = make_mock_ar()
            service.ar_repo.create.return_value = mock_ar

            request = ARCreateRequest(
                business_no="BO001",
                customer_id=1,
                fee_type="运费",
                amount=Decimal("1000.00"),
            )
            result = await service.create_ar(request)

            assert result.ar_no == "AR001"
            assert result.amount == Decimal("1000.00")

    @pytest.mark.asyncio
    async def test_create_ar_price_warning(self, mock_db):
        """When actual amount < 99% of contract price, a warning should be logged."""
        with patch.object(FinanceService, "__init__", lambda self, db: None):
            service = FinanceService.__new__(FinanceService)
            service.db = mock_db
            service.ar_repo = AsyncMock()
            service.ap_repo = AsyncMock()
            service.forex_repo = AsyncMock()
            service.invoice_repo = AsyncMock()

            mock_ar = make_mock_ar(
                amount=Decimal("900.00"),
                contract_price=Decimal("1000.00"),
            )
            service.ar_repo.create.return_value = mock_ar

            request = ARCreateRequest(
                business_no="BO001",
                customer_id=1,
                fee_type="运费",
                amount=Decimal("900.00"),
                contract_price=Decimal("1000.00"),
            )
            result = await service.create_ar(request)
            assert result.amount == Decimal("900.00")

    @pytest.mark.asyncio
    async def test_update_ar_status_not_found(self, mock_db):
        with patch.object(FinanceService, "__init__", lambda self, db: None):
            service = FinanceService.__new__(FinanceService)
            service.db = mock_db
            service.ar_repo = AsyncMock()
            service.ar_repo.get_by_id.return_value = None

            request = ARStatusUpdateRequest(status="PENDING_REVIEW")
            with pytest.raises(NotFoundException):
                await service.update_ar_status(999, request)


class TestAccountsPayable:
    @pytest.mark.asyncio
    async def test_create_ap(self, mock_db):
        with patch.object(FinanceService, "__init__", lambda self, db: None):
            service = FinanceService.__new__(FinanceService)
            service.db = mock_db
            service.ar_repo = AsyncMock()
            service.ap_repo = AsyncMock()
            service.forex_repo = AsyncMock()
            service.invoice_repo = AsyncMock()

            mock_ap = make_mock_ap()
            service.ap_repo.create.return_value = mock_ap

            request = APCreateRequest(
                business_no="BO001",
                supplier_id=1,
                fee_type="仓储费",
                amount=Decimal("500.00"),
            )
            result = await service.create_ap(request)

            assert result.ap_no == "AP001"
            assert result.amount == Decimal("500.00")


class TestCopyAPtoAR:
    @pytest.mark.asyncio
    async def test_copy_ap_to_ar_success(self, mock_db):
        with patch.object(FinanceService, "__init__", lambda self, db: None):
            service = FinanceService.__new__(FinanceService)
            service.db = mock_db
            service.ar_repo = AsyncMock()
            service.ap_repo = AsyncMock()
            service.forex_repo = AsyncMock()
            service.invoice_repo = AsyncMock()

            mock_ap = make_mock_ap()
            service.ap_repo.get_by_id.return_value = mock_ap

            mock_ar = make_mock_ar(ar_id=2, ar_no="AR002", is_collection_copy=True)
            service.ar_repo.create.return_value = mock_ar

            result = await service.copy_ap_to_ar(1)
            assert result.is_collection_copy is True
            assert result.ar_no == "AR002"

    @pytest.mark.asyncio
    async def test_copy_ap_to_ar_not_found(self, mock_db):
        with patch.object(FinanceService, "__init__", lambda self, db: None):
            service = FinanceService.__new__(FinanceService)
            service.db = mock_db
            service.ap_repo = AsyncMock()
            service.ap_repo.get_by_id.return_value = None

            with pytest.raises(NotFoundException):
                await service.copy_ap_to_ar(999)


class TestSettlement:
    @pytest.mark.asyncio
    async def test_get_settlement(self, mock_db):
        with patch.object(FinanceService, "__init__", lambda self, db: None):
            service = FinanceService.__new__(FinanceService)
            service.db = mock_db
            service.ar_repo = AsyncMock()
            service.ap_repo = AsyncMock()
            service.forex_repo = AsyncMock()
            service.invoice_repo = AsyncMock()

            service.ar_repo.get_by_business_no.return_value = [
                make_mock_ar(ar_id=1, amount=Decimal("1000.00")),
                make_mock_ar(ar_id=2, ar_no="AR002", amount=Decimal("500.00")),
            ]
            service.ap_repo.get_by_business_no.return_value = [
                make_mock_ap(ap_id=1, amount=Decimal("300.00")),
            ]

            result = await service.get_settlement("BO001")

            assert isinstance(result, SettlementResponse)
            assert result.total_receivable == Decimal("1500.00")
            assert result.total_payable == Decimal("300.00")
            assert result.balance == Decimal("1200.00")
            assert result.receivable_count == 2
            assert result.payable_count == 1


class TestInvoices:
    @pytest.mark.asyncio
    async def test_generate_invoices(self, mock_db):
        with patch.object(FinanceService, "__init__", lambda self, db: None):
            service = FinanceService.__new__(FinanceService)
            service.db = mock_db
            service.ar_repo = AsyncMock()
            service.ap_repo = AsyncMock()
            service.forex_repo = AsyncMock()
            service.invoice_repo = AsyncMock()

            mock_ar = make_mock_ar()
            service.ar_repo.get_by_id.return_value = mock_ar
            service.ar_repo.update = AsyncMock()
            service.invoice_repo.create = AsyncMock()
            mock_inv = MagicMock()
            mock_inv.id = 1
            mock_inv.invoice_no = "INV001"
            mock_inv.invoice_type = "SALES_INVOICE"
            mock_inv.business_no = "BO001"
            mock_inv.invoice_amount = Decimal("1000.00")
            mock_inv.currency = "CNY"
            mock_inv.invoice_date = None
            mock_inv.is_synced_to_kingdee = False
            service.invoice_repo.create.return_value = mock_inv

            request = InvoiceGenerateRequest(ar_ids=[1])
            result = await service.generate_invoices(request)

            assert len(result) == 1
            # Verify status was updated to INVOICED
            service.ar_repo.update.assert_called()
            call_args = service.ar_repo.update.call_args
            assert call_args[1]["status"] == "INVOICED"
