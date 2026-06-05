-- ============================================================
-- 川良供应链管理系统 - 数据库初始化脚本
-- Version: 1.0
-- Description: 创建所有核心业务表（共 45+ 张表）
-- 设计原则: 业务编号 business_no 为主键穿行所有表
-- ============================================================

-- ============================================================
-- 板块一：基础数据 / 权限管理
-- ============================================================

-- 1. 系统用户表
CREATE TABLE system_user (
    id                  BIGSERIAL PRIMARY KEY,
    user_no             VARCHAR(32) UNIQUE NOT NULL,
    username            VARCHAR(100) UNIQUE NOT NULL,
    password_hash       VARCHAR(200) NOT NULL,
    display_name        VARCHAR(100),
    role_type           VARCHAR(50) NOT NULL DEFAULT 'OPERATOR',
    department          VARCHAR(100),
    phone               VARCHAR(20),
    email               VARCHAR(200),
    wechat_openid       VARCHAR(100),
    wechat_work_userid  VARCHAR(100),
    operation_post      JSONB,
    is_active           BOOLEAN DEFAULT TRUE,
    last_login_at       TIMESTAMP,
    created_by          BIGINT,
    created_at          TIMESTAMP DEFAULT NOW(),
    updated_by          BIGINT,
    updated_at          TIMESTAMP DEFAULT NOW(),
    is_deleted          BOOLEAN DEFAULT FALSE
);
COMMENT ON TABLE system_user IS '系统用户/员工表';
COMMENT ON COLUMN system_user.role_type IS 'ADMIN/商务/操作/财务/经理/客户/供应商/司机';
COMMENT ON COLUMN system_user.operation_post IS '操作岗位JSON: ["国际段","国内段","报关","仓储","办证"]';

-- 2. 角色权限表
CREATE TABLE system_role (
    id              BIGSERIAL PRIMARY KEY,
    role_code       VARCHAR(50) UNIQUE NOT NULL,
    role_name       VARCHAR(100) NOT NULL,
    permissions     JSONB,
    description     TEXT,
    created_at      TIMESTAMP DEFAULT NOW(),
    updated_at      TIMESTAMP DEFAULT NOW()
);
COMMENT ON TABLE system_role IS '角色权限表';

-- 3. 客户基本信息表
CREATE TABLE customer_info (
    id                  BIGSERIAL PRIMARY KEY,
    customer_no         VARCHAR(32) UNIQUE NOT NULL,
    name_cn             VARCHAR(200) NOT NULL,
    name_en             VARCHAR(200),
    credit_code         VARCHAR(18),
    customs_code        VARCHAR(10),
    inspection_code     VARCHAR(10),
    contact_person      VARCHAR(100),
    contact_phone       VARCHAR(20),
    contact_email       VARCHAR(200),
    address             TEXT,
    customer_level      VARCHAR(20) DEFAULT 'C',
    business_scope      JSONB,
    system_access       BOOLEAN DEFAULT FALSE,
    is_active           BOOLEAN DEFAULT TRUE,
    created_by          BIGINT,
    created_at          TIMESTAMP DEFAULT NOW(),
    updated_by          BIGINT,
    updated_at          TIMESTAMP DEFAULT NOW(),
    is_deleted          BOOLEAN DEFAULT FALSE
);
COMMENT ON TABLE customer_info IS '客户基本信息表';
COMMENT ON COLUMN customer_info.credit_code IS '18位统一社会信用代码（三证合一）';
COMMENT ON COLUMN customer_info.customs_code IS '10位海关编码';
COMMENT ON COLUMN customer_info.inspection_code IS '10位商检编码';
COMMENT ON COLUMN customer_info.customer_level IS '客户级别: A/B/C/D';
COMMENT ON COLUMN customer_info.business_scope IS '业务范围JSON: ["代理采购","国际段","办证","运输","报关","仓储","加工","配送"]';

-- 4. 客户财务信息表
CREATE TABLE customer_finance (
    id                      BIGSERIAL PRIMARY KEY,
    customer_id             BIGINT NOT NULL REFERENCES customer_info(id),
    invoice_title           VARCHAR(300),
    tax_no                  VARCHAR(50),
    bank_name               VARCHAR(200),
    bank_account            VARCHAR(50),
    contract_validity       DATE,
    credit_limit            DECIMAL(18,2) DEFAULT 0,
    release_permission      BOOLEAN DEFAULT FALSE,
    created_by              BIGINT,
    created_at              TIMESTAMP DEFAULT NOW(),
    updated_by              BIGINT,
    updated_at              TIMESTAMP DEFAULT NOW(),
    is_deleted              BOOLEAN DEFAULT FALSE
);
COMMENT ON TABLE customer_finance IS '客户财务信息表';
COMMENT ON COLUMN customer_finance.credit_limit IS '财务代付额度';
COMMENT ON COLUMN customer_finance.release_permission IS '放货权限';

-- 5. 客户操作特殊要求表
CREATE TABLE customer_special_requirements (
    id                  BIGSERIAL PRIMARY KEY,
    customer_id         BIGINT NOT NULL REFERENCES customer_info(id),
    requirement_type    VARCHAR(50) NOT NULL,
    product_keywords    JSONB,
    content             TEXT NOT NULL,
    created_by          BIGINT,
    created_at          TIMESTAMP DEFAULT NOW(),
    updated_by          BIGINT,
    updated_at          TIMESTAMP DEFAULT NOW(),
    is_deleted          BOOLEAN DEFAULT FALSE
);
COMMENT ON TABLE customer_special_requirements IS '客户操作特殊要求/产品提示库';
COMMENT ON COLUMN customer_special_requirements.requirement_type IS 'PRODUCT_TIP/OPERATION_TIP/DOCUMENT_TIP';

