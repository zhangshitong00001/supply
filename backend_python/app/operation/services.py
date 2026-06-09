# =============================================================================
# Chuanliang Supply Chain System — Operation Domain Services
# =============================================================================

import logging
from datetime import date, datetime, timezone
from typing import Optional

from sqlalchemy.ext.asyncio import AsyncSession

from app.shared.exceptions import NotFoundException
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
from app.operation.schemas import (
    BusinessOrderCreateRequest,
    BusinessOrderQueryRequest,
    BusinessOrderStatusUpdateRequest,
    BusinessOrderResponse,
    BusinessOrderDetailResponse,
    TimelineEntryResponse,
    WorkbenchDataResponse,
    InternationalTransportCreateRequest,
    InternationalTransportResponse,
    DomesticTransportCreateRequest,
    DomesticTransportResponse,
    CustomsDeclarationCreateRequest,
    CustomsDeclarationResponse,
    WarehouseRecordCreateRequest,
    WarehouseRecordResponse,
    CertificateRecordCreateRequest,
    CertificateRecordResponse,
    AttachmentResponse,
)
from app.operation.state_machine import (
    validate_transition,
    BUSINESS_ORDER_TRANSITIONS,
    INTL_TRANSPORT_TRANSITIONS,
    DOMESTIC_TRANSPORT_TRANSITIONS,
    CUSTOMS_TRANSITIONS,
    CERTIFICATE_TRANSITIONS,
)
from app.operation.repositories import (
    BusinessOrderRepository,
    BusinessTimelineRepository,
    InternationalTransportRepository,
    DomesticTransportRepository,
    CustomsDeclarationRepository,
    WarehouseRecordRepository,
    CertificateRecordRepository,
    AttachmentRepository,
)

logger = logging.getLogger(__name__)


# =====================================================================
# Business Order Service
# =====================================================================


