# Chuanliang Supply Chain System — Architecture Overview

## 1. System Overview

The Chuanliang Supply Chain System is a comprehensive platform for managing cross-border trade operations, encompassing customer and supplier management, product inquiries, quotations, contracts, business order processing, logistics coordination, customs clearance, warehouse management, financial accounting, and document generation.

The system follows a **modular monolith** architecture built with FastAPI. Each business domain is organized as an independent Python package within the single deployable application, communicating internally through direct service calls and externally through REST APIs and asynchronous messaging.

## 2. Technology Stack

| Layer              | Technology                           | Version      |
|--------------------|--------------------------------------|--------------|
| Language           | Python                               | 3.12         |
| Web Framework      | FastAPI                              | 0.115        |
| ORM                | SQLAlchemy 2.0 (async)               | 2.0.36       |
| Database           | PostgreSQL                           | 15           |
| Cache / Session    | Redis                                | 7            |
| Message Broker     | RabbitMQ (Celery)                    | 3.12         |
| Object Storage     | MinIO (S3-compatible)                | Latest       |
| Search Engine      | Elasticsearch                        | 8            |
| Database Migration | Alembic                              | 1.14         |
| Data Validation    | Pydantic v2                          | 2.10         |
| Authentication     | JWT (python-jose) + bcrypt           | —            |
| Password Hashing   | bcrypt                               | 4.x          |
| Async Tasks        | Celery                               | 5.4          |
| Structured Logging | structlog                            | 24.4         |
| Container Runtime  | Docker / Docker Compose              | —            |
| Frontend           | React 18 + TypeScript + Vite + Ant Design Pro | —    |

## 3. Application Modules and Responsibilities

### 3.1 Auth (`app/auth`)
- **Purpose**: Authentication and user management.
- **Responsibilities**: JWT token issuance and refresh, Redis-based session management, password hashing (bcrypt), user CRUD, role management, concurrent session limiting, token blacklisting.

### 3.2 Customer (`app/customer`)
- **Responsibilities**: Customer CRUD, supplier management, customer finance info, delivery addresses, special requirements, customs HS code database (CustomsInfo).

### 3.3 Inquiry (`app/inquiry`)
- **Responsibilities**: Product inquiry management, inquiry detail segments, supplier quotation collection, quotation items, sales contract generation and lifecycle management.

### 3.4 Operation (`app/operation`)
- **Responsibilities**: Business order processing (central hub table `business_order`), international transport (shipping/air), international trucking, domestic transport, customs declarations and tax management, warehouse records and inventory tracking, product certificates and attestations, file attachments.

### 3.5 Finance (`app/finance`)
- **Responsibilities**: Accounts receivable (AR), accounts payable (AP), AR↔AP one-key copy, settlement summary, foreign exchange records, invoice generation and management, price deviation warnings, state-machine-governed status transitions.

### 3.6 Notification (`app/notification`)
- **Responsibilities**: Multi-channel notifications (SMS/WeChat/Email/WeChat Work/System), notification templates, read/unread tracking, satisfaction surveys.

### 3.7 Document (`app/document`)
- **Responsibilities**: Document management, template-based document generation.

### 3.8 Analytics (`app/analytics`)
- **Responsibilities**: Business dashboards, operational metrics, trend analysis.

### 3.9 Integration (`app/integration`)
- **Responsibilities**: External system connection configuration, data synchronization logs, webhook management, AI-collected data (freight rates, shipping schedules, exchange rates).

### 3.10 Shared (`app/shared`)
- **Purpose**: Cross-cutting infrastructure.
- **Responsibilities**: Database engine and session factory, Redis client (singleton), JWT security and auth dependency, base ORM model with TimestampMixin / SoftDeleteMixin / AuditMixin, generic async CRUD repository with pagination, unified API response schema (ApiResponse / PageResult), exception hierarchy and global handlers, pagination dependency, business status enums, anti-crawl middleware (5-layer bot detection), data masking (5-level, role-based), structured JSON logging (structlog).

## 4. Project Structure