-- 6. 送货地址数据库
CREATE TABLE delivery_address (
    id                  BIGSERIAL PRIMARY KEY,
    customer_id         BIGINT NOT NULL REFERENCES customer_info(id),
    address_name        VARCHAR(200),
    province            VARCHAR(50),
    city                VARCHAR(50),
    district            VARCHAR(50),
    detail_address      TEXT,
    contact_person      VARCHAR(100),
    contact_phone       VARCHAR(20),
    is_default          BOOLEAN DEFAULT FALSE,
    created_by          BIGINT,
    created_at          TIMESTAMP DEFAULT NOW(),
    updated_by          BIGINT,
    updated_at          TIMESTAMP DEFAULT NOW(),
    is_deleted          BOOLEAN DEFAULT FALSE
);
COMMENT ON TABLE delivery_address IS '送货地址数据库';

-- 7. 海关信息数据库
CREATE TABLE customs_info (
    id                      BIGSERIAL PRIMARY KEY,
    hs_code                 VARCHAR(13) NOT NULL,
    product_name_cn         VARCHAR(500),
    product_name_en         VARCHAR(500),
    supervision_conditions  TEXT,
    required_documents      JSONB,
    origin_country          VARCHAR(100),
    import_tax_rate         DECIMAL(5,4) DEFAULT 0,
    export_tax_rate         DECIMAL(5,4) DEFAULT 0,
    vat_rate                DECIMAL(5,4) DEFAULT 0,
    consumption_tax_rate    DECIMAL(5,4) DEFAULT 0,
    unit                    VARCHAR(20),
    is_active               BOOLEAN DEFAULT TRUE,
    created_at              TIMESTAMP DEFAULT NOW(),
    updated_at              TIMESTAMP DEFAULT NOW()
);
COMMENT ON TABLE customs_info IS '海关HS编码信息数据库';
COMMENT ON COLUMN customs_info.supervision_conditions IS '监管条件';
COMMENT ON COLUMN customs_info.required_documents IS '所需单证JSON';

-- 8. 供应商信息表
CREATE TABLE supplier_info (
    id                  BIGSERIAL PRIMARY KEY,
    supplier_no         VARCHAR(32) UNIQUE NOT NULL,
    supplier_type       VARCHAR(100) NOT NULL,
    name_cn             VARCHAR(200) NOT NULL,
    name_en             VARCHAR(200),
    credit_code         VARCHAR(18),
    contact_person      VARCHAR(100),
    contact_phone       VARCHAR(20),
    contact_email       VARCHAR(200),
    address             TEXT,
    service_scope       JSONB,
    is_active           BOOLEAN DEFAULT TRUE,
    created_by          BIGINT,
    created_at          TIMESTAMP DEFAULT NOW(),
    updated_by          BIGINT,
    updated_at          TIMESTAMP DEFAULT NOW(),
    is_deleted          BOOLEAN DEFAULT FALSE
);
COMMENT ON TABLE supplier_info IS '供应商信息表';
COMMENT ON COLUMN supplier_info.supplier_type IS '运输/仓储/报关/货代/办证，多个用逗号分隔';
COMMENT ON COLUMN supplier_info.service_scope IS '服务范围明细JSON';

-- 9. 供应商价格表
CREATE TABLE supplier_price (
    id                  BIGSERIAL PRIMARY KEY,
    supplier_id         BIGINT NOT NULL REFERENCES supplier_info(id),
    service_type        VARCHAR(50) NOT NULL,
    transport_mode      VARCHAR(50),
    origin              VARCHAR(200),
    destination         VARCHAR(200),
    price_per_unit      DECIMAL(18,4),
    unit_type           VARCHAR(20),
    currency            VARCHAR(10) DEFAULT 'CNY',
    effective_from      DATE,
    effective_to        DATE,
    created_at          TIMESTAMP DEFAULT NOW(),
    updated_at          TIMESTAMP DEFAULT NOW(),
    is_deleted          BOOLEAN DEFAULT FALSE
);
COMMENT ON TABLE supplier_price IS '供应商服务价格表';

-- ============================================================
-- 板块二：商务招商
-- ============================================================

-- 10. 询价单表
CREATE TABLE inquiry_order (
    id                      BIGSERIAL PRIMARY KEY,
    inquiry_no              VARCHAR(32) UNIQUE NOT NULL,
    customer_id             BIGINT NOT NULL REFERENCES customer_info(id),
    inquiry_type            VARCHAR(20) NOT NULL,
    hs_code                 VARCHAR(13),
    product_name            VARCHAR(500),
    product_name_en         VARCHAR(500),
    origin_country          VARCHAR(100),
    destination_country     VARCHAR(100),
    volume                  DECIMAL(10,3),
    weight                  DECIMAL(10,3),
    quantity                INTEGER,
    package_count           INTEGER,
    transport_mode          VARCHAR(50),
    port_of_loading         VARCHAR(100),
    port_of_discharge       VARCHAR(100),
    status                  VARCHAR(20) DEFAULT 'PENDING',
    sales_id                BIGINT REFERENCES system_user(id),
    remark                  TEXT,
    created_by              BIGINT,
    created_at              TIMESTAMP DEFAULT NOW(),
    updated_by              BIGINT,
    updated_at              TIMESTAMP DEFAULT NOW(),
    is_deleted              BOOLEAN DEFAULT FALSE
);
COMMENT ON TABLE inquiry_order IS '询价单主表';
COMMENT ON COLUMN inquiry_order.inquiry_type IS 'IMPORT/EXPORT';
COMMENT ON COLUMN inquiry_order.transport_mode IS '海运/空运/陆运/铁路/快递';
COMMENT ON COLUMN inquiry_order.status IS 'PENDING/QUOTING/QUOTED/CLOSED/CANCELLED';

