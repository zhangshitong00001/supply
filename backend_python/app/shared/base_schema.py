# =============================================================================
# Chuanliang Supply Chain System — API Response Schemas
# =============================================================================

import time
from typing import Generic, TypeVar, Optional
from pydantic import BaseModel, Field, ConfigDict

T = TypeVar("T")


class ApiResponse(BaseModel, Generic[T]):
    """Unified API response wrapper matching the frontend contract.

    Frontend Axios interceptor expects:
        { "code": 200, "message": "...", "data": {...}, "timestamp": ... }
    """

    code: int = 200
    message: str = "Success"
    data: Optional[T] = None
    timestamp: int = Field(default_factory=lambda: int(time.time() * 1000))

    @classmethod
    def success(cls, data: T = None, message: str = "Success") -> "ApiResponse[T]":
        return cls(code=200, message=message, data=data)

    @classmethod
    def created(cls, data: T = None, message: str = "创建成功") -> "ApiResponse[T]":
        return cls(code=201, message=message, data=data)

    @classmethod
    def error(cls, code: int, message: str) -> "ApiResponse":
        return cls(code=code, message=message, data=None)


class PageResult(BaseModel, Generic[T]):
    """Paginated response model.

    Serializes to JSON with snake_case fields to match frontend expectation:
        { "content": [...], "page": 0, "size": 20, "total_elements": 156, "total_pages": 8 }
    """

    content: list[T]
    page: int
    size: int
    total_elements: int
    total_pages: int

    model_config = ConfigDict(populate_by_name=True)

    @classmethod
    def of(cls, content: list[T], total: int, page: int, size: int) -> "PageResult[T]":
        return cls(
            content=content,
            page=page,
            size=size,
            total_elements=total,
            total_pages=(total + size - 1) // size if size > 0 else 0,
        )
