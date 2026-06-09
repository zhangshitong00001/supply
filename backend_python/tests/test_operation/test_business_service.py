# =============================================================================
# Chuanliang Supply Chain System — Business Order Service Tests
# =============================================================================

import pytest
from unittest.mock import AsyncMock, MagicMock, patch
from decimal import Decimal
from datetime import date, datetime, timezone

from app.operation.services import (
    BusinessOrderService,
    TransportService,
    CustomsService,
    WarehouseService,
    CertificateService,
    AttachmentService,
)
from app.operation.schemas import (
    BusinessOrderCreateRequest,
    BusinessOrderQueryRequest,
    BusinessOrderStatusUpdateRequest,
    InternationalTransportCreateRequest,
    DomesticTransportCreateRequest,
    CustomsDeclarationCreateRequest,
    WarehouseRecordCreateRequest,
    CertificateRecordCreateRequest,
)
from app.shared.exceptions import NotFoundException, InvalidStateTransitionException


@pytest.fixture
def mock_db():
    return AsyncMock()


def make_mock_order(business_no="BO001", status="CREATED"):
    o = MagicMock()
    o.id = 1
    o.business_no = business_no
    o.contract_id = None
    o.customer_id = 1
    o.inquiry_ids = None
    o.quotation_id = None
    o.business_type = "IMPORT"
    o.product_name = "测试产品"
    o.product_name_en = None
    o.hs_code = "1234567890"
    o.quantity = 100
    o.unit = "PCS"
    o.gross_weight = Decimal("1000.000")
    o.net_weight = Decimal("900.000")
    o.volume = Decimal("10.000")
    o.package_count = 10
    o.package_type = "CARTON"
    o.container_type = "40GP"
    o.container_no = None
    o.origin_country = "US"
    o.destination_country = "CN"
    o.port_of_loading = "LOS ANGELES"
    o.port_of_discharge = "SHANGHAI"
    o.is_agent_purchase = False
    o.need_foreign_exchange = False
    o.need_sales_invoice = False
    o.status = status
    o.current_node = "ORDER_CREATED"
    o.operator_id = None
    o.completed_at = None
    o.is_archived = False
    o.remark = None
    o.created_at = datetime.now(timezone.utc)
    o.updated_at = datetime.now(timezone.utc)
    return o


