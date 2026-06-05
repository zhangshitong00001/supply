# Chuanliang Supply Chain System — Architecture Overview

## 1. System Overview

The Chuanliang Supply Chain System is a comprehensive platform for managing cross-border trade operations, encompassing customer and supplier management, product inquiries, quotations, contracts, business order processing, logistics coordination, customs clearance, warehouse management, financial accounting, and document generation.

The system follows a **microservices architecture** with a unified API Gateway as the single entry point. Each business domain is implemented as an independently deployable service, communicating through REST APIs and asynchronous messaging.

## 2. Technology Stack

| Layer              | Technology                           | Version      |
|--------------------|--------------------------------------|--------------|
| Language           | Java                                 | 17 (LTS)     |
| Framework          | Spring Boot                          | 3.2.5        |
| Cloud              | Spring Cloud                         | 2023.0.1     |
| Cloud Alibaba      | Spring Cloud Alibaba                 | 2023.0.1.0   |
| API Gateway        | Spring Cloud Gateway                 | —            |
| Service Discovery  | Nacos                                | 2.3.2        |
| Load Balancing     | Spring Cloud LoadBalancer            | —            |
| Database           | PostgreSQL                           | 15           |
| Cache              | Redis                                | 7            |
| Message Broker     | RabbitMQ                             | 3.12         |
| Object Storage     | MinIO (S3-compatible)                | Latest       |
| Search Engine      | Elasticsearch                        | 8            |
| ORM                | Hibernate / Spring Data JPA          | —            |
| API Documentation  | SpringDoc OpenAPI                    | 2.5.0        |
| Object Mapping     | MapStruct                           | 1.5.5.Final  |
| Authentication     | JWT (jjwt)                          | 0.12.5       |
| Container Runtime  | Docker / Kubernetes                  | —            |
| Build Tool         | Maven                                | 3.x          |

## 3. Microservices and Responsibilities

### 3.1 Gateway (`gateway`)
- **Purpose**: Single entry point for all client requests.
- **Responsibilities**: Request routing, CORS handling, JWT token validation at the edge, API documentation aggregation, rate limiting.

### 3.2 Common (`common`)
- **Purpose**: Shared library module.
- **Responsibilities**: Base entity classes, common DTOs, utility classes, global exception handling, unified response wrapper, shared constants and enums.

### 3.3 Customer Service (`customer-service`)
- **Responsibilities**: Customer CRUD, supplier management, customs information management, contact management, business relationship tracking.

### 3.4 Inquiry Service (`inquiry-service`)
- **Responsibilities**: Product inquiry management, supplier quotation collection and comparison, contract generation and lifecycle management.

### 3.5 Operation Service (`operation-service`)
- **Responsibilities**: Business order processing, transportation management (shipping/air/land), customs clearance tracking, warehouse management (receiving/shipping/inventory), product certificates and attestations, file attachments.

### 3.6 Finance Service (`finance-service`)
- **Responsibilities**: Accounts receivable/payable, invoice generation and management, payment tracking, financial reporting, cost allocation and settlement.

### 3.7 Notification Service (`notification-service`)
- **Responsibilities**: Email notifications, SMS notifications, in-app message center, notification templates, scheduled reminders.

### 3.8 Document Service (`document-service`)
- **Responsibilities**: Document template management, document generation (contracts, invoices, packing lists, etc.), document versioning, export to PDF/Excel/Word.

### 3.9 Analytics Service (`analytics-service`)
- **Responsibilities**: Business dashboards, operational metrics, trend analysis, export statistics, performance KPI reporting.

### 3.10 Integration Service (`integration-service`)
- **Responsibilities**: Third-party system integrations (ERP, customs systems, logistics providers), data synchronization, webhook management.

## 4. Database Design Principles

### 4.1 Database-per-Service
Each microservice owns its own database schema (or logical database) to ensure loose coupling. No service directly accesses another service's database.

### 4.2 Naming Conventions
- Table names: lowercase, snake_case, plural (e.g., `customers`, `business_orders`, `customs_declarations`).
- Column names: lowercase, snake_case.
- Primary keys: `id` of type `BIGINT` with `IDENTITY` or `UUID`.
- Foreign keys: `<referenced_table_singular>_id` (e.g., `customer_id`, `supplier_id`).
- Audit columns: Every table includes `created_at`, `updated_at`, `created_by`, `updated_by`.

### 4.3 Data Types
- Monetary amounts: `NUMERIC(19, 4)` for precision.
- Dates: `DATE` or `TIMESTAMPTZ` with explicit timezone handling.
- Enumerations: Stored as `VARCHAR` with check constraints, mapped to Java enums.
- Soft deletes: `deleted_at TIMESTAMPTZ NULL` convention.

### 4.4 Indexing Strategy
- Primary key indexes (automatic).
- Foreign key indexes for join performance.
- Composite indexes for common query patterns.
- Partial indexes for frequently filtered status columns.

## 5. API Design Conventions

