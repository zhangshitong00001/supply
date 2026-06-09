# =============================================================================
# Chuanliang Supply Chain System — Operation Domain Models (Core Hub)
# =============================================================================

from datetime import date, datetime
from decimal import Decimal
from sqlalchemy import BigInteger, String, Text, Boolean, Date, DateTime, Numeric, Integer, Float
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column

from app.shared.base_model import Base, BaseModel, TimestampMixin


# =====================================================================
# Business Order (Central Hub)
# =====================================================================


class BusinessOrder(BaseModel):
    """业务订单 — 整个系统的核心中枢表。business_no 关联所有子表。"""

    __tablename__ = "business_order"

    business_no: Mapped[str] = mapped_column(
        String(32), unique=True, nullable=False, index=True, comment="业务编号(BO-yyyyMMdd-序号)"
    )
    contract_id: Mapped[int | None] = mapped_column(BigInteger, index=True, comment="合同ID(FK)")
    customer_id: Mapped[int] = mapped_column(BigInteger, nullable=False, index=True, comment="客户ID(FK)")
    inquiry_ids: Mapped[dict | None] = mapped_column(JSONB, comment="询价ID列表(JSON)")
    quotation_id: Mapped[int | None] = mapped_column(BigInteger, comment="报价ID(FK)")
    business_type: Mapped[str | None] = mapped_column(
        String(32), comment="业务类型: IMPORT/EXPORT/AGENT_PURCHASE/WAREHOUSE/CERTIFICATE"
    )
    product_name: Mapped[str | None] = mapped_column(String(256), comment="产品名称")
    product_name_en: Mapped[str | None] = mapped_column(String(256), comment="产品英文名称")
    hs_code: Mapped[str | None] = mapped_column(String(13), comment="HS编码")
    quantity: Mapped[int | None] = mapped_column(Integer, comment="数量")
    unit: Mapped[str | None] = mapped_column(String(32), comment="单位")
    gross_weight: Mapped[Decimal | None] = mapped_column(Numeric(10, 3), comment="毛重")
    net_weight: Mapped[Decimal | None] = mapped_column(Numeric(10, 3), comment="净重")
    volume: Mapped[Decimal | None] = mapped_column(Numeric(10, 3), comment="体积")
    package_count: Mapped[int | None] = mapped_column(Integer, comment="件数")
    package_type: Mapped[str | None] = mapped_column(String(32), comment="包装类型")
    container_type: Mapped[str | None] = mapped_column(String(32), comment="柜型")
    container_no: Mapped[str | None] = mapped_column(String(64), comment="柜号")
    origin_country: Mapped[str | None] = mapped_column(String(64), comment="原产国")
    destination_country: Mapped[str | None] = mapped_column(String(64), comment="目的国")
    port_of_loading: Mapped[str | None] = mapped_column(String(128), comment="起运港")
    port_of_discharge: Mapped[str | None] = mapped_column(String(128), comment="目的港")
    is_agent_purchase: Mapped[bool] = mapped_column(Boolean, default=False, comment="是否代采")
    need_foreign_exchange: Mapped[bool] = mapped_column(Boolean, default=False, comment="是否付汇")
    need_sales_invoice: Mapped[bool] = mapped_column(Boolean, default=False, comment="是否开票")
    status: Mapped[str] = mapped_column(
        String(32), default="CREATED", server_default="CREATED", index=True, comment="订单状态"
    )
    current_node: Mapped[str | None] = mapped_column(
        String(64), default="ORDER_CREATED", comment="当前节点"
    )
    operator_id: Mapped[int | None] = mapped_column(BigInteger, index=True, comment="操作员ID(FK)")
    completed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), comment="完成时间")
    is_archived: Mapped[bool] = mapped_column(Boolean, default=False, comment="是否归档")
    remark: Mapped[str | None] = mapped_column(Text, comment="备注")


# =====================================================================
# Business Timeline
# =====================================================================