-- 11. 询价明细表
CREATE TABLE inquiry_detail (
    id                  BIGSERIAL PRIMARY KEY,
    inquiry_id          BIGINT NOT NULL REFERENCES inquiry_order(id),
    segment_type        VARCHAR(50) NOT NULL,
    origin              VARCHAR(200),
    destination         VARCHAR(200),
    volume              DECIMAL(10,3),
    weight              DECIMAL(10,3),
    transport_mode      VARCHAR(50),
    price_amount        DECIMAL(18,2),
    currency            VARCHAR(10) DEFAULT 'CNY',
    supplier_id         BIGINT REFERENCES supplier_info(id),
    operator_id         BIGINT REFERENCES system_user(id),
    quote_content       TEXT,
    is_confirmed        BOOLEAN DEFAULT FALSE,
    confirmed_at        TIMESTAMP,
    created_at          TIMESTAMP DEFAULT NOW(),
    updated_at          TIMESTAMP DEFAULT NOW()
);
COMMENT ON TABLE inquiry_detail IS '询价明细表（按业务段拆分）';
COMMENT ON COLUMN inquiry_detail.segment_type IS '国际段/国内段/报关/仓储/办证';

-- 12. 报价单表
CREATE TABLE quotation (
    id                  BIGSERIAL PRIMARY KEY,
    quotation_no        VARCHAR(32) UNIQUE NOT NULL,
    customer_id         BIGINT NOT NULL REFERENCES customer_info(id),
    inquiry_ids         JSONB,
    total_amount        DECIMAL(18,2),
    currency            VARCHAR(10) DEFAULT 'CNY',
    valid_until         DATE,
    status              VARCHAR(20) DEFAULT 'DRAFT',
    sales_id            BIGINT REFERENCES system_user(id),
    content             JSONB,
    file_url            TEXT,
    created_by          BIGINT,
    created_at          TIMESTAMP DEFAULT NOW(),
    updated_by          BIGINT,
    updated_at          TIMESTAMP DEFAULT NOW(),
    is_deleted          BOOLEAN DEFAULT FALSE
);
COMMENT ON TABLE quotation IS '报价单表';
COMMENT ON COLUMN quotation.inquiry_ids IS '关联询价单编号列表JSON';
COMMENT ON COLUMN quotation.status IS 'DRAFT/SUBMITTED/APPROVED/REJECTED/CONVERTED';
COMMENT ON COLUMN quotation.content IS '报价清单明细JSON';

-- 13. 报价单明细表
CREATE TABLE quotation_item (
    id                  BIGSERIAL PRIMARY KEY,
    quotation_id        BIGINT NOT NULL REFERENCES quotation(id),
    segment_type        VARCHAR(50) NOT NULL,
    item_name           VARCHAR(200),
    description         TEXT,
    unit_price          DECIMAL(18,4),
    quantity            INTEGER,
    total_price         DECIMAL(18,2),
    currency            VARCHAR(10) DEFAULT 'CNY',
    supplier_id         BIGINT REFERENCES supplier_info(id),
    remark              TEXT,
    created_at          TIMESTAMP DEFAULT NOW()
);
COMMENT ON TABLE quotation_item IS '报价单明细表';

-- 14. 销售合同表
CREATE TABLE sales_contract (
    id                  BIGSERIAL PRIMARY KEY,
    contract_no         VARCHAR(32) UNIQUE NOT NULL,
    quotation_id        BIGINT REFERENCES quotation(id),
    customer_id         BIGINT NOT NULL REFERENCES customer_info(id),
    contract_amount     DECIMAL(18,2),
    currency            VARCHAR(10) DEFAULT 'CNY',
    sign_date           DATE,
    effective_date      DATE,
    expiry_date         DATE,
    business_scope      JSONB,
    status              VARCHAR(20) DEFAULT 'DRAFT',
    contract_file_url   TEXT,
    created_by          BIGINT,
    created_at          TIMESTAMP DEFAULT NOW(),
    updated_by          BIGINT,
    updated_at          TIMESTAMP DEFAULT NOW(),
    is_deleted          BOOLEAN DEFAULT FALSE
);
COMMENT ON TABLE sales_contract IS '销售合同表';
COMMENT ON COLUMN sales_contract.business_scope IS '合同包含的业务范围JSON';
COMMENT ON COLUMN sales_contract.status IS 'DRAFT/PENDING_SIGN/SIGNED/EXECUTING/COMPLETED/TERMINATED';

-- ============================================================
-- 板块三：业务操作核心（最核心板块）
-- ============================================================

-- 15. 业务主表（核心枢纽表）★
CREATE TABLE business_order (
    id                      BIGSERIAL PRIMARY KEY,
    business_no             VARCHAR(32) UNIQUE NOT NULL,
    contract_id             BIGINT REFERENCES sales_contract(id),
    customer_id             BIGINT NOT NULL REFERENCES customer_info(id),
    inquiry_ids             JSONB,
    quotation_id            BIGINT REFERENCES quotation(id),
    business_type           VARCHAR(50) NOT NULL,
    product_name            VARCHAR(500),
    product_name_en         VARCHAR(500),
    hs_code                 VARCHAR(13),
    quantity                INTEGER,
    unit                    VARCHAR(20),
    gross_weight            DECIMAL(10,3),
    net_weight              DECIMAL(10,3),
    volume                  DECIMAL(10,3),
    package_count           INTEGER,
    package_type            VARCHAR(50),
    container_type          VARCHAR(50),
    container_no            VARCHAR(100),
    origin_country          VARCHAR(100),
    destination_country     VARCHAR(100),
    port_of_loading         VARCHAR(100),
    port_of_discharge       VARCHAR(100),
    is_agent_purchase       BOOLEAN DEFAULT FALSE,
    need_foreign_exchange   BOOLEAN DEFAULT FALSE,
    need_sales_invoice      BOOLEAN DEFAULT FALSE,
    status                  VARCHAR(30) DEFAULT 'CREATED',
    current_node            VARCHAR(50) DEFAULT 'ORDER_CREATED',
    operator_id             BIGINT REFERENCES system_user(id),
    completed_at            TIMESTAMP,
    is_archived             BOOLEAN DEFAULT FALSE,
    remark                  TEXT,
    created_by              BIGINT,
    created_at              TIMESTAMP DEFAULT NOW(),
    updated_by              BIGINT,
    updated_at              TIMESTAMP DEFAULT NOW(),
    is_deleted              BOOLEAN DEFAULT FALSE
);
COMMENT ON TABLE business_order IS '业务主表（核心枢纽表，所有操作围绕此表展开）★';
COMMENT ON COLUMN business_order.business_type IS 'IMPORT/EXPORT/AGENT_PURCHASE/WAREHOUSE/CERTIFICATE';
COMMENT ON COLUMN business_order.status IS 'CREATED/IN_PROGRESS/PENDING_CONFIRMATION/COMPLETED/ABNORMAL/ARCHIVED';
COMMENT ON COLUMN business_order.current_node IS 'ORDER_CREATED/INQUIRY/QUOTATION/CONTRACT/INTL_TRANSPORT/CUSTOMS/DOMESTIC_TRANSPORT/WAREHOUSE/CERTIFICATE/FINANCE/COMPLETED';