```
backend_python/
├── app/
│   ├── main.py              # FastAPI application factory, lifespan, router mounting
│   ├── config.py            # Pydantic Settings from env vars
│   ├── middleware.py         # CORS, security headers, anti-crawl, request ID, logging
│   ├── shared/              # Shared infrastructure
│   │   ├── base_model.py    # Base, TimestampMixin, SoftDeleteMixin, AuditMixin, BaseModel
│   │   ├── base_repository.py # Generic async CRUD with soft-delete + pagination
│   │   ├── base_schema.py   # ApiResponse[T], PageResult[T]
│   │   ├── db.py            # Async SQLAlchemy engine + session factory + get_db dependency
│   │   ├── redis.py         # Async Redis client singleton
│   │   ├── security.py      # JWT encode/decode, bcrypt hashing, get_current_user, require_role
│   │   ├── session.py       # Redis-backed session manager (blacklist, concurrent limiting, IP check)
│   │   ├── pagination.py    # PaginationParams dependency
│   │   ├── enums.py         # BusinessStatus, FinanceStatus, RoleType, FeeType, etc.
│   │   ├── exceptions.py    # AppException hierarchy
│   │   ├── exception_handlers.py  # Global FastAPI exception → JSON response mapping
│   │   ├── anti_crawl.py    # 5-layer bot detection middleware
│   │   ├── data_mask.py     # 5-level role-based data masking
│   │   └── structured_logging.py  # structlog configuration
│   ├── auth/                # Authentication & user management
│   ├── customer/            # Customer & supplier management
│   ├── inquiry/             # Inquiry, quotation, contract
│   ├── operation/           # Business orders, transport, customs, warehouse, certificates
│   ├── finance/             # AR, AP, settlement, forex, invoices
│   ├── notification/        # Notifications, satisfaction surveys
│   ├── document/            # Document management
│   ├── integration/         # External system integration
│   └── analytics/           # Analytics & reporting
├── tests/
│   ├── conftest.py          # Async test fixtures (DB engine, session, HTTP client)
│   ├── test_auth/
│   ├── test_customer/
│   ├── test_finance/
│   ├── test_operation/
│   ├── test_security/
│   └── test_shared/
├── alembic/                 # Database migrations
│   ├── env.py
│   └── versions/
├── scripts/seed_data.py     # Demo data seeder
└── requirements.txt
```

## 5. Database Design Principles

### 5.1 Single Database with Logical Domain Separation
All business domains share a single PostgreSQL database. Domain boundaries are enforced at the application layer — services access only their own repositories. Cross-domain data access goes through service calls, not direct table joins.

### 5.2 Naming Conventions
- Table names: lowercase, snake_case, singular (e.g., `business_order`, `customer_info`, `accounts_receivable`).
- Column names: lowercase, snake_case.
- Primary keys: `id` of type `BIGINT` with autoincrement.
- Foreign keys: descriptive names (e.g., `customer_id`, `supplier_id`, `business_no`).
- Audit columns: Every business table includes `created_at`, `updated_at` (via `TimestampMixin`), `is_deleted` (via `SoftDeleteMixin`), `created_by`, `updated_by` (via `AuditMixin`).

### 5.3 Data Types
- Monetary amounts: `NUMERIC(18, 2)` or `NUMERIC(18, 4)` for precision.
- Dates: `DATE` or `TIMESTAMPTZ` with explicit timezone handling.
- Enumerations: Stored as `VARCHAR` with application-level enum mapping.
- Soft deletes: `is_deleted BOOLEAN DEFAULT FALSE` convention.
- JSON data: `JSONB` for flexible fields.

### 5.4 Indexing Strategy
- Primary key indexes (automatic).
- Unique indexes on business number columns (`business_no`, `ar_no`, `ap_no`, etc.).
- Foreign key columns indexed for join performance.
- Status columns indexed for common filtering.

## 6. API Design Conventions

### 6.1 URL Structure
```
{host}:{port}/api/v1/{resource}[/{identifier}][/{sub-resource}]
```

### 6.2 HTTP Methods
| Method | Usage                              |
|--------|------------------------------------|
| GET    | Retrieve resource(s)               |
| POST   | Create a new resource              |
| PUT    | Full update of an existing resource|
| DELETE | Soft-delete a resource             |

### 6.3 Unified Response Format
```json
{
  "code": 200,
  "message": "Success",
  "data": { ... },
  "timestamp": 1717545600000
}
```

### 6.4 Paginated Responses
```json
{
  "code": 200,
  "message": "Success",
  "data": {
    "content": [ ... ],
    "page": 0,
    "size": 20,
    "totalElements": 156,
    "totalPages": 8
  },
  "timestamp": 1717545600000
}
```

### 6.5 Authentication
All API requests (except `/api/v1/auth/login`, `/api/v1/auth/register`, `/api/v1/health`) require a JWT Bearer token in the `Authorization` header. Token validation includes:
1. JWT signature and expiry verification (python-jose)
2. Token type check (must be "access", not "refresh")
3. Redis session existence check (revoked tokens are blacklisted)
4. User existence and active status check in database

## 7. Key Architectural Decisions