class BusinessTimeline(TimestampMixin, Base):
    """业务操作时间线"""

    __tablename__ = "business_timeline"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True, autoincrement=True)
    business_no: Mapped[str] = mapped_column(String(32), nullable=False, index=True, comment="业务编号(FK)")
    node_type: Mapped[str | None] = mapped_column(String(64), comment="节点类型")
    node_status: Mapped[str] = mapped_column(
        String(32), default="PENDING", server_default="PENDING", comment="节点状态"
    )
    operator_id: Mapped[int | None] = mapped_column(BigInteger, comment="操作员ID(FK)")
    operator_name: Mapped[str | None] = mapped_column(String(128), comment="操作员名称")
    comment: Mapped[str | None] = mapped_column(Text, comment="备注")
    extra_data: Mapped[dict | None] = mapped_column("metadata", JSONB, comment="元数据(JSON)")


# =====================================================================
# International Transport
# =====================================================================


class InternationalTransport(BaseModel):
    """国际运输"""

    __tablename__ = "international_transport"

    business_no: Mapped[str] = mapped_column(String(32), nullable=False, index=True, comment="业务编号(FK)")
    transport_no: Mapped[str | None] = mapped_column(String(64), comment="运输编号(BL/AWB)")
    carrier: Mapped[str | None] = mapped_column(String(128), comment="承运人")
    vessel_name: Mapped[str | None] = mapped_column(String(128), comment="船名")
    voyage_no: Mapped[str | None] = mapped_column(String(64), comment="航次")
    flight_no: Mapped[str | None] = mapped_column(String(64), comment="航班号")
    container_type: Mapped[str | None] = mapped_column(String(32), comment="柜型")
    container_no: Mapped[str | None] = mapped_column(String(64), comment="柜号")
    seal_no: Mapped[str | None] = mapped_column(String(64), comment="封号")
    port_of_loading: Mapped[str | None] = mapped_column(String(128), comment="起运港")
    port_of_discharge: Mapped[str | None] = mapped_column(String(128), comment="目的港")
    etd: Mapped[date | None] = mapped_column(Date, comment="预计开船日")
    eta: Mapped[date | None] = mapped_column(Date, comment="预计到港日")
    actual_etd: Mapped[date | None] = mapped_column(Date, comment="实际开船日")
    actual_eta: Mapped[date | None] = mapped_column(Date, comment="实际到港日")
    freight_charge: Mapped[Decimal | None] = mapped_column(Numeric(18, 2), comment="海运费")
    freight_currency: Mapped[str] = mapped_column(String(8), default="CNY", server_default="CNY", comment="运费币种")
    local_charge: Mapped[Decimal | None] = mapped_column(Numeric(18, 2), comment="本地费")
    other_charge: Mapped[Decimal | None] = mapped_column(Numeric(18, 2), comment="其他费")
    is_freight_confirmed: Mapped[bool] = mapped_column(Boolean, default=False, comment="运费是否确认")
    freight_confirmed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), comment="运费确认时间")
    supplier_id: Mapped[int | None] = mapped_column(BigInteger, comment="供应商ID(FK)")
    status: Mapped[str] = mapped_column(
        String(32), default="PENDING", server_default="PENDING", comment="运输状态"
    )


# =====================================================================
# International Trucking (Overseas Trucking)
# =====================================================================


class InternationalTrucking(BaseModel):
    """境外拖车"""

    __tablename__ = "international_trucking"

    business_no: Mapped[str] = mapped_column(String(32), nullable=False, index=True, comment="业务编号(FK)")
    transport_type: Mapped[str | None] = mapped_column(String(32), comment="运输类型")
    pickup_address: Mapped[str | None] = mapped_column(Text, comment="提货地址")
    pickup_contact: Mapped[str | None] = mapped_column(String(128), comment="提货联系人")
    pickup_phone: Mapped[str | None] = mapped_column(String(32), comment="提货电话")
    vehicle_plate: Mapped[str | None] = mapped_column(String(32), comment="车牌号")
    driver_name: Mapped[str | None] = mapped_column(String(64), comment="司机姓名")
    driver_phone: Mapped[str | None] = mapped_column(String(32), comment="司机电话")
    pickup_time: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), comment="提货时间")
    delivery_address: Mapped[str | None] = mapped_column(Text, comment="送货地址")
    delivery_contact: Mapped[str | None] = mapped_column(String(128), comment="送货联系人")
    delivery_time: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), comment="送货时间")
    estimated_fee: Mapped[Decimal | None] = mapped_column(Numeric(18, 2), comment="预估费用")
    actual_fee: Mapped[Decimal | None] = mapped_column(Numeric(18, 2), comment="实际费用")
    currency: Mapped[str] = mapped_column(String(8), default="CNY", server_default="CNY")
    is_confirmed: Mapped[bool] = mapped_column(Boolean, default=False)
    supplier_id: Mapped[int | None] = mapped_column(BigInteger)
    status: Mapped[str] = mapped_column(String(32), default="PENDING", server_default="PENDING")