-- 16. 业务时间线表
CREATE TABLE business_timeline (
    id                  BIGSERIAL PRIMARY KEY,
    business_no         VARCHAR(32) NOT NULL REFERENCES business_order(business_no),
    node_type           VARCHAR(50) NOT NULL,
    node_status         VARCHAR(30) DEFAULT 'PENDING',
    operator_id         BIGINT REFERENCES system_user(id),
    operator_name       VARCHAR(100),
    comment             TEXT,
    metadata            JSONB,
    created_at          TIMESTAMP DEFAULT NOW()
);
COMMENT ON TABLE business_timeline IS '业务节点时间线表';
COMMENT ON COLUMN business_timeline.node_type IS 'ORDER_CREATED/INQUIRY/QUOTATION/CONTRACT/INTL_TRANSPORT/INTL_TRUCKING/CUSTOMS/DOMESTIC_TRANSPORT/WAREHOUSE/CERTIFICATE/FINANCE/COMPLETED';
COMMENT ON COLUMN business_timeline.node_status IS 'PENDING/IN_PROGRESS/COMPLETED/ABNORMAL';

-- 17. 国际段运输表
CREATE TABLE international_transport (
    id                      BIGSERIAL PRIMARY KEY,
    business_no             VARCHAR(32) NOT NULL REFERENCES business_order(business_no),
    transport_no            VARCHAR(100),
    carrier                 VARCHAR(200),
    vessel_name             VARCHAR(200),
    voyage_no               VARCHAR(50),
    flight_no               VARCHAR(50),
    container_type          VARCHAR(50),
    container_no            VARCHAR(100),
    seal_no                 VARCHAR(50),
    port_of_loading         VARCHAR(100),
    port_of_discharge       VARCHAR(100),
    etd                     DATE,
    eta                     DATE,
    actual_etd              DATE,
    actual_eta              DATE,
    freight_charge          DECIMAL(18,2),
    freight_currency        VARCHAR(10) DEFAULT 'CNY',
    local_charge            DECIMAL(18,2),
    other_charge            DECIMAL(18,2),
    is_freight_confirmed    BOOLEAN DEFAULT FALSE,
    freight_confirmed_at    TIMESTAMP,
    supplier_id             BIGINT REFERENCES supplier_info(id),
    status                  VARCHAR(30) DEFAULT 'PENDING',
    created_by              BIGINT,
    created_at              TIMESTAMP DEFAULT NOW(),
    updated_by              BIGINT,
    updated_at              TIMESTAMP DEFAULT NOW(),
    is_deleted              BOOLEAN DEFAULT FALSE
);
COMMENT ON TABLE international_transport IS '国际段运输表';
COMMENT ON COLUMN international_transport.transport_no IS '运单号/BL号/空运提单号';
COMMENT ON COLUMN international_transport.status IS 'PENDING/BOOKED/SHIPPED/ARRIVED/ABNORMAL';

-- 18. 国际段内陆运输表
CREATE TABLE international_trucking (
    id                  BIGSERIAL PRIMARY KEY,
    business_no         VARCHAR(32) NOT NULL REFERENCES business_order(business_no),
    transport_type      VARCHAR(20) DEFAULT 'TRUCK',
    pickup_address      TEXT,
    pickup_contact      VARCHAR(100),
    pickup_phone        VARCHAR(20),
    vehicle_plate       VARCHAR(20),
    driver_name         VARCHAR(100),
    driver_phone        VARCHAR(20),
    pickup_time         TIMESTAMP,
    delivery_address    TEXT,
    delivery_contact    VARCHAR(100),
    delivery_time       TIMESTAMP,
    estimated_fee       DECIMAL(18,2),
    actual_fee          DECIMAL(18,2),
    currency            VARCHAR(10) DEFAULT 'CNY',
    is_confirmed        BOOLEAN DEFAULT FALSE,
    supplier_id         BIGINT REFERENCES supplier_info(id),
    status              VARCHAR(20) DEFAULT 'PENDING',
    created_by          BIGINT,
    created_at          TIMESTAMP DEFAULT NOW(),
    updated_by          BIGINT,
    updated_at          TIMESTAMP DEFAULT NOW(),
    is_deleted          BOOLEAN DEFAULT FALSE
);
COMMENT ON TABLE international_trucking IS '国际段内陆运输表（海外端提货/送货）';

-- 19. 报关单主表
CREATE TABLE customs_declaration (
    id                      BIGSERIAL PRIMARY KEY,
    business_no             VARCHAR(32) NOT NULL REFERENCES business_order(business_no),
    declaration_no          VARCHAR(50),
    customs_type            VARCHAR(20) NOT NULL,
    port                    VARCHAR(100),
    transport_mode          VARCHAR(50),
    transport_no            VARCHAR(100),
    gross_weight            DECIMAL(10,3),
    net_weight              DECIMAL(10,3),
    package_count           INTEGER,
    package_type            VARCHAR(50),
    container_no            VARCHAR(200),
    declared_amount         DECIMAL(18,2),
    declared_currency       VARCHAR(10) DEFAULT 'CNY',
    tax_amount              DECIMAL(18,2),
    duty_amount             DECIMAL(18,2),
    vat_amount              DECIMAL(18,2),
    tax_payment_status      VARCHAR(20) DEFAULT 'PENDING',
    tax_confirmation_sent   TIMESTAMP,
    tax_confirmed_at        TIMESTAMP,
    tax_pdf_url             TEXT,
    declaration_pdf_url     TEXT,
    customs_status           VARCHAR(30) DEFAULT 'PENDING',
    customs_callback_data   JSONB,
    is_synced_to_cloud      BOOLEAN DEFAULT FALSE,
    synced_at               TIMESTAMP,
    created_by              BIGINT,
    created_at              TIMESTAMP DEFAULT NOW(),
    updated_by              BIGINT,
    updated_at              TIMESTAMP DEFAULT NOW(),
    is_deleted              BOOLEAN DEFAULT FALSE
);
COMMENT ON TABLE customs_declaration IS '报关单主表';
COMMENT ON COLUMN customs_declaration.customs_type IS 'IMPORT_CUSTOMS/EXPORT_CUSTOMS';
COMMENT ON COLUMN customs_declaration.tax_payment_status IS 'PENDING/CONFIRMED/PAID';
COMMENT ON COLUMN customs_declaration.customs_status IS 'PENDING/SUBMITTED/UNDER_REVIEW/RELEASED/ABNORMAL';