### 7.1 Modular Monolith over Microservices
The system is built as a single deployable FastAPI application with clear module boundaries. Each domain (`auth`, `customer`, `inquiry`, `operation`, `finance`, etc.) is a self-contained Python package with its own models, repositories, services, schemas, and router. This provides the organizational benefits of microservices without the operational complexity of distributed systems.

### 7.2 Async SQLAlchemy 2.0
All database access uses SQLAlchemy 2.0's async API with asyncpg driver. The `get_db` dependency yields an async session that auto-commits on success and rolls back on exception.

### 7.3 Redis-Backed Session Management
On top of stateless JWT, Redis tracks active sessions to enable:
- Token blacklisting on logout
- Concurrent login limiting (kick oldest session)
- All-device force logout on password change
- Optional IP-based session validation

### 7.4 State Machine for Status Transitions
Finance (AR/AP) and Operation (BusinessOrder, Transport, Customs, Certificate) statuses are governed by explicit state transition maps. Invalid transitions raise `InvalidStateTransitionException`.

### 7.5 Soft Delete Convention
All business tables use `is_deleted BOOLEAN` flag. The `BaseRepository` auto-filters `is_deleted == False` in all read queries when the model has the attribute.

### 7.6 Anti-Crawl Multi-Layer Defense
A 5-layer bot detection middleware protects the API: IP blocklist → User-Agent blacklist → request header integrity → per-endpoint rate fingerprint → sequential ID scan detection. Violations accumulate a score in Redis; thresholds trigger temporary or permanent IP blocks.

### 7.7 Role-Based Data Masking
Sensitive fields (names, phones, emails, bank accounts, tax IDs) are masked according to 5 sensitivity levels and the requesting user's role. ADMIN sees all levels; CUSTOMER/SUPPLIER/DRIVER see only public data.

### 7.8 Structured JSON Logging
All logs are emitted as structured JSON via structlog, suitable for log aggregation systems. Sensitive data in log messages is automatically masked.

## 8. Deployment Architecture

### 8.1 Local Development
Docker Compose orchestrates all infrastructure services (PostgreSQL, Redis, RabbitMQ, MinIO, Elasticsearch, Nacos). The FastAPI application runs directly on the developer's machine via `uvicorn` for rapid iteration with hot reload.

### 8.2 Production Deployment

```
┌─────────────────────────────────────────────────────────────┐
│                    Nginx Reverse Proxy                       │
│                 (TLS termination, static files)              │
└─────────────────────────┬───────────────────────────────────┘
                          │
                          ▼
┌─────────────────────────────────────────────────────────────┐
│              FastAPI Application (uvicorn)                   │
│              replicas: 2-4, port: 8080                       │
│              Single process with async I/O                   │
└─────────────────────────┬───────────────────────────────────┘
                          │
          ┌───────────────┼───────────────┐
          │               │               │
          ▼               ▼               ▼
┌─────────────────┐ ┌─────────────┐ ┌─────────────────┐
│ PostgreSQL 15   │ │ Redis 7     │ │ RabbitMQ 3.12   │
│ (Primary +      │ │ (Cache +    │ │ (Celery tasks + │
│  Read Replicas) │ │  Sessions)  │ │  Async events)  │
└─────────────────┘ └─────────────┘ └─────────────────┘
          │               │               │
          ▼               ▼               ▼
┌─────────────────┐ ┌─────────────┐ ┌─────────────────┐
│ MinIO           │ │Elasticsearch│ │ Nacos           │
│ (Object Store)  │ │ (Search)    │ │ (Config Mgmt)  │
└─────────────────┘ └─────────────┘ └─────────────────┘
```

### 8.3 Infrastructure Services
- **PostgreSQL**: Managed cloud service (RDS/Cloud SQL) with primary + read replicas.
- **Redis**: Managed ElastiCache/Memorystore or StatefulSet with Sentinel for HA.
- **RabbitMQ**: Celery broker for async tasks (email, report generation, data sync).
- **MinIO**: S3-compatible object storage for documents, attachments, and generated PDFs.
- **Elasticsearch**: Full-text search for products, HS codes, and business records.
- **Nacos**: Dynamic configuration management (optional; `.env` files used primarily).

## 9. Route Pattern (CRUD API)

Every business module follows this pattern:
- `GET    /api/v1/{module}`          — paginated list with filters
- `POST   /api/v1/{module}`          — create record
- `GET    /api/v1/{module}/{id}`     — get detail
- `PUT    /api/v1/{module}/{id}`     — update record
- `DELETE /api/v1/{module}/{id}`     — soft delete

Status transitions use dedicated sub-endpoints:
- `PUT    /api/v1/{module}/{id}/status`  — state-machine-validated status change

---

*Document maintained by the Chuanliang development team. Last updated: 2025-06.*
