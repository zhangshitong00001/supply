# =============================================================================
# Chuanliang Supply Chain System — Pagination Tests
# =============================================================================

import pytest
from app.shared.pagination import get_pagination, PaginationParams
from app.shared.base_schema import PageResult


class TestPaginationParams:
    def test_default_values(self):
        params = PaginationParams()
        assert params.page == 0
        assert params.size == 20
        assert params.offset == 0
        assert params.limit == 20

    def test_custom_values(self):
        params = PaginationParams(page=2, size=50)
        assert params.page == 2
        assert params.size == 50
        assert params.offset == 100
        assert params.limit == 50

    def test_offset_calculation(self):
        params = PaginationParams(page=5, size=10)
        assert params.offset == 50


class TestGetPagination:
    @pytest.mark.asyncio
    async def test_default_params(self):
        result = await get_pagination()
        assert result.page == 0
        assert result.size == 20

    @pytest.mark.asyncio
    async def test_custom_params(self):
        result = await get_pagination(page=3, size=30)
        assert result.page == 3
        assert result.size == 30

    @pytest.mark.asyncio
    async def test_negative_page_clamped(self):
        result = await get_pagination(page=-5, size=20)
        assert result.page == 0

    @pytest.mark.asyncio
    async def test_size_exceeds_max_clamped(self):
        result = await get_pagination(page=0, size=200)
        assert result.size == 100

    @pytest.mark.asyncio
    async def test_size_below_min_clamped(self):
        result = await get_pagination(page=0, size=0)
        assert result.size == 1


class TestPageResult:
    def test_page_result_creation(self):
        result = PageResult.of(
            content=[{"id": 1}, {"id": 2}],
            total=10,
            page=0,
            size=5,
        )
        assert len(result.content) == 2
        assert result.page == 0
        assert result.size == 5
        assert result.total_elements == 10
        assert result.total_pages == 2

    def test_page_result_empty(self):
        result = PageResult.of(content=[], total=0, page=0, size=20)
        assert result.total_pages == 0

    def test_page_result_single_page(self):
        result = PageResult.of(
            content=[{"id": 1}], total=1, page=0, size=20
        )
        assert result.total_pages == 1