-- 20. 报关单表体（明细）
CREATE TABLE customs_declaration_item (
    id                  BIGSERIAL PRIMARY KEY,
    declaration_id      BIGINT NOT NULL REFERENCES customs_declaration(id),
    seq_no              INTEGER NOT NULL,
    hs_code             VARCHAR(13),
    product_name        VARCHAR(500),
    product_name_en     VARCHAR(500),
    specification       VARCHAR(500),
    quantity            INTEGER,
    unit                VARCHAR(20),
    unit_price          DECIMAL(18,4),
    total_price         DECIMAL(18,2),
    currency            VARCHAR(10) DEFAULT 'CNY',
    origin_country      VARCHAR(100),
    destination_country VARCHAR(100),
    net_weight          DECIMAL(10,3),
    gross_weight        DECIMAL(10,3),
    created_at          TIMESTAMP DEFAULT NOW()
);
COMMENT ON TABLE customs_declaration_item IS '报关单表体明细';

-- 21. 国内运输表
CREATE TABLE domestic_transport (
    id                  BIGSERIAL PRIMARY KEY,
    business_no         VARCHAR(32) NOT NULL REFERENCES business_order(business_no),
    transport_type      VARCHAR(20) DEFAULT 'TRUCK',
    vehicle_plate       VARCHAR(20),
    vehicle_type        VARCHAR(50),
    driver_name         VARCHAR(100),
    driver_phone        VARCHAR(20),
    pickup_address      TEXT,
    pickup_contact      VARCHAR(100),
    pickup_phone        VARCHAR(20),
    pickup_time         TIMESTAMP,
    delivery_address    TEXT,
    delivery_contact    VARCHAR(100),
    delivery_phone      VARCHAR(20),
    delivery_time       TIMESTAMP,
    package_count       INTEGER,
    weight              DECIMAL(10,3),
    estimated_fee       DECIMAL(18,2),
    actual_fee          DECIMAL(18,2),
    currency            VARCHAR(10) DEFAULT 'CNY',
    is_collection       BOOLEAN DEFAULT FALSE,
    collection_amount   DECIMAL(18,2),
    is_confirmed        BOOLEAN DEFAULT FALSE,
    pod_url             TEXT,
    cargo_photo_urls    JSONB,
    abnormal_photos     JSONB,
    abnormal_desc       TEXT,
    supplier_id         BIGINT REFERENCES supplier_info(id),
    status              VARCHAR(20) DEFAULT 'PENDING',
    created_by          BIGINT,
    created_at          TIMESTAMP DEFAULT NOW(),
    updated_by          BIGINT,
    updated_at          TIMESTAMP DEFAULT NOW(),
    is_deleted          BOOLEAN DEFAULT FALSE
);
COMMENT ON TABLE domestic_transport IS '国内运输表';
COMMENT ON COLUMN domestic_transport.is_collection IS '是否代收代付';
COMMENT ON COLUMN domestic_transport.status IS 'PENDING/DISPATCHED/PICKED_UP/IN_TRANSIT/DELIVERED/ABNORMAL';

-- 22. 仓储记录表
CREATE TABLE warehouse_record (
    id                  BIGSERIAL PRIMARY KEY,
    business_no         VARCHAR(32) NOT NULL REFERENCES business_order(business_no),
    warehouse_id        BIGINT REFERENCES supplier_info(id),
    operation_type      VARCHAR(20) NOT NULL,
    product_name        VARCHAR(500),
    hs_code             VARCHAR(13),
    quantity            INTEGER,
    unit                VARCHAR(20),
    weight              DECIMAL(10,3),
    volume              DECIMAL(10,3),
    in_date             TIMESTAMP,
    out_date            TIMESTAMP,
    storage_days        INTEGER,
    inbound_fee         DECIMAL(18,2) DEFAULT 0,
    outbound_fee        DECIMAL(18,2) DEFAULT 0,
    storage_fee         DECIMAL(18,2) DEFAULT 0,
    labeling_fee        DECIMAL(18,2) DEFAULT 0,
    pallet_fee          DECIMAL(18,2) DEFAULT 0,
    other_fee           DECIMAL(18,2) DEFAULT 0,
    total_fee           DECIMAL(18,2) DEFAULT 0,
    currency            VARCHAR(10) DEFAULT 'CNY',
    created_by          BIGINT,
    created_at          TIMESTAMP DEFAULT NOW(),
    updated_by          BIGINT,
    updated_at          TIMESTAMP DEFAULT NOW(),
    is_deleted          BOOLEAN DEFAULT FALSE
);
COMMENT ON TABLE warehouse_record IS '仓储记录表';
COMMENT ON COLUMN warehouse_record.operation_type IS 'IN/OUT/STORAGE';