### 5.1 URL Structure
```
{gateway-host}:8080/api/v1/{resource}[/{id}][/{sub-resource}]
```

### 5.2 HTTP Methods
| Method | Usage                              |
|--------|------------------------------------|
| GET    | Retrieve resource(s)               |
| POST   | Create a new resource              |
| PUT    | Full update of an existing resource|
| PATCH  | Partial update                     |
| DELETE | Soft-delete a resource             |

### 5.3 Unified Response Format
```json
{
  "code": 200,
  "message": "Success",
  "data": { ... },
  "timestamp": 1717545600000
}
```

### 5.4 Error Codes
| Range     | Category                    |
|-----------|-----------------------------|
| 2xx       | Success                     |
| 400-499   | Client errors               |
| 40001-40999 | Business logic errors     |
| 500-599   | Server errors               |
| 50001-50999 | Internal service errors   |

### 5.5 Authentication
All API requests (except `/api/v1/auth/**`) require a JWT Bearer token in the `Authorization` header. Token validation is performed at the Gateway layer.

## 6. Deployment Architecture

### 6.1 Local Development
Docker Compose orchestrates all infrastructure services (PostgreSQL, Redis, RabbitMQ, MinIO, Elasticsearch, Nacos). Individual microservices run on the developer's machine for rapid iteration.

### 6.2 Kubernetes Production Deployment

```
┌─────────────────────────────────────────────────────────────┐
│                        Ingress Controller                    │
│                      (Nginx Ingress / Traefik)               │
└─────────────────────────┬───────────────────────────────────┘
                          │
                          ▼
┌─────────────────────────────────────────────────────────────┐
│                     API Gateway (ClusterIP)                  │
│                    replicas: 2-3, port: 8080                 │
└─────────────────────────┬───────────────────────────────────┘
                          │
          ┌───────────────┼───────────────┐
          │               │               │
          ▼               ▼               ▼
┌─────────────────┐ ┌─────────────┐ ┌─────────────────┐
│ Customer Svc    │ │ Inquiry Svc │ │ Operation Svc   │
│ replicas: 2     │ │ replicas: 2 │ │ replicas: 2     │
└────────┬────────┘ └──────┬──────┘ └────────┬────────┘
         │                 │                 │
         └─────────────────┼─────────────────┘
                           │
          ┌────────────────┼────────────────┐
          ▼                ▼                ▼
┌─────────────────┐ ┌─────────────┐ ┌─────────────────┐
│ Finance Svc     │ │ Notif. Svc  │ │ Document Svc    │
│ replicas: 2     │ │ replicas: 2 │ │ replicas: 2     │
└────────┬────────┘ └──────┬──────┘ └────────┬────────┘
         │                 │                 │
         └─────────────────┼─────────────────┘
                           │
          ┌────────────────┼────────────────┐
          ▼                ▼
┌─────────────────┐ ┌─────────────┐
│ Analytics Svc   │ │ Integ. Svc  │
│ replicas: 1     │ │ replicas: 2 │
└─────────────────┘ └─────────────┘
```

### 6.3 Infrastructure Pods
- **Nacos**: 1 pod (standalone for dev), 3-node cluster for production.
- **PostgreSQL**: Managed cloud service (RDS/Cloud SQL) or StatefulSet with persistent volumes.
- **Redis**: StatefulSet with Sentinel for HA, or managed ElastiCache/Memorystore.
- **RabbitMQ**: StatefulSet or managed cloud message broker.
- **MinIO**: StatefulSet with erasure coding for production.
- **Elasticsearch**: ECK operator or managed Elastic Cloud.

## 7. Key Architectural Decisions

### 7.1 Spring Cloud Gateway over Zuul
Spring Cloud Gateway is built on Spring WebFlux (reactive, non-blocking), providing better throughput and lower resource consumption compared to the now-deprecated Zuul 1.x.

### 7.2 Nacos over Eureka
Nacos provides both service discovery and configuration management in a single component, reducing operational complexity. Its gRPC-based health checks are more responsive than Eureka's heartbeat model.

### 7.3 Database-per-Service Pattern
Each service maintains its own database to enforce domain boundaries and prevent tight coupling. Cross-service data access is exclusively through API calls or asynchronous events.

### 7.4 Event-Driven Communication for Cross-Cutting Concerns
Domain events (e.g., "OrderShipped", "InvoiceGenerated") are published to RabbitMQ, allowing downstream services to react asynchronously. This decouples services and improves resilience.

### 7.5 CQRS for Reporting and Analytics
The Analytics Service maintains a denormalized read model synchronized via domain events. This allows complex queries and dashboards without impacting transactional service performance.

### 7.6 Shared-Nothing Architecture
No shared session state between service instances. Authentication uses stateless JWT tokens. All state is externalized to databases and message queues.

### 7.7 API Versioning via URL Path
API versions are embedded in the URL path (`/api/v1/`, `/api/v2/`). This is the simplest scheme for clients and avoids complex content negotiation.

---

*Document maintained by the Chuanliang development team. Last updated: 2024.*
