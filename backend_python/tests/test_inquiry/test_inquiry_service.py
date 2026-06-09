# =============================================================================
# Chuanliang Supply Chain System — Inquiry & Contract Service Tests
# =============================================================================

import pytest
from unittest.mock import AsyncMock, MagicMock, patch
from decimal import Decimal

from app.inquiry.services import InquiryService, QuotationService, ContractService
from app.inquiry.schemas import (
    InquiryCreateRequest,
    InquiryReplyRequest,
    QuotationCreateRequest,
    ContractCreateRequest,
    ContractStatusUpdateRequest,
    ContractResponse,
)
from app.shared.exceptions import NotFoundException, InvalidStateTransitionException


@pytest.fixture
def mock_db():
    return AsyncMock()


def make_mock_inquiry(inq_id=1):
    i = MagicMock()
    i.id = inq_id
    i.inquiry_no = "IN001"
    i.customer_id = 1
    i.inquiry_type = "IMPORT"
    i.hs_code = "1234567890"
    i.product_name = "测试产品"
    i.product_name_en = "Test Product"
    i.origin_country = "US"
    i.destination_country = "CN"
    i.volume = Decimal("10.000")
    i.weight = Decimal("1000.000")
    i.quantity = 100
    i.package_count = 10
    i.transport_mode = "SEA"
    i.port_of_loading = "LOS ANGELES"
    i.port_of_discharge = "SHANGHAI"
    i.status = "PENDING"
    i.sales_id = 1
    i.remark = None
    i.created_at = None
    return i


def make_mock_contract(ctr_id=1, status="DRAFT"):
    c = MagicMock()
    c.id = ctr_id
    c.contract_no = "SC001"
    c.quotation_id = 1
    c.customer_id = 1
    c.contract_amount = Decimal("10000.00")
    c.currency = "CNY"
    c.sign_date = None
    c.effective_date = None
    c.expiry_date = None
    c.status = status
    c.created_at = None
    return c


class TestInquiryService:
    @pytest.mark.asyncio
    async def test_create_inquiry(self, mock_db):
        service = InquiryService(mock_db)
        service.repo = AsyncMock()
        service.detail_repo = AsyncMock()

        mock_inquiry = make_mock_inquiry()
        service.repo.create.return_value = mock_inquiry

        request = InquiryCreateRequest(customer_id=1, inquiry_type="IMPORT")
        result = await service.create(request)

        assert result.inquiry_no == "IN001"
        assert result.customer_id == 1

    @pytest.mark.asyncio
    async def test_get_inquiry_not_found(self, mock_db):
        service = InquiryService(mock_db)
        service.repo = AsyncMock()
        service.repo.get_by_inquiry_no.return_value = None

        with pytest.raises(NotFoundException):
            await service.get_by_inquiry_no("NONEXISTENT")


class TestContractService:
    @pytest.mark.asyncio
    async def test_create_contract(self, mock_db):
        service = ContractService(mock_db)
        service.repo = AsyncMock()

        mock_contract = make_mock_contract()
        service.repo.create.return_value = mock_contract

        request = ContractCreateRequest(customer_id=1)
        result = await service.create(request)

        assert isinstance(result, ContractResponse)
        assert result.contract_no == "SC001"

    @pytest.mark.asyncio
    async def test_get_contract_not_found(self, mock_db):
        service = ContractService(mock_db)
        service.repo = AsyncMock()
        service.repo.get_by_contract_no.return_value = None

        with pytest.raises(NotFoundException):
            await service.get_by_contract_no("NONEXISTENT")

    @pytest.mark.asyncio
    async def test_update_status_valid_transition(self, mock_db):
        service = ContractService(mock_db)
        service.repo = AsyncMock()

        mock_contract = make_mock_contract(status="DRAFT")
        service.repo.get_by_contract_no.return_value = mock_contract
        # After update, return updated contract
        updated = make_mock_contract(status="PENDING_SIGN")
        service.repo.update = AsyncMock(return_value=updated)

        request = ContractStatusUpdateRequest(status="PENDING_SIGN")
        result = await service.update_status("SC001", request)

        assert result.status == "PENDING_SIGN"

    @pytest.mark.asyncio
    async def test_update_status_invalid_transition(self, mock_db):
        service = ContractService(mock_db)
        service.repo = AsyncMock()

        mock_contract = make_mock_contract(status="DRAFT")
        service.repo.get_by_contract_no.return_value = mock_contract

        # DRAFT -> EXECUTING is not allowed (must go through PENDING_SIGN and SIGNED)
        request = ContractStatusUpdateRequest(status="EXECUTING")
        with pytest.raises(InvalidStateTransitionException):
            await service.update_status("SC001", request)

    @pytest.mark.asyncio
    async def test_update_status_completed_terminal(self, mock_db):
        """COMPLETED is terminal - no further transitions allowed."""
        service = ContractService(mock_db)
        service.repo = AsyncMock()

        mock_contract = make_mock_contract(status="COMPLETED")
        service.repo.get_by_contract_no.return_value = mock_contract

        request = ContractStatusUpdateRequest(status="DRAFT")
        with pytest.raises(InvalidStateTransitionException):
            await service.update_status("SC001", request)

    @pytest.mark.asyncio
    async def test_update_status_invalid_target(self, mock_db):
        """Target status not in VALID_STATUSES."""
        service = ContractService(mock_db)
        service.repo = AsyncMock()

        request = ContractStatusUpdateRequest(status="INVALID_STATUS")
        with pytest.raises(InvalidStateTransitionException):
            await service.update_status("SC001", request)