-- 23. 库存表
CREATE TABLE inventory (
    id                  BIGSERIAL PRIMARY KEY,
    warehouse_id        BIGINT NOT NULL REFERENCES supplier_info(id),
    business_no         VARCHAR(32),
    product_name        VARCHAR(500),
    hs_code             VARCHAR(13),
    quantity            INTEGER DEFAULT 0,
    available_quantity  INTEGER DEFAULT 0,
    locked_quantity     INTEGER DEFAULT 0,
    unit                VARCHAR(20),
    location_code       VARCHAR(100),
    last_in_date        TIMESTAMP,
    last_out_date       TIMESTAMP,
    created_at          TIMESTAMP DEFAULT NOW(),
    updated_at          TIMESTAMP DEFAULT NOW(),
    is_deleted          BOOLEAN DEFAULT FALSE
);
COMMENT ON TABLE inventory IS '库存表';

-- 24. 办证记录表
CREATE TABLE certificate_record (
    id                  BIGSERIAL PRIMARY KEY,
    business_no         VARCHAR(32) NOT NULL REFERENCES business_order(business_no),
    certificate_type    VARCHAR(50) NOT NULL,
    certificate_no      VARCHAR(100),
    apply_date          DATE,
    issue_date          DATE,
    expiry_date         DATE,
    issuing_authority   VARCHAR(200),
    is_verified         BOOLEAN DEFAULT FALSE,
    verified_date       DATE,
    match_business_no   VARCHAR(32),
    certificate_url     TEXT,
    status              VARCHAR(20) DEFAULT 'PENDING',
    created_by          BIGINT,
    created_at          TIMESTAMP DEFAULT NOW(),
    updated_by          BIGINT,
    updated_at          TIMESTAMP DEFAULT NOW(),
    is_deleted          BOOLEAN DEFAULT FALSE
);
COMMENT ON TABLE certificate_record IS '办证记录表';
COMMENT ON COLUMN certificate_record.certificate_type IS '原产地证/商检证/熏蒸证/食品证/化妆品证/其他许可证';
COMMENT ON COLUMN certificate_record.match_business_no IS '匹配的业务编号（一证多用）';

-- 25. 文档附件表（通用）
CREATE TABLE attachment (
    id                  BIGSERIAL PRIMARY KEY,
    business_no         VARCHAR(32) NOT NULL,
    attachment_type     VARCHAR(50),
    category            VARCHAR(50),
    file_name           VARCHAR(500) NOT NULL,
    file_size           BIGINT,
    file_url            TEXT NOT NULL,
    product_name        VARCHAR(500),
    tags                JSONB,
    uploaded_by         BIGINT REFERENCES system_user(id),
    uploaded_at         TIMESTAMP DEFAULT NOW(),
    is_deleted          BOOLEAN DEFAULT FALSE
);
COMMENT ON TABLE attachment IS '文档附件通用表';
COMMENT ON COLUMN attachment.attachment_type IS 'PDF/IMAGE/EXCEL/WORD';
COMMENT ON COLUMN attachment.category IS '发票/箱单/合同/报关单/税单/签收单/照片/其他';
COMMENT ON COLUMN attachment.product_name IS '自动分类的品名';

-- ============================================================
-- 板块四：财务管理
-- ============================================================

-- 26. 应收记录表
CREATE TABLE accounts_receivable (
    id                  BIGSERIAL PRIMARY KEY,
    business_no         VARCHAR(32) NOT NULL REFERENCES business_order(business_no),
    ar_no               VARCHAR(32) UNIQUE NOT NULL,
    customer_id         BIGINT NOT NULL REFERENCES customer_info(id),
    fee_type            VARCHAR(50) NOT NULL,
    fee_description     VARCHAR(500),
    amount              DECIMAL(18,2) NOT NULL,
    currency            VARCHAR(10) DEFAULT 'CNY',
    contract_price      DECIMAL(18,2),
    quotation_price     DECIMAL(18,2),
    status              VARCHAR(30) DEFAULT 'PENDING_ENTRY',
    invoice_no          VARCHAR(50),
    invoice_url         TEXT,
    invoiced_at         TIMESTAMP,
    collected_amount    DECIMAL(18,2) DEFAULT 0,
    collected_at        TIMESTAMP,
    is_collection_copy  BOOLEAN DEFAULT FALSE,
    source_ap_id        BIGINT,
    created_by          BIGINT,
    created_at          TIMESTAMP DEFAULT NOW(),
    updated_by          BIGINT,
    updated_at          TIMESTAMP DEFAULT NOW(),
    is_deleted          BOOLEAN DEFAULT FALSE
);
COMMENT ON TABLE accounts_receivable IS '应收记录表';
COMMENT ON COLUMN accounts_receivable.fee_type IS '运费/报关费/仓储费/办证费/服务费/代收代付';
COMMENT ON COLUMN accounts_receivable.status IS 'PENDING_ENTRY/PENDING_REVIEW/REVIEWED/INVOICED/COLLECTED/COMPLETED';
COMMENT ON COLUMN accounts_receivable.is_collection_copy IS '是否一键复制自应付（代收代付）';

-- 27. 应付记录表
CREATE TABLE accounts_payable (
    id                  BIGSERIAL PRIMARY KEY,
    business_no         VARCHAR(32) NOT NULL REFERENCES business_order(business_no),
    ap_no               VARCHAR(32) UNIQUE NOT NULL,
    supplier_id         BIGINT NOT NULL REFERENCES supplier_info(id),
    fee_type            VARCHAR(50) NOT NULL,
    fee_description     VARCHAR(500),
    amount              DECIMAL(18,2) NOT NULL,
    currency            VARCHAR(10) DEFAULT 'CNY',
    contract_price      DECIMAL(18,2),
    is_collection       BOOLEAN DEFAULT FALSE,
    collection_source_ap_id BIGINT,
    status              VARCHAR(30) DEFAULT 'PENDING_ENTRY',
    invoice_no          VARCHAR(50),
    invoice_url         TEXT,
    invoiced_at         TIMESTAMP,
    paid_amount         DECIMAL(18,2) DEFAULT 0,
    paid_at             TIMESTAMP,
    created_by          BIGINT,
    created_at          TIMESTAMP DEFAULT NOW(),
    updated_by          BIGINT,
    updated_at          TIMESTAMP DEFAULT NOW(),
    is_deleted          BOOLEAN DEFAULT FALSE
);
COMMENT ON TABLE accounts_payable IS '应付记录表';
COMMENT ON COLUMN accounts_payable.is_collection IS '是否代收代付费用';
COMMENT ON COLUMN accounts_payable.status IS 'PENDING_ENTRY/PENDING_REVIEW/REVIEWED/INVOICED/PAID/COMPLETED';