class TestBusinessOrderService:
    @pytest.mark.asyncio
    async def test_create_order(self, mock_db):
        service = BusinessOrderService(mock_db, current_user_id=1, current_user_name="操作员")
        service.repo = AsyncMock()
        service.timeline_repo = AsyncMock()

        mock_order = make_mock_order()
        service.repo.create.return_value = mock_order
        service.timeline_repo.create = AsyncMock()

        request = BusinessOrderCreateRequest(
            customer_id=1,
            business_type="IMPORT",
            product_name="测试产品",
        )
        result = await service.create_order(request)

        assert result.business_no == "BO001"
        assert result.status == "CREATED"
        # Verify timeline entry was created
        service.timeline_repo.create.assert_called_once()

    @pytest.mark.asyncio
    async def test_get_by_business_no_not_found(self, mock_db):
        service = BusinessOrderService(mock_db)
        service.repo = AsyncMock()
        service.repo.get_by_business_no.return_value = None

        with pytest.raises(NotFoundException):
            await service.get_by_business_no("NONEXISTENT")

    @pytest.mark.asyncio
    async def test_update_status_valid(self, mock_db):
        service = BusinessOrderService(mock_db, current_user_id=1, current_user_name="操作员")
        service.repo = AsyncMock()
        service.timeline_repo = AsyncMock()

        mock_order = make_mock_order(status="CREATED")
        service.repo.get_by_business_no.return_value = mock_order
        service.repo.update = AsyncMock(return_value=mock_order)
        service.timeline_repo.create = AsyncMock()

        request = BusinessOrderStatusUpdateRequest(status="IN_PROGRESS", comment="开始处理")
        result = await service.update_status("BO001", request)

        service.timeline_repo.create.assert_called_once()

    @pytest.mark.asyncio
    async def test_update_status_invalid_transition(self, mock_db):
        service = BusinessOrderService(mock_db, current_user_id=1, current_user_name="操作员")
        service.repo = AsyncMock()
        service.repo.get_by_business_no.return_value = make_mock_order(status="CREATED")

        # CREATED -> COMPLETED is not a valid direct transition
        request = BusinessOrderStatusUpdateRequest(status="COMPLETED")
        with pytest.raises(InvalidStateTransitionException):
            await service.update_status("BO001", request)

    @pytest.mark.asyncio
    async def test_update_status_terminal(self, mock_db):
        """CANCELLED is terminal — no transitions allowed."""
        service = BusinessOrderService(mock_db, current_user_id=1, current_user_name="操作员")
        service.repo = AsyncMock()
        service.repo.get_by_business_no.return_value = make_mock_order(status="CANCELLED")

        request = BusinessOrderStatusUpdateRequest(status="CREATED")
        with pytest.raises(InvalidStateTransitionException):
            await service.update_status("BO001", request)

    @pytest.mark.asyncio
    async def test_get_detail(self, mock_db):
        service = BusinessOrderService(mock_db)
        service.repo = AsyncMock()
        service.timeline_repo = AsyncMock()
        service.intl_transport_repo = AsyncMock()
        service.domestic_transport_repo = AsyncMock()
        service.customs_repo = AsyncMock()
        service.warehouse_repo = AsyncMock()
        service.certificate_repo = AsyncMock()
        service.attachment_repo = AsyncMock()

        service.repo.get_by_business_no.return_value = make_mock_order()
        service.timeline_repo.get_by_business_no.return_value = []
        service.intl_transport_repo.get_by_business_no.return_value = []
        service.domestic_transport_repo.get_by_business_no.return_value = []
        service.customs_repo.get_by_business_no.return_value = []
        service.warehouse_repo.get_by_business_no.return_value = []
        service.certificate_repo.get_by_business_no.return_value = []
        service.attachment_repo.get_by_business_no.return_value = []

        result = await service.get_detail("BO001")
        assert result.order_info.business_no == "BO001"
        assert result.timeline == []

    @pytest.mark.asyncio
    async def test_get_workbench(self, mock_db):
        service = BusinessOrderService(mock_db)
        service.repo = AsyncMock()

        mock_order = make_mock_order()
        service.repo.search.return_value = ([mock_order], 1)
        service.repo.count = AsyncMock()

        result = await service.get_workbench()
        assert result is not None


class TestTransportService:
    @pytest.mark.asyncio
    async def test_create_international_transport(self, mock_db):
        service = TransportService(mock_db)
        service.intl_repo = AsyncMock()
        service.domestic_repo = AsyncMock()

        mock_transport = MagicMock()
        mock_transport.id = 1
        mock_transport.business_no = "BO001"
        mock_transport.transport_no = None
        mock_transport.carrier = "MAERSK"
        mock_transport.vessel_name = None
        mock_transport.voyage_no = None
        mock_transport.container_type = "40GP"
        mock_transport.container_no = None
        mock_transport.port_of_loading = "SHANGHAI"
        mock_transport.port_of_discharge = "LOS ANGELES"
        mock_transport.etd = None
        mock_transport.eta = None
        mock_transport.actual_etd = None
        mock_transport.actual_eta = None
        mock_transport.freight_charge = Decimal("2000.00")
        mock_transport.freight_currency = "USD"
        mock_transport.status = "PENDING"
        mock_transport.created_at = None
        service.intl_repo.create.return_value = mock_transport

        request = InternationalTransportCreateRequest(
            business_no="BO001",
            carrier="MAERSK",
            freight_charge=Decimal("2000.00"),
            freight_currency="USD",
        )
        result = await service.create_international(request)

        assert result.carrier == "MAERSK"

    @pytest.mark.asyncio
    async def test_create_domestic_transport(self, mock_db):
        service = TransportService(mock_db)
        service.domestic_repo = AsyncMock()

        mock_transport = MagicMock()
        mock_transport.id = 1
        mock_transport.business_no = "BO001"
        mock_transport.transport_type = "TRUCK"
        mock_transport.vehicle_plate = "粤B12345"
        mock_transport.driver_name = "王师傅"
        mock_transport.driver_phone = "13800138000"
        mock_transport.pickup_address = "广州仓库"
        mock_transport.delivery_address = "深圳仓库"
        mock_transport.pickup_time = None
        mock_transport.delivery_time = None
        mock_transport.estimated_fee = Decimal("500.00")
        mock_transport.actual_fee = None
        mock_transport.status = "PENDING"
        mock_transport.created_at = None
        service.domestic_repo.create.return_value = mock_transport

        request = DomesticTransportCreateRequest(
            business_no="BO001",
            driver_name="王师傅",
            vehicle_plate="粤B12345",
        )
        result = await service.create_domestic(request)

        assert result.driver_name == "王师傅"
        assert result.vehicle_plate == "粤B12345"


