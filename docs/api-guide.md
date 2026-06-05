# Chuanliang Supply Chain System — API Guide

## 1. Base URL and Versioning

All API endpoints are accessed through the API Gateway.

```
Base URL:    http://localhost:8080
Versioning:  Prefix all endpoints with /api/v1/
Content-Type: application/json; charset=utf-8
```

Future versions will follow the pattern `/api/v2/`, `/api/v3/`, etc.

## 2. Authentication

The system uses stateless JWT (JSON Web Token) Bearer token authentication.

### 2.1 Obtaining a Token

**Request:**
```http
POST /api/v1/auth/login
Content-Type: application/json

{
  "username": "admin",
  "password": "your-password"
}
```

**Response:**
```json
{
  "code": 200,
  "message": "Login successful",
  "data": {
    "accessToken": "eyJhbGciOiJIUzI1NiIs...",
    "refreshToken": "eyJhbGciOiJIUzI1NiIs...",
    "tokenType": "Bearer",
    "expiresIn": 86400
  },
  "timestamp": 1717545600000
}
```

### 2.2 Using the Token

Include the token in every API request via the `Authorization` header:

```http
Authorization: Bearer eyJhbGciOiJIUzI1NiIs...
```

### 2.3 Token Refresh

```http
POST /api/v1/auth/refresh
Authorization: Bearer {refreshToken}
```

### 2.4 Public Endpoints

The following endpoints are accessible without authentication:
- `POST /api/v1/auth/login`
- `POST /api/v1/auth/register`
- `GET /api/v1/health`

## 3. Common Response Format

All API responses follow a unified structure:

```json
{
  "code": 200,
  "message": "Success",
  "data": { ... },
  "timestamp": 1717545600000
}
```

| Field     | Type    | Description                                      |
|-----------|---------|--------------------------------------------------|
| `code`    | Integer | HTTP status or business error code               |
| `message` | String  | Human-readable status message                    |
| `data`    | Any     | Response payload (null if not applicable)        |
| `timestamp` | Long  | Unix timestamp in milliseconds                    |

### 3.1 Paginated Responses

Collections use a paginated wrapper:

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

### 3.2 Error Responses

```json
{
  "code": 40401,
  "message": "Customer not found with ID: 12345",
  "data": null,
  "timestamp": 1717545600000
}
```

## 4. Error Codes Reference

### 4.1 HTTP Status Codes

| Code | Status             | Description                           |
|------|--------------------|---------------------------------------|
| 200  | OK                 | Request succeeded                     |
| 201  | Created            | Resource created successfully         |
| 204  | No Content         | Request succeeded, no body returned   |
| 400  | Bad Request        | Malformed request or validation error |
| 401  | Unauthorized       | Missing or invalid token              |
| 403  | Forbidden          | Insufficient permissions              |
| 404  | Not Found          | Resource does not exist               |
| 409  | Conflict           | Resource state conflict               |
| 422  | Unprocessable Entity | Business rule violation            |
| 500  | Internal Server Error | Unexpected server error           |

### 4.2 Business Error Codes

| Code  | Description                                |
|-------|--------------------------------------------|
| 40001 | Validation error                           |
| 40002 | Duplicate resource                         |
| 40003 | Invalid state transition                   |
| 40101 | Token expired                              |
| 40102 | Token invalid                              |
| 40103 | Token missing                              |
| 40301 | Operation not permitted for this role      |
| 40401 | Customer not found                         |
| 40402 | Supplier not found                         |
| 40403 | Inquiry not found                          |
| 40404 | Quotation not found                        |
| 40405 | Contract not found                         |
| 40406 | Business order not found                   |
| 40407 | Transport record not found                 |
| 40408 | Customs declaration not found              |
| 40409 | Warehouse record not found                 |
| 40410 | Invoice not found                          |
| 40411 | Document not found                         |
| 50001 | Database operation failed                  |
| 50002 | External service call failed               |
| 50003 | Message queue operation failed             |

## 5. Core API Endpoints

### 5.1 Customer Service (`customer-service`)