# =====================================================================
# Domestic Transport
# =====================================================================


class DomesticTransport(BaseModel):
    """国内运输"""

    __tablename__ = "domestic_transport"

    business_no: Mapped[str] = mapped_column(String(32), nullable=False, index=True, comment="业务编号(FK)")
    transport_type: Mapped[str] = mapped_column(
        String(32), default="TRUCK", server_default="TRUCK", comment="运输类型"
    )
    vehicle_plate: Mapped[str | None] = mapped_column(String(32), comment="车牌号")
    vehicle_type: Mapped[str | None] = mapped_column(String(32), comment="车型")
    driver_name: Mapped[str | None] = mapped_column(String(64), comment="司机姓名")
    driver_phone: Mapped[str | None] = mapped_column(String(32), comment="司机电话")
    pickup_address: Mapped[str | None] = mapped_column(Text, comment="提货地址")
    pickup_contact: Mapped[str | None] = mapped_column(String(128), comment="提货联系人")
    pickup_phone: Mapped[str | None] = mapped_column(String(32), comment="提货电话")
    pickup_time: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), comment="提货时间")
    delivery_address: Mapped[str | None] = mapped_column(Text, comment="送货地址")
    delivery_contact: Mapped[str | None] = mapped_column(String(128), comment="送货联系人")
    delivery_phone: Mapped[str | None] = mapped_column(String(32), comment="送货电话")
    delivery_time: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), comment="送货时间")
    package_count: Mapped[int | None] = mapped_column(Integer, comment="件数")
    weight: Mapped[Decimal | None] = mapped_column(Numeric(10, 3), comment="重量")
    estimated_fee: Mapped[Decimal | None] = mapped_column(Numeric(18, 2), comment="预估费用")
    actual_fee: Mapped[Decimal | None] = mapped_column(Numeric(18, 2), comment="实际费用")
    currency: Mapped[str] = mapped_column(String(8), default="CNY", server_default="CNY")
    is_collection: Mapped[bool] = mapped_column(Boolean, default=False, comment="是否代收货款")
    collection_amount: Mapped[Decimal | None] = mapped_column(Numeric(18, 2), comment="代收金额")
    is_confirmed: Mapped[bool] = mapped_column(Boolean, default=False)
    pod_url: Mapped[str | None] = mapped_column(Text, comment="签收单URL")
    cargo_photo_urls: Mapped[dict | None] = mapped_column(JSONB, comment="货物照片URLs")
    abnormal_photos: Mapped[dict | None] = mapped_column(JSONB, comment="异常照片URLs")
    abnormal_desc: Mapped[str | None] = mapped_column(Text, comment="异常描述")
    supplier_id: Mapped[int | None] = mapped_column(BigInteger, comment="供应商ID(FK)")
    status: Mapped[str] = mapped_column(String(32), default="PENDING", server_default="PENDING", comment="运输状态")


# =====================================================================
# Customs Declaration
# =====================================================================