-- 28. 结付汇记录表
CREATE TABLE foreign_exchange (
    id                  BIGSERIAL PRIMARY KEY,
    business_no         VARCHAR(32) NOT NULL REFERENCES business_order(business_no),
    exchange_type       VARCHAR(20) NOT NULL,
    foreign_amount      DECIMAL(18,2) NOT NULL,
    foreign_currency    VARCHAR(10) NOT NULL,
    exchange_rate       DECIMAL(10,6),
    cny_amount          DECIMAL(18,2),
    bank_reference      VARCHAR(100),
    exchange_date       DATE,
    status              VARCHAR(20) DEFAULT 'PENDING',
    created_by          BIGINT,
    created_at          TIMESTAMP DEFAULT NOW(),
    updated_by          BIGINT,
    updated_at          TIMESTAMP DEFAULT NOW(),
    is_deleted          BOOLEAN DEFAULT FALSE
);
COMMENT ON TABLE foreign_exchange IS '结付汇记录表';
COMMENT ON COLUMN foreign_exchange.exchange_type IS 'SETTLEMENT(结汇)/PAYMENT(付汇)';

-- 29. 开票记录表
CREATE TABLE invoice_record (
    id                  BIGSERIAL PRIMARY KEY,
    invoice_no          VARCHAR(50) UNIQUE NOT NULL,
    invoice_type        VARCHAR(20) NOT NULL,
    business_no         VARCHAR(32),
    related_nos         JSONB,
    customer_id         BIGINT REFERENCES customer_info(id),
    supplier_id         BIGINT REFERENCES supplier_info(id),
    invoice_amount      DECIMAL(18,2) NOT NULL,
    currency            VARCHAR(10) DEFAULT 'CNY',
    invoice_date        DATE,
    invoice_url         TEXT,
    is_synced_to_kingdee BOOLEAN DEFAULT FALSE,
    synced_at           TIMESTAMP,
    created_by          BIGINT,
    created_at          TIMESTAMP DEFAULT NOW(),
    updated_by          BIGINT,
    updated_at          TIMESTAMP DEFAULT NOW(),
    is_deleted          BOOLEAN DEFAULT FALSE
);
COMMENT ON TABLE invoice_record IS '开票记录表';
COMMENT ON COLUMN invoice_record.invoice_type IS 'SALES_INVOICE(销售发票)/PURCHASE_INVOICE(采购发票)';
COMMENT ON COLUMN invoice_record.related_nos IS '关联的应收/应付编号JSON';

-- ============================================================
-- 板块五：通知与消息
-- ============================================================

-- 30. 消息通知表
CREATE TABLE notification (
    id                  BIGSERIAL PRIMARY KEY,
    recipient_id        BIGINT REFERENCES system_user(id),
    recipient_type      VARCHAR(50),
    notify_channel      VARCHAR(50),
    title               VARCHAR(200),
    content             TEXT,
    business_no         VARCHAR(32),
    notify_data         JSONB,
    is_read             BOOLEAN DEFAULT FALSE,
    is_sent             BOOLEAN DEFAULT FALSE,
    sent_at             TIMESTAMP,
    read_at             TIMESTAMP,
    error_message       TEXT,
    retry_count         INTEGER DEFAULT 0,
    created_at          TIMESTAMP DEFAULT NOW()
);
COMMENT ON TABLE notification IS '消息通知表';
COMMENT ON COLUMN notification.recipient_type IS 'CUSTOMER/SUPPLIER/OPERATOR/FINANCE/MANAGER';
COMMENT ON COLUMN notification.notify_channel IS 'SMS/WECHAT/EMAIL/WECHAT_WORK/SYSTEM';

-- 31. 客户满意度调查表
CREATE TABLE satisfaction_survey (
    id                  BIGSERIAL PRIMARY KEY,
    customer_id         BIGINT NOT NULL REFERENCES customer_info(id),
    business_no         VARCHAR(32) NOT NULL,
    survey_content      JSONB,
    response_text       TEXT,
    rating              INTEGER,
    responded_at        TIMESTAMP,
    sent_at             TIMESTAMP,
    status              VARCHAR(20) DEFAULT 'PENDING',
    created_by          BIGINT,
    created_at          TIMESTAMP DEFAULT NOW(),
    updated_at          TIMESTAMP DEFAULT NOW()
);
COMMENT ON TABLE satisfaction_survey IS '客户满意度调查表';
COMMENT ON COLUMN satisfaction_survey.status IS 'PENDING/SENT/RESPONDED/EXPIRED';

-- ============================================================
-- 板块六：系统配置与日志
-- ============================================================

-- 32. 操作审计日志表
CREATE TABLE audit_log (
    id                  BIGSERIAL PRIMARY KEY,
    user_id             BIGINT REFERENCES system_user(id),
    username            VARCHAR(100),
    action              VARCHAR(50) NOT NULL,
    target_type         VARCHAR(50),
    target_id           VARCHAR(100),
    business_no         VARCHAR(32),
    detail              JSONB,
    ip_address          VARCHAR(50),
    user_agent          VARCHAR(500),
    created_at          TIMESTAMP DEFAULT NOW()
);
COMMENT ON TABLE audit_log IS '操作审计日志表';

-- 33. 系统配置表
CREATE TABLE system_config (
    id                  BIGSERIAL PRIMARY KEY,
    config_key          VARCHAR(100) UNIQUE NOT NULL,
    config_value        TEXT,
    config_type         VARCHAR(50),
    description         VARCHAR(500),
    created_at          TIMESTAMP DEFAULT NOW(),
    updated_at          TIMESTAMP DEFAULT NOW()
);
COMMENT ON TABLE system_config IS '系统配置表';