| Method | Endpoint                              | Description                |
|--------|---------------------------------------|----------------------------|
| GET    | `/api/v1/customers`                   | List customers (paginated) |
| GET    | `/api/v1/customers/{id}`              | Get customer by ID         |
| POST   | `/api/v1/customers`                   | Create a customer          |
| PUT    | `/api/v1/customers/{id}`              | Update a customer          |
| DELETE | `/api/v1/customers/{id}`              | Deactivate a customer      |
| GET    | `/api/v1/customers/{id}/contacts`     | List customer contacts     |
| POST   | `/api/v1/customers/{id}/contacts`     | Add customer contact       |
| GET    | `/api/v1/suppliers`                   | List suppliers             |
| GET    | `/api/v1/suppliers/{id}`              | Get supplier by ID         |
| POST   | `/api/v1/suppliers`                   | Create a supplier          |
| PUT    | `/api/v1/suppliers/{id}`              | Update a supplier          |
| DELETE | `/api/v1/suppliers/{id}`              | Deactivate a supplier      |
| GET    | `/api/v1/customs-info`                | List customs information   |
| GET    | `/api/v1/customs-info/{id}`           | Get customs info by ID     |
| POST   | `/api/v1/customs-info`                | Create customs info        |
| PUT    | `/api/v1/customs-info/{id}`           | Update customs info        |

### 5.2 Inquiry Service (`inquiry-service`)

| Method | Endpoint                              | Description                |
|--------|---------------------------------------|----------------------------|
| GET    | `/api/v1/inquiries`                   | List inquiries             |
| GET    | `/api/v1/inquiries/{id}`              | Get inquiry by ID          |
| POST   | `/api/v1/inquiries`                   | Create an inquiry          |
| PUT    | `/api/v1/inquiries/{id}`              | Update an inquiry          |
| DELETE | `/api/v1/inquiries/{id}`              | Cancel an inquiry          |
| POST   | `/api/v1/inquiries/{id}/submit`       | Submit inquiry for quoting |
| GET    | `/api/v1/quotations`                  | List quotations            |
| GET    | `/api/v1/quotations/{id}`             | Get quotation by ID        |
| POST   | `/api/v1/quotations`                  | Create a quotation         |
| PUT    | `/api/v1/quotations/{id}`             | Update a quotation         |
| POST   | `/api/v1/quotations/{id}/accept`      | Accept a quotation         |
| GET    | `/api/v1/contracts`                   | List contracts             |
| GET    | `/api/v1/contracts/{id}`              | Get contract by ID         |
| POST   | `/api/v1/contracts`                   | Create a contract          |
| PUT    | `/api/v1/contracts/{id}`              | Update a contract          |
| POST   | `/api/v1/contracts/{id}/sign`         | Sign a contract            |
| GET    | `/api/v1/contracts/{id}/pdf`          | Download contract PDF      |

### 5.3 Operation Service (`operation-service`)

| Method | Endpoint                              | Description                    |
|--------|---------------------------------------|--------------------------------|
| GET    | `/api/v1/business-orders`             | List business orders           |
| GET    | `/api/v1/business-orders/{id}`        | Get business order by ID       |
| POST   | `/api/v1/business-orders`             | Create a business order        |
| PUT    | `/api/v1/business-orders/{id}`        | Update a business order        |
| POST   | `/api/v1/business-orders/{id}/submit` | Submit order for processing    |
| GET    | `/api/v1/transport`                   | List transport records         |
| GET    | `/api/v1/transport/{id}`              | Get transport record by ID     |
| POST   | `/api/v1/transport`                   | Create a transport record      |
| PUT    | `/api/v1/transport/{id}`              | Update a transport record      |
| GET    | `/api/v1/customs`                     | List customs declarations      |
| GET    | `/api/v1/customs/{id}`                | Get customs declaration by ID  |
| POST   | `/api/v1/customs`                     | Create a customs declaration   |
| PUT    | `/api/v1/customs/{id}`                | Update a customs declaration   |
| GET    | `/api/v1/warehouse`                   | List warehouse records         |
| GET    | `/api/v1/warehouse/{id}`              | Get warehouse record by ID     |
| POST   | `/api/v1/warehouse`                   | Create a warehouse record      |
| GET    | `/api/v1/certificates`                | List certificates              |
| GET    | `/api/v1/certificates/{id}`           | Get certificate by ID          |
| POST   | `/api/v1/certificates`                | Upload a certificate           |
| GET    | `/api/v1/attachments`                 | List attachments               |
| POST   | `/api/v1/attachments`                 | Upload an attachment           |
| GET    | `/api/v1/attachments/{id}/download`   | Download an attachment         |
| DELETE | `/api/v1/attachments/{id}`            | Delete an attachment           |

