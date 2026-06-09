# =============================================================================
# Chuanliang Supply Chain System — Pagination Dependency
# =============================================================================

from dataclasses import dataclass


@dataclass
class PaginationParams:
    """Parsed pagination parameters from query string."""

    page: int = 0
    size: int = 20

    @property
    def offset(self) -> int:
        return self.page * self.size

    @property
    def limit(self) -> int:
        return self.size


async def get_pagination(page: int = 0, size: int = 20) -> PaginationParams:
    """FastAPI dependency for pagination query parameters.

    Usage:
        @router.get("/items")
        async def list_items(pagination: PaginationParams = Depends(get_pagination)):
            ...
    """
    # Clamp values
    page = max(0, page)
    size = max(1, min(100, size))
    return PaginationParams(page=page, size=size)