class CustomsDeclaration(BaseModel):
    """报关单"""

    __tablename__ = "customs_declaration"

    business_no: Mapped[str] = mapped_column(String(32), nullable=False, index=True, comment="业务编号(FK)")
    declaration_no: Mapped[str | None] = mapped_column(String(64), comment="报关单号")
    customs_type: Mapped[str | None] = mapped_column(
        String(32), comment="报关类型: IMPORT_CUSTOMS/EXPORT_CUSTOMS"
    )
    port: Mapped[str | None] = mapped_column(String(128), comment="报关口岸")
    transport_mode: Mapped[str | None] = mapped_column(String(32), comment="运输方式")
    transport_no: Mapped[str | None] = mapped_column(String(64), comment="运输工具编号")
    gross_weight: Mapped[Decimal | None] = mapped_column(Numeric(10, 3))
    net_weight: Mapped[Decimal | None] = mapped_column(Numeric(10, 3))
    package_count: Mapped[int | None] = mapped_column(Integer)
    package_type: Mapped[str | None] = mapped_column(String(32))
    container_no: Mapped[str | None] = mapped_column(String(64))
    declared_amount: Mapped[Decimal | None] = mapped_column(Numeric(18, 2), comment="申报金额")
    declared_currency: Mapped[str] = mapped_column(String(8), default="CNY", server_default="CNY")
    tax_amount: Mapped[Decimal | None] = mapped_column(Numeric(18, 2), comment="关税总额")
    duty_amount: Mapped[Decimal | None] = mapped_column(Numeric(18, 2), comment="关税")
    vat_amount: Mapped[Decimal | None] = mapped_column(Numeric(18, 2), comment="增值税")
    tax_payment_status: Mapped[str] = mapped_column(
        String(32), default="PENDING", server_default="PENDING", comment="付税状态: PENDING/CONFIRMED/PAID"
    )
    tax_confirmation_sent: Mapped[bool] = mapped_column(Boolean, default=False, comment="税单确认已发送")
    tax_confirmed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    tax_pdf_url: Mapped[str | None] = mapped_column(Text)
    declaration_pdf_url: Mapped[str | None] = mapped_column(Text)
    customs_status: Mapped[str] = mapped_column(
        String(32), default="PENDING", server_default="PENDING", comment="海关状态"
    )
    customs_callback_data: Mapped[dict | None] = mapped_column(JSONB, comment="海关回调数据")
    is_synced_to_cloud: Mapped[bool] = mapped_column(Boolean, default=False)
    synced_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))


class CustomsDeclarationItem(TimestampMixin, Base):
    """报关单明细"""

    __tablename__ = "customs_declaration_item"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True, autoincrement=True)
    declaration_id: Mapped[int] = mapped_column(BigInteger, nullable=False, index=True, comment="报关单ID(FK)")
    seq_no: Mapped[int | None] = mapped_column(Integer, comment="序号")
    hs_code: Mapped[str | None] = mapped_column(String(13))
    product_name: Mapped[str | None] = mapped_column(String(256))
    product_name_en: Mapped[str | None] = mapped_column(String(256))
    specification: Mapped[str | None] = mapped_column(String(256))
    quantity: Mapped[Decimal | None] = mapped_column(Numeric(10, 3))
    unit: Mapped[str | None] = mapped_column(String(32))
    unit_price: Mapped[Decimal | None] = mapped_column(Numeric(18, 4))
    total_price: Mapped[Decimal | None] = mapped_column(Numeric(18, 2))
    currency: Mapped[str | None] = mapped_column(String(8))
    origin_country: Mapped[str | None] = mapped_column(String(64))
    destination_country: Mapped[str | None] = mapped_column(String(64))
    net_weight: Mapped[Decimal | None] = mapped_column(Numeric(10, 3))
    gross_weight: Mapped[Decimal | None] = mapped_column(Numeric(10, 3))


# =====================================================================
# Warehouse
# =====================================================================


class WarehouseRecord(BaseModel):
    """仓储记录"""

    __tablename__ = "warehouse_record"

    business_no: Mapped[str] = mapped_column(String(32), nullable=False, index=True, comment="业务编号(FK)")
    warehouse_id: Mapped[int | None] = mapped_column(BigInteger, comment="仓库ID(FK→supplier_info)")
    operation_type: Mapped[str | None] = mapped_column(
        String(32), comment="操作类型: IN/OUT/STORAGE"
    )
    product_name: Mapped[str | None] = mapped_column(String(256))
    hs_code: Mapped[str | None] = mapped_column(String(13))
    quantity: Mapped[int | None] = mapped_column(Integer)
    unit: Mapped[str | None] = mapped_column(String(32))
    weight: Mapped[Decimal | None] = mapped_column(Numeric(10, 3))
    volume: Mapped[Decimal | None] = mapped_column(Numeric(10, 3))
    in_date: Mapped[date | None] = mapped_column(Date, comment="入库日期")
    out_date: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), comment="出库时间")
    storage_days: Mapped[int | None] = mapped_column(Integer, comment="存储天数")
    inbound_fee: Mapped[Decimal | None] = mapped_column(Numeric(18, 2))
    outbound_fee: Mapped[Decimal | None] = mapped_column(Numeric(18, 2))
    storage_fee: Mapped[Decimal | None] = mapped_column(Numeric(18, 2))
    labeling_fee: Mapped[Decimal | None] = mapped_column(Numeric(18, 2))
    pallet_fee: Mapped[Decimal | None] = mapped_column(Numeric(18, 2))
    other_fee: Mapped[Decimal | None] = mapped_column(Numeric(18, 2))
    total_fee: Mapped[Decimal | None] = mapped_column(Numeric(18, 2))
    currency: Mapped[str] = mapped_column(String(8), default="CNY", server_default="CNY")