### 5.4 Finance Service (`finance-service`)

| Method | Endpoint                              | Description                |
|--------|---------------------------------------|----------------------------|
| GET    | `/api/v1/accounts`                    | List accounts              |
| GET    | `/api/v1/accounts/{id}`               | Get account by ID          |
| POST   | `/api/v1/accounts`                    | Create an account          |
| PUT    | `/api/v1/accounts/{id}`               | Update an account          |
| GET    | `/api/v1/accounts/{id}/transactions`  | List account transactions  |
| GET    | `/api/v1/invoices`                    | List invoices              |
| GET    | `/api/v1/invoices/{id}`               | Get invoice by ID          |
| POST   | `/api/v1/invoices`                    | Create an invoice          |
| PUT    | `/api/v1/invoices/{id}`               | Update an invoice          |
| POST   | `/api/v1/invoices/{id}/issue`         | Issue an invoice           |
| GET    | `/api/v1/invoices/{id}/pdf`           | Download invoice PDF       |
| GET    | `/api/v1/finance/reports`             | Generate financial report  |
| GET    | `/api/v1/finance/dashboard`           | Finance dashboard data     |

### 5.5 Notification Service (`notification-service`)

| Method | Endpoint                              | Description                |
|--------|---------------------------------------|----------------------------|
| GET    | `/api/v1/notifications`               | List notifications         |
| GET    | `/api/v1/notifications/{id}`          | Get notification by ID     |
| POST   | `/api/v1/notifications`               | Send a notification        |
| PUT    | `/api/v1/notifications/{id}/read`     | Mark as read               |
| PUT    | `/api/v1/notifications/read-all`      | Mark all as read           |
| GET    | `/api/v1/notifications/unread-count`  | Get unread count           |
| GET    | `/api/v1/notifications/templates`     | List notification templates|
| POST   | `/api/v1/notifications/templates`     | Create a template          |

### 5.6 Document Service (`document-service`)

| Method | Endpoint                              | Description                |
|--------|---------------------------------------|----------------------------|
| GET    | `/api/v1/documents`                   | List documents             |
| GET    | `/api/v1/documents/{id}`              | Get document metadata      |
| POST   | `/api/v1/documents`                   | Create/upload a document   |
| GET    | `/api/v1/documents/{id}/download`     | Download document binary   |
| DELETE | `/api/v1/documents/{id}`              | Delete a document          |
| POST   | `/api/v1/documents/{id}/generate`     | Generate document from template |
| GET    | `/api/v1/documents/templates`         | List document templates    |
| POST   | `/api/v1/documents/templates`         | Upload a template          |

### 5.7 Analytics Service (`analytics-service`)

| Method | Endpoint                              | Description                |
|--------|---------------------------------------|----------------------------|
| GET    | `/api/v1/analytics/dashboard`         | Main dashboard data        |
| GET    | `/api/v1/analytics/orders/stats`      | Order statistics           |
| GET    | `/api/v1/analytics/revenue/trends`    | Revenue trends             |
| GET    | `/api/v1/analytics/operations/kpi`    | Operations KPIs            |
| GET    | `/api/v1/analytics/export`            | Export analytics report    |

### 5.8 Integration Service (`integration-service`)

| Method | Endpoint                              | Description                |
|--------|---------------------------------------|----------------------------|
| GET    | `/api/v1/integration/connections`     | List integration connections |
| POST   | `/api/v1/integration/connections`     | Create a connection        |
| PUT    | `/api/v1/integration/connections/{id}`| Update a connection        |
| DELETE | `/api/v1/integration/connections/{id}`| Delete a connection        |
| POST   | `/api/v1/integration/connections/{id}/test` | Test connection       |
| GET    | `/api/v1/integration/sync-logs`       | List sync logs             |
| POST   | `/api/v1/integration/sync`            | Trigger manual sync        |
| GET    | `/api/v1/integration/webhooks`        | List webhooks              |
| POST   | `/api/v1/integration/webhooks`        | Register a webhook         |