-- 34. 每日提醒配置表
CREATE TABLE reminder_config (
    id                  BIGSERIAL PRIMARY KEY,
    user_id             BIGINT NOT NULL REFERENCES system_user(id),
    remind_type         VARCHAR(50) NOT NULL,
    remind_rule         JSONB,
    is_enabled          BOOLEAN DEFAULT TRUE,
    created_at          TIMESTAMP DEFAULT NOW(),
    updated_at          TIMESTAMP DEFAULT NOW()
);
COMMENT ON TABLE reminder_config IS '每日提醒配置表';

-- ============================================================
-- 板块七：外接系统集成
-- ============================================================

-- 35. 外接系统配置表
CREATE TABLE external_system_config (
    id                  BIGSERIAL PRIMARY KEY,
    system_code         VARCHAR(50) UNIQUE NOT NULL,
    system_name         VARCHAR(100) NOT NULL,
    api_base_url        VARCHAR(500),
    api_key             TEXT,
    api_secret          TEXT,
    webhook_url         VARCHAR(500),
    is_enabled          BOOLEAN DEFAULT TRUE,
    config_data         JSONB,
    created_at          TIMESTAMP DEFAULT NOW(),
    updated_at          TIMESTAMP DEFAULT NOW()
);
COMMENT ON TABLE external_system_config IS '外接系统配置表';
COMMENT ON COLUMN external_system_config.system_code IS 'CLOUD_CUSTOMS/KINGDEE/AI_BOT/WECHAT_WORK/SMS';

-- 36. 外接系统同步日志表
CREATE TABLE integration_sync_log (
    id                  BIGSERIAL PRIMARY KEY,
    system_code         VARCHAR(50) NOT NULL,
    sync_type           VARCHAR(50) NOT NULL,
    business_no         VARCHAR(32),
    request_data        JSONB,
    response_data       JSONB,
    status              VARCHAR(20) DEFAULT 'PENDING',
    error_message       TEXT,
    retry_count         INTEGER DEFAULT 0,
    synced_at           TIMESTAMP,
    created_at          TIMESTAMP DEFAULT NOW()
);
COMMENT ON TABLE integration_sync_log IS '外接系统同步日志表';

-- 37. AI采集数据表
CREATE TABLE ai_collected_data (
    id                  BIGSERIAL PRIMARY KEY,
    data_type           VARCHAR(50) NOT NULL,
    data_content        JSONB NOT NULL,
    source              VARCHAR(200),
    effective_date      DATE,
    expiry_date         DATE,
    is_active           BOOLEAN DEFAULT TRUE,
    created_at          TIMESTAMP DEFAULT NOW()
);
COMMENT ON TABLE ai_collected_data IS 'AI采集数据表（运价/船期/汇率）';
COMMENT ON COLUMN ai_collected_data.data_type IS 'FREIGHT_RATE/SHIPPING_SCHEDULE/EXCHANGE_RATE';

-- ============================================================
-- 索引创建
-- ============================================================

-- 业务主表关键索引
CREATE INDEX idx_business_order_customer ON business_order(customer_id);
CREATE INDEX idx_business_order_status ON business_order(status);
CREATE INDEX idx_business_order_current_node ON business_order(current_node);
CREATE INDEX idx_business_order_operator ON business_order(operator_id);
CREATE INDEX idx_business_order_created_at ON business_order(created_at);
CREATE INDEX idx_business_order_business_type ON business_order(business_type);

-- 时间线索引
CREATE INDEX idx_timeline_business_no ON business_timeline(business_no);
CREATE INDEX idx_timeline_node_type ON business_timeline(node_type);
CREATE INDEX idx_timeline_created_at ON business_timeline(created_at);

-- 各业务子表索引
CREATE INDEX idx_intl_transport_business ON international_transport(business_no);
CREATE INDEX idx_domestic_transport_business ON domestic_transport(business_no);
CREATE INDEX idx_customs_declaration_business ON customs_declaration(business_no);
CREATE INDEX idx_warehouse_record_business ON warehouse_record(business_no);
CREATE INDEX idx_certificate_record_business ON certificate_record(business_no);

-- 财务表索引
CREATE INDEX idx_ar_business_no ON accounts_receivable(business_no);
CREATE INDEX idx_ar_status ON accounts_receivable(status);
CREATE INDEX idx_ar_customer ON accounts_receivable(customer_id);
CREATE INDEX idx_ap_business_no ON accounts_payable(business_no);
CREATE INDEX idx_ap_status ON accounts_payable(status);
CREATE INDEX idx_ap_supplier ON accounts_payable(supplier_id);

-- 附件索引
CREATE INDEX idx_attachment_business_no ON attachment(business_no);
CREATE INDEX idx_attachment_category ON attachment(category);

-- 通知索引
CREATE INDEX idx_notification_recipient ON notification(recipient_id);
CREATE INDEX idx_notification_business_no ON notification(business_no);
CREATE INDEX idx_notification_is_read ON notification(is_read);

-- 客户索引
CREATE INDEX idx_customer_customs_code ON customer_info(customs_code);
CREATE INDEX idx_customer_credit_code ON customer_info(credit_code);

-- 海关信息索引
CREATE INDEX idx_customs_info_hs_code ON customs_info(hs_code);
CREATE INDEX idx_customs_info_origin ON customs_info(origin_country);

-- 询价/报价索引
CREATE INDEX idx_inquiry_customer ON inquiry_order(customer_id);
CREATE INDEX idx_inquiry_status ON inquiry_order(status);
CREATE INDEX idx_quotation_customer ON quotation(customer_id);
CREATE INDEX idx_contract_customer ON sales_contract(customer_id);
CREATE INDEX idx_contract_status ON sales_contract(status);

-- 审计日志索引
CREATE INDEX idx_audit_log_user ON audit_log(user_id);
CREATE INDEX idx_audit_log_business_no ON audit_log(business_no);
CREATE INDEX idx_audit_log_created_at ON audit_log(created_at);

-- ============================================================
-- 告终
-- ============================================================