class Inventory(TimestampMixin, Base):
    """库存"""

    __tablename__ = "inventory"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True, autoincrement=True)
    warehouse_id: Mapped[int | None] = mapped_column(BigInteger, index=True)
    business_no: Mapped[str | None] = mapped_column(String(32))
    product_name: Mapped[str | None] = mapped_column(String(256))
    hs_code: Mapped[str | None] = mapped_column(String(13))
    quantity: Mapped[int | None] = mapped_column(Integer)
    available_quantity: Mapped[int | None] = mapped_column(Integer, comment="可用数量")
    locked_quantity: Mapped[int | None] = mapped_column(Integer, comment="锁定数量")
    unit: Mapped[str | None] = mapped_column(String(32))
    location_code: Mapped[str | None] = mapped_column(String(64), comment="库位号")
    last_in_date: Mapped[date | None] = mapped_column(Date)
    last_out_date: Mapped[date | None] = mapped_column(Date)


# =====================================================================
# Certificate
# =====================================================================


class CertificateRecord(BaseModel):
    """证书记录"""

    __tablename__ = "certificate_record"

    business_no: Mapped[str] = mapped_column(String(32), nullable=False, index=True, comment="业务编号(FK)")
    certificate_type: Mapped[str | None] = mapped_column(
        String(64), comment="证书类型: 原产地证/商检证/熏蒸证/食品证/化妆品证/其他许可证"
    )
    certificate_no: Mapped[str | None] = mapped_column(String(64), comment="证书编号")
    apply_date: Mapped[date | None] = mapped_column(Date, comment="申请日期")
    issue_date: Mapped[date | None] = mapped_column(Date, comment="签发日期")
    expiry_date: Mapped[date | None] = mapped_column(Date, comment="有效期")
    issuing_authority: Mapped[str | None] = mapped_column(String(128), comment="签发机构")
    is_verified: Mapped[bool] = mapped_column(Boolean, default=False, comment="是否已验证")
    verified_date: Mapped[date | None] = mapped_column(Date)
    match_business_no: Mapped[str | None] = mapped_column(String(32), comment="关联业务号")
    certificate_url: Mapped[str | None] = mapped_column(Text, comment="证书文件URL")
    status: Mapped[str] = mapped_column(String(32), default="PENDING", server_default="PENDING", comment="证书状态")


# =====================================================================
# Attachment
# =====================================================================


class Attachment(TimestampMixin, Base):
    """附件"""

    __tablename__ = "attachment"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True, autoincrement=True)
    business_no: Mapped[str | None] = mapped_column(String(32), index=True, comment="业务编号(FK)")
    attachment_type: Mapped[str | None] = mapped_column(
        String(32), comment="附件类型: PDF/IMAGE/EXCEL/WORD"
    )
    category: Mapped[str | None] = mapped_column(
        String(64), comment="分类: 发票/箱单/合同/报关单/税单/签收单/照片/其他"
    )
    file_name: Mapped[str | None] = mapped_column(String(256), comment="文件名")
    file_size: Mapped[int | None] = mapped_column(BigInteger, comment="文件大小(bytes)")
    file_url: Mapped[str | None] = mapped_column(Text, comment="文件URL")
    product_name: Mapped[str | None] = mapped_column(String(256))
    tags: Mapped[dict | None] = mapped_column(JSONB, comment="标签(JSON)")
    uploaded_by: Mapped[int | None] = mapped_column(BigInteger, comment="上传人ID(FK)")