## 6. Example Requests and Responses

### 6.1 Create a Customer

**Request:**
```http
POST /api/v1/customers
Authorization: Bearer eyJhbGciOiJIUzI1NiIs...
Content-Type: application/json

{
  "name": "Global Trading Co., Ltd.",
  "type": "COMPANY",
  "country": "US",
  "contactPerson": "John Smith",
  "email": "john.smith@globaltrading.com",
  "phone": "+1-212-555-0189",
  "address": {
    "line1": "123 Commerce Street",
    "city": "New York",
    "state": "NY",
    "postalCode": "10001",
    "country": "US"
  },
  "taxId": "US-123456789",
  "tags": ["preferred", "enterprise"]
}
```

**Response (201 Created):**
```json
{
  "code": 201,
  "message": "Customer created successfully",
  "data": {
    "id": 42,
    "name": "Global Trading Co., Ltd.",
    "type": "COMPANY",
    "country": "US",
    "contactPerson": "John Smith",
    "email": "john.smith@globaltrading.com",
    "phone": "+1-212-555-0189",
    "address": {
      "line1": "123 Commerce Street",
      "city": "New York",
      "state": "NY",
      "postalCode": "10001",
      "country": "US"
    },
    "taxId": "US-123456789",
    "status": "ACTIVE",
    "tags": ["preferred", "enterprise"],
    "createdAt": "2024-06-04T10:30:00Z",
    "updatedAt": "2024-06-04T10:30:00Z"
  },
  "timestamp": 1717545600000
}
```

### 6.2 Create an Inquiry

**Request:**
```http
POST /api/v1/inquiries
Authorization: Bearer eyJhbGciOiJIUzI1NiIs...
Content-Type: application/json

{
  "customerId": 42,
  "subject": "RFQ for Electronic Components — Q3 2024",
  "description": "Request for quotation on the following electronic components as per attached specifications.",
  "items": [
    {
      "productName": "Microcontroller ATmega328P",
      "specification": "32KB Flash, 2KB SRAM, 1KB EEPROM",
      "quantity": 10000,
      "unit": "PCS",
      "targetUnitPrice": 2.50,
      "currency": "USD"
    },
    {
      "productName": "Temperature Sensor LM35",
      "specification": "Analog output, TO-92 package",
      "quantity": 5000,
      "unit": "PCS",
      "targetUnitPrice": 0.80,
      "currency": "USD"
    }
  ],
  "deadline": "2024-07-15T00:00:00Z",
  "preferredIncoterm": "FOB",
  "destinationPort": "Shanghai",
  "remarks": "Please include lead time and package dimensions in quotation."
}
```

**Response (201 Created):**
```json
{
  "code": 201,
  "message": "Inquiry created successfully",
  "data": {
    "id": 88,
    "inquiryNo": "INQ-20240604-0088",
    "customerId": 42,
    "customerName": "Global Trading Co., Ltd.",
    "subject": "RFQ for Electronic Components — Q3 2024",
    "status": "DRAFT",
    "items": [
      {
        "id": 201,
        "productName": "Microcontroller ATmega328P",
        "specification": "32KB Flash, 2KB SRAM, 1KB EEPROM",
        "quantity": 10000,
        "unit": "PCS",
        "targetUnitPrice": 2.50,
        "currency": "USD"
      },
      {
        "id": 202,
        "productName": "Temperature Sensor LM35",
        "specification": "Analog output, TO-92 package",
        "quantity": 5000,
        "unit": "PCS",
        "targetUnitPrice": 0.80,
        "currency": "USD"
      }
    ],
    "deadline": "2024-07-15T00:00:00Z",
    "preferredIncoterm": "FOB",
    "destinationPort": "Shanghai",
    "createdAt": "2024-06-04T11:00:00Z",
    "updatedAt": "2024-06-04T11:00:00Z"
  },
  "timestamp": 1717547400000
}
```