class TestCustomsService:
    @pytest.mark.asyncio
    async def test_sync_to_cloud_not_found(self, mock_db):
        service = CustomsService(mock_db)
        service.repo = AsyncMock()
        service.repo.get_by_id.return_value = None

        with pytest.raises(NotFoundException):
            await service.sync_to_cloud(999)

    @pytest.mark.asyncio
    async def test_send_tax_confirmation_not_found(self, mock_db):
        service = CustomsService(mock_db)
        service.repo = AsyncMock()
        service.repo.get_by_id.return_value = None

        with pytest.raises(NotFoundException):
            await service.send_tax_confirmation(999)


class TestWarehouseService:
    @pytest.mark.asyncio
    async def test_create_record(self, mock_db):
        service = WarehouseService(mock_db)
        service.repo = AsyncMock()

        mock_record = MagicMock()
        mock_record.id = 1
        mock_record.business_no = "BO001"
        mock_record.warehouse_id = None
        mock_record.operation_type = "IN"
        mock_record.product_name = "测试产品"
        mock_record.quantity = 100
        mock_record.unit = "PCS"
        mock_record.in_date = None
        mock_record.out_date = None
        mock_record.total_fee = None
        mock_record.created_at = None
        service.repo.create.return_value = mock_record

        request = WarehouseRecordCreateRequest(
            business_no="BO001",
            operation_type="IN",
            product_name="测试产品",
            quantity=100,
        )
        result = await service.create_record(request)

        assert result.operation_type == "IN"


class TestCertificateService:
    @pytest.mark.asyncio
    async def test_create_certificate(self, mock_db):
        service = CertificateService(mock_db)
        service.repo = AsyncMock()

        mock_cert = MagicMock()
        mock_cert.id = 1
        mock_cert.business_no = "BO001"
        mock_cert.certificate_type = "原产地证"
        mock_cert.certificate_no = "CERT001"
        mock_cert.apply_date = None
        mock_cert.issue_date = None
        mock_cert.issuing_authority = "商检局"
        mock_cert.status = "PENDING"
        mock_cert.created_at = None
        service.repo.create.return_value = mock_cert

        request = CertificateRecordCreateRequest(
            business_no="BO001",
            certificate_type="原产地证",
            issuing_authority="商检局",
        )
        result = await service.create_certificate(request)

        assert result.certificate_type == "原产地证"


class TestAttachmentService:
    @pytest.mark.asyncio
    async def test_delete_attachment_not_found(self, mock_db):
        service = AttachmentService(mock_db)
        service.repo = AsyncMock()
        service.repo.get_by_id.return_value = None

        with pytest.raises(NotFoundException):
            await service.delete_attachment(999)