class BusinessOrderService:
    def __init__(self, db: AsyncSession, current_user_id: int = 0, current_user_name: str = ""):
        self.db = db
        self.repo = BusinessOrderRepository(db)
        self.timeline_repo = BusinessTimelineRepository(db)
        self.intl_transport_repo = InternationalTransportRepository(db)
        self.domestic_transport_repo = DomesticTransportRepository(db)
        self.customs_repo = CustomsDeclarationRepository(db)
        self.warehouse_repo = WarehouseRecordRepository(db)
        self.certificate_repo = CertificateRecordRepository(db)
        self.attachment_repo = AttachmentRepository(db)
        self.current_user_id = current_user_id
        self.current_user_name = current_user_name

    # ---- Create ----

    async def create_order(self, request: BusinessOrderCreateRequest) -> BusinessOrderResponse:
        """Create a business order with auto-generated business_no."""
        business_no = self._generate_business_no()

        order = await self.repo.create(
            business_no=business_no,
            contract_id=request.contract_id,
            customer_id=request.customer_id,
            inquiry_ids=request.inquiry_ids,
            quotation_id=request.quotation_id,
            business_type=request.business_type,
            product_name=request.product_name,
            product_name_en=request.product_name_en,
            hs_code=request.hs_code,
            quantity=request.quantity,
            unit=request.unit,
            gross_weight=request.gross_weight,
            net_weight=request.net_weight,
            volume=request.volume,
            package_count=request.package_count,
            package_type=request.package_type,
            container_type=request.container_type,
            container_no=request.container_no,
            origin_country=request.origin_country,
            destination_country=request.destination_country,
            port_of_loading=request.port_of_loading,
            port_of_discharge=request.port_of_discharge,
            is_agent_purchase=request.is_agent_purchase,
            need_foreign_exchange=request.need_foreign_exchange,
            need_sales_invoice=request.need_sales_invoice,
            operator_id=request.operator_id or self.current_user_id,
            remark=request.remark,
            created_by=self.current_user_id,
        )

        # Create first timeline entry
        await self.timeline_repo.create(
            business_no=business_no,
            node_type="ORDER_CREATED",
            node_status="COMPLETED",
            operator_id=self.current_user_id,
            operator_name=self.current_user_name,
            comment="业务订单创建",
        )

        logger.info("Business order created", extra={"business_no": business_no})
        return BusinessOrderResponse.model_validate(order)

    # ---- Query ----

    async def list_orders(
        self,
        query: BusinessOrderQueryRequest,
        page: int = 0,
        size: int = 20,
    ) -> tuple[list[BusinessOrderResponse], int]:
        orders, total = await self.repo.search(query, page=page, size=size)
        return [BusinessOrderResponse.model_validate(o) for o in orders], total

    async def get_by_business_no(self, business_no: str) -> BusinessOrderResponse:
        order = await self.repo.get_by_business_no(business_no)
        if not order:
            raise NotFoundException("业务订单", business_no)
        return BusinessOrderResponse.model_validate(order)

    async def get_detail(self, business_no: str) -> BusinessOrderDetailResponse:
        """Get full order detail including all sub-records."""
        order = await self.repo.get_by_business_no(business_no)
        if not order:
            raise NotFoundException("业务订单", business_no)

        # Fetch all related data
        timeline = await self.timeline_repo.get_by_business_no(business_no)
        intl_transports = await self.intl_transport_repo.get_by_business_no(business_no)
        domestic_transports = await self.domestic_transport_repo.get_by_business_no(business_no)
        customs_declarations = await self.customs_repo.get_by_business_no(business_no)
        warehouse_records = await self.warehouse_repo.get_by_business_no(business_no)
        certificate_records = await self.certificate_repo.get_by_business_no(business_no)
        attachments = await self.attachment_repo.get_by_business_no(business_no)

        return BusinessOrderDetailResponse(
            order_info=BusinessOrderResponse.model_validate(order),
            timeline=[TimelineEntryResponse.model_validate(t) for t in timeline],
            international_transports=[InternationalTransportResponse.model_validate(t) for t in intl_transports],
            domestic_transports=[DomesticTransportResponse.model_validate(t) for t in domestic_transports],
            customs_declarations=[CustomsDeclarationResponse.model_validate(c) for c in customs_declarations],
            warehouse_records=[WarehouseRecordResponse.model_validate(w) for w in warehouse_records],
            certificate_records=[CertificateRecordResponse.model_validate(c) for c in certificate_records],
            attachments=[AttachmentResponse.model_validate(a) for a in attachments],
        )

    async def get_workbench(self) -> WorkbenchDataResponse:
        """Dashboard/workbench statistics."""
        orders, _ = await self.repo.search(BusinessOrderQueryRequest(), page=0, size=10)

        # Count by status
        pending = await self.repo.count(status="CREATED")
        in_progress = await self.repo.count(status="IN_PROGRESS")
        abnormal = await self.repo.count(status="ABNORMAL")
        completed = await self.repo.count(status="COMPLETED")

        return WorkbenchDataResponse(
            pending_count=pending,
            in_progress_count=in_progress,
            abnormal_count=abnormal,
            completed_count=completed,
            recent_orders=[BusinessOrderResponse.model_validate(o) for o in orders],
        )

    # ---- Status Update ----

    async def update_status(self, business_no: str, request: BusinessOrderStatusUpdateRequest) -> BusinessOrderResponse:
        order = await self.repo.get_by_business_no(business_no)
        if not order:
            raise NotFoundException("业务订单", business_no)

        validate_transition(order.status, request.status, BUSINESS_ORDER_TRANSITIONS, "业务订单")

        order = await self.repo.update(order, status=request.status, updated_by=self.current_user_id)

        # Record timeline
        await self.timeline_repo.create(
            business_no=business_no,
            node_type=f"STATUS_CHANGE",
            node_status="COMPLETED",
            operator_id=self.current_user_id,
            operator_name=self.current_user_name,
            comment=request.comment or f"状态变更: {order.status}",
        )

        logger.info("Order status updated", extra={"business_no": business_no, "new_status": request.status})
        return BusinessOrderResponse.model_validate(order)

    async def get_timeline(self, business_no: str) -> list[TimelineEntryResponse]:
        entries = await self.timeline_repo.get_by_business_no(business_no)
        return [TimelineEntryResponse.model_validate(e) for e in entries]

    # ---- Helpers ----

    @staticmethod
    def _generate_business_no() -> str:
        from datetime import datetime as dt
        import random
        now = dt.now()
        seq = str(random.randint(0, 999999)).zfill(6)
        return f"BO{now.strftime('%Y%m%d')}{seq}"


# =====================================================================
# Transport Service
# =====================================================================


class TransportService:
    def __init__(self, db: AsyncSession):
        self.db = db
        self.intl_repo = InternationalTransportRepository(db)
        self.domestic_repo = DomesticTransportRepository(db)

    # ---- International ----

    async def create_international(self, request: InternationalTransportCreateRequest) -> InternationalTransportResponse:
        transport = await self.intl_repo.create(**request.model_dump())
        return InternationalTransportResponse.model_validate(transport)

    async def get_international(self, business_no: str) -> list[InternationalTransportResponse]:
        transports = await self.intl_repo.get_by_business_no(business_no)
        return [InternationalTransportResponse.model_validate(t) for t in transports]

    async def list_international(self, page: int = 0, size: int = 20) -> tuple[list[InternationalTransportResponse], int]:
        from sqlalchemy import select
        stmt = select(InternationalTransport).where(InternationalTransport.is_deleted == False).order_by(InternationalTransport.created_at.desc())
        items, total = await self.intl_repo.paginate(stmt, page=page, size=size)
        return [InternationalTransportResponse.model_validate(t) for t in items], total

    # ---- Domestic ----

    async def create_domestic(self, request: DomesticTransportCreateRequest) -> DomesticTransportResponse:
        transport = await self.domestic_repo.create(**request.model_dump())
        return DomesticTransportResponse.model_validate(transport)

    async def get_domestic(self, business_no: str) -> list[DomesticTransportResponse]:
        transports = await self.domestic_repo.get_by_business_no(business_no)
        return [DomesticTransportResponse.model_validate(t) for t in transports]

    async def list_domestic(self, page: int = 0, size: int = 20) -> tuple[list[DomesticTransportResponse], int]:
        from sqlalchemy import select
        stmt = select(DomesticTransport).where(DomesticTransport.is_deleted == False).order_by(DomesticTransport.created_at.desc())
        items, total = await self.domestic_repo.paginate(stmt, page=page, size=size)
        return [DomesticTransportResponse.model_validate(t) for t in items], total