### 6.3 Create a Business Order

**Request:**
```http
POST /api/v1/business-orders
Authorization: Bearer eyJhbGciOiJIUzI1NiIs...
Content-Type: application/json

{
  "contractId": 55,
  "customerId": 42,
  "supplierId": 17,
  "orderType": "PURCHASE",
  "referenceNo": "PO-2024-0615",
  "items": [
    {
      "productName": "Microcontroller ATmega328P",
      "quantity": 10000,
      "unit": "PCS",
      "unitPrice": 2.35,
      "totalAmount": 23500.00,
      "currency": "USD"
    }
  ],
  "incoterm": "FOB",
  "originPort": "Los Angeles",
  "destinationPort": "Shanghai",
  "estimatedShipDate": "2024-08-01",
  "estimatedDeliveryDate": "2024-09-15",
  "remarks": "Urgent order — prioritize shipping"
}
```

**Response (201 Created):**
```json
{
  "code": 201,
  "message": "Business order created successfully",
  "data": {
    "id": 120,
    "orderNo": "BO-20240604-0120",
    "contractId": 55,
    "customerId": 42,
    "supplierId": 17,
    "orderType": "PURCHASE",
    "status": "CONFIRMED",
    "referenceNo": "PO-2024-0615",
    "items": [
      {
        "id": 310,
        "productName": "Microcontroller ATmega328P",
        "quantity": 10000,
        "unit": "PCS",
        "unitPrice": 2.3500,
        "totalAmount": 23500.0000,
        "currency": "USD"
      }
    ],
    "totalAmount": 23500.0000,
    "currency": "USD",
    "incoterm": "FOB",
    "originPort": "Los Angeles",
    "destinationPort": "Shanghai",
    "estimatedShipDate": "2024-08-01",
    "estimatedDeliveryDate": "2024-09-15",
    "createdAt": "2024-06-04T14:30:00Z",
    "updatedAt": "2024-06-04T14:30:00Z"
  },
  "timestamp": 1717560000000
}
```

### 6.4 Error Response Example

**Request:**
```http
GET /api/v1/customers/99999
Authorization: Bearer eyJhbGciOiJIUzI1NiIs...
```

**Response (404 Not Found):**
```json
{
  "code": 40401,
  "message": "Customer not found with ID: 99999",
  "data": null,
  "timestamp": 1717545600000
}
```

## 7. Rate Limiting

The API Gateway enforces rate limits per client. When exceeded:

**Response (429 Too Many Requests):**
```json
{
  "code": 429,
  "message": "Rate limit exceeded. Please try again later.",
  "data": {
    "retryAfterSeconds": 60
  },
  "timestamp": 1717545600000
}
```

Default rate limits:
- Authenticated clients: 1000 requests per minute
- Anonymous clients: 100 requests per minute
- Burst allowance: 20% above base rate

## 8. Pagination and Filtering

### 8.1 Pagination Parameters

| Parameter | Type    | Default | Description            |
|-----------|---------|---------|------------------------|
| `page`    | Integer | 0       | Zero-based page index  |
| `size`    | Integer | 20      | Page size (max 100)    |
| `sort`    | String  | —       | Sort field(s) and direction |

Example: `GET /api/v1/customers?page=0&size=20&sort=name,asc&sort=createdAt,desc`

### 8.2 Common Filter Parameters

| Parameter | Type   | Example              |
|-----------|--------|----------------------|
| `keyword` | String | `?keyword=global`    |
| `status`  | String | `?status=ACTIVE`     |
| `fromDate`| Date   | `?fromDate=2024-01-01` |
| `toDate`  | Date   | `?toDate=2024-06-04` |

## 9. Health Check

```http
GET /api/v1/health
```

**Response:**
```json
{
  "code": 200,
  "message": "Service is healthy",
  "data": {
    "status": "UP",
    "components": {
      "db": { "status": "UP" },
      "redis": { "status": "UP" },
      "rabbitmq": { "status": "UP" },
      "diskSpace": { "status": "UP" }
    }
  },
  "timestamp": 1717545600000
}
```

---

*Document maintained by the Chuanliang development team. Last updated: 2024.*