# =====================================================================
# Customs Service
# =====================================================================


class CustomsService:
    def __init__(self, db: AsyncSession):
        self.db = db
        self.repo = CustomsDeclarationRepository(db)

    async def create_declaration(self, request: CustomsDeclarationCreateRequest) -> CustomsDeclarationResponse:
        decl = await self.repo.create(**request.model_dump())
        return CustomsDeclarationResponse.model_validate(decl)

    async def get_declarations(self, business_no: str) -> list[CustomsDeclarationResponse]:
        decls = await self.repo.get_by_business_no(business_no)
        return [CustomsDeclarationResponse.model_validate(d) for d in decls]

    async def list_declarations(self, page: int = 0, size: int = 20) -> tuple[list[CustomsDeclarationResponse], int]:
        from sqlalchemy import select
        stmt = select(CustomsDeclaration).where(CustomsDeclaration.is_deleted == False).order_by(CustomsDeclaration.created_at.desc())
        items, total = await self.repo.paginate(stmt, page=page, size=size)
        return [CustomsDeclarationResponse.model_validate(d) for d in items], total

    async def sync_to_cloud(self, declaration_id: int) -> dict:
        decl = await self.repo.get_by_id(declaration_id)
        if not decl:
            raise NotFoundException("报关单", declaration_id)
        # Stub: mark as synced
        await self.repo.update(decl, is_synced_to_cloud=True, synced_at=datetime.now(timezone.utc))
        return {"synced": True, "declaration_id": declaration_id}

    async def send_tax_confirmation(self, declaration_id: int) -> dict:
        decl = await self.repo.get_by_id(declaration_id)
        if not decl:
            raise NotFoundException("报关单", declaration_id)
        await self.repo.update(decl, tax_confirmation_sent=True, tax_confirmed_at=datetime.now(timezone.utc))
        return {"sent": True, "declaration_id": declaration_id}


# =====================================================================
# Warehouse Service
# =====================================================================


class WarehouseService:
    def __init__(self, db: AsyncSession):
        self.db = db
        self.repo = WarehouseRecordRepository(db)

    async def create_record(self, request: WarehouseRecordCreateRequest) -> WarehouseRecordResponse:
        record = await self.repo.create(**request.model_dump())
        return WarehouseRecordResponse.model_validate(record)

    async def get_records(self, business_no: str) -> list[WarehouseRecordResponse]:
        records = await self.repo.get_by_business_no(business_no)
        return [WarehouseRecordResponse.model_validate(r) for r in records]

    async def list_records(self, page: int = 0, size: int = 20) -> tuple[list[WarehouseRecordResponse], int]:
        from sqlalchemy import select
        stmt = select(WarehouseRecord).where(WarehouseRecord.is_deleted == False).order_by(WarehouseRecord.created_at.desc())
        items, total = await self.repo.paginate(stmt, page=page, size=size)
        return [WarehouseRecordResponse.model_validate(r) for r in items], total


# =====================================================================
# Certificate Service
# =====================================================================


class CertificateService:
    def __init__(self, db: AsyncSession):
        self.db = db
        self.repo = CertificateRecordRepository(db)

    async def create_certificate(self, request: CertificateRecordCreateRequest) -> CertificateRecordResponse:
        cert = await self.repo.create(**request.model_dump())
        return CertificateRecordResponse.model_validate(cert)

    async def get_certificates(self, business_no: str) -> list[CertificateRecordResponse]:
        certs = await self.repo.get_by_business_no(business_no)
        return [CertificateRecordResponse.model_validate(c) for c in certs]

    async def list_certificates(self, page: int = 0, size: int = 20) -> tuple[list[CertificateRecordResponse], int]:
        from sqlalchemy import select
        stmt = select(CertificateRecord).where(CertificateRecord.is_deleted == False).order_by(CertificateRecord.created_at.desc())
        items, total = await self.repo.paginate(stmt, page=page, size=size)
        return [CertificateRecordResponse.model_validate(c) for c in items], total


# =====================================================================
# Attachment Service
# =====================================================================


class AttachmentService:
    def __init__(self, db: AsyncSession):
        self.db = db
        self.repo = AttachmentRepository(db)

    async def get_attachments(self, business_no: str) -> list[AttachmentResponse]:
        attachments = await self.repo.get_by_business_no(business_no)
        return [AttachmentResponse.model_validate(a) for a in attachments]

    async def delete_attachment(self, attachment_id: int) -> None:
        attachment = await self.repo.get_by_id(attachment_id)
        if not attachment:
            raise NotFoundException("附件", attachment_id)
        await self.repo.hard_delete(attachment_id)
