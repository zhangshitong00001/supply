# =============================================================================
# Chuanliang Supply Chain System — Customer Service Tests
# =============================================================================

import pytest
from unittest.mock import AsyncMock, MagicMock, patch
from decimal import Decimal

from app.customer.services import CustomerService, SupplierService, CustomsInfoService
from app.customer.schemas import (
    CustomerCreateRequest,
    CustomerUpdateRequest,
    CustomerFinanceDto,
    DeliveryAddressCreateRequest,
    SpecialRequirementCreateRequest,
    SupplierCreateRequest,
    SupplierUpdateRequest,
    CustomerResponse,
    SupplierResponse,
)
from app.shared.exceptions import NotFoundException


@pytest.fixture
def mock_db():
    return AsyncMock()


def make_mock_customer(cust_id=1):
    c = MagicMock()
    c.id = cust_id
    c.customer_no = "CUS001"
    c.name_cn = "测试客户"
    c.name_en = "Test Customer"
    c.credit_code = "91110000MA12345678"
    c.customs_code = "4401960001"
    c.contact_person = "张三"
    c.contact_phone = "13800138000"
    c.contact_email = "test@example.com"
    c.address = "广东省深圳市"
    c.customer_level = "A"
    c.business_scope = {"import": True, "export": True}
    c.is_active = True
    c.created_at = None
    c.updated_at = None
    # Pydantic model_validate(from_attributes=True) will try to access these;
    # MagicMock auto-creates attributes, so we must set finance=None explicitly
    c.finance = None
    return c


def make_mock_supplier(sup_id=1):
    s = MagicMock()
    s.id = sup_id
    s.supplier_no = "SUP001"
    s.name_cn = "测试供应商"
    s.name_en = "Test Supplier"
    s.supplier_type = "运输"
    s.credit_code = "91110000MA87654321"
    s.contact_person = "李四"
    s.contact_phone = "13900139000"
    s.contact_email = "supplier@example.com"
    s.address = "广东省广州市"
    s.service_scope = {"transport": True}
    s.is_active = True
    s.created_at = None
    s.updated_at = None
    return s


class TestCustomerService:
    @pytest.mark.asyncio
    async def test_create_customer(self, mock_db):
        service = CustomerService(mock_db)
        service.repo = AsyncMock()
        service.finance_repo = AsyncMock()
        service.address_repo = AsyncMock()
        service.requirement_repo = AsyncMock()

        mock_customer = make_mock_customer()
        service.repo.create.return_value = mock_customer

        request = CustomerCreateRequest(
            name_cn="测试客户",
            customer_level="A",
        )
        result = await service.create(request)

        assert isinstance(result, CustomerResponse)
        assert result.name_cn == "测试客户"

    @pytest.mark.asyncio
    async def test_create_customer_with_finance(self, mock_db):
        service = CustomerService(mock_db)
        service.repo = AsyncMock()
        service.finance_repo = AsyncMock()
        service.address_repo = AsyncMock()
        service.requirement_repo = AsyncMock()

        mock_customer = make_mock_customer()
        service.repo.create.return_value = mock_customer

        from app.customer.schemas import CustomerFinanceResponse

        mock_finance = CustomerFinanceResponse(
            invoice_title="开票抬头",
            tax_no="TAX001",
            bank_name=None,
            bank_account=None,
            contract_validity=None,
            credit_limit=None,
            release_permission=False,
        )
        service.finance_repo.create.return_value = mock_finance

        request = CustomerCreateRequest(
            name_cn="测试客户",
            customer_level="A",
            finance=CustomerFinanceDto(invoice_title="开票抬头", tax_no="TAX001"),
        )
        result = await service.create(request)
        assert result.finance.invoice_title == "开票抬头"

    @pytest.mark.asyncio
    async def test_get_customer_not_found(self, mock_db):
        service = CustomerService(mock_db)
        service.repo = AsyncMock()
        service.repo.get_by_customer_no.return_value = None

        with pytest.raises(NotFoundException):
            await service.get_by_customer_no("NONEXISTENT")

    @pytest.mark.asyncio
    async def test_update_customer_not_found(self, mock_db):
        service = CustomerService(mock_db)
        service.repo = AsyncMock()
        service.repo.get_by_id.return_value = None

        request = CustomerUpdateRequest(name_cn="新名称")
        with pytest.raises(NotFoundException):
            await service.update(999, request)

    @pytest.mark.asyncio
    async def test_soft_delete_not_found(self, mock_db):
        service = CustomerService(mock_db)
        service.repo = AsyncMock()
        service.repo.get_by_id.return_value = None

        with pytest.raises(NotFoundException):
            await service.soft_delete(999)

    @pytest.mark.asyncio
    async def test_get_finance_not_found(self, mock_db):
        service = CustomerService(mock_db)
        service.repo = AsyncMock()
        service.finance_repo = AsyncMock()
        service.repo.get_by_customer_no.return_value = make_mock_customer()
        service.finance_repo.get_by_customer_id.return_value = None

        with pytest.raises(NotFoundException, match="客户财务信息"):
            await service.get_finance("CUS001")

    @pytest.mark.asyncio
    async def test_add_address(self, mock_db):
        service = CustomerService(mock_db)
        service.repo = AsyncMock()
        service.finance_repo = AsyncMock()
        service.address_repo = AsyncMock()
        service.requirement_repo = AsyncMock()

        service.repo.get_by_customer_no.return_value = make_mock_customer()
        service.address_repo.clear_default = AsyncMock()
        mock_addr = MagicMock()
        mock_addr.id = 1
        mock_addr.address_name = "仓库地址"
        mock_addr.province = "广东"
        mock_addr.city = "深圳"
        mock_addr.district = "南山"
        mock_addr.detail_address = "科技园"
        mock_addr.contact_person = "王五"
        mock_addr.contact_phone = "13700137000"
        mock_addr.is_default = True
        service.address_repo.create.return_value = mock_addr

        request = DeliveryAddressCreateRequest(
            address_name="仓库地址",
            province="广东",
            city="深圳",
            is_default=True,
        )
        result = await service.add_address("CUS001", request)

        assert result.is_default is True
        service.address_repo.clear_default.assert_called_once_with(1)


class TestSupplierService:
    @pytest.mark.asyncio
    async def test_create_supplier(self, mock_db):
        service = SupplierService(mock_db)
        service.repo = AsyncMock()
        service.price_repo = AsyncMock()

        mock_supplier = make_mock_supplier()
        service.repo.create.return_value = mock_supplier

        request = SupplierCreateRequest(name_cn="测试供应商", supplier_type="运输")
        result = await service.create(request)

        assert isinstance(result, SupplierResponse)
        assert result.name_cn == "测试供应商"

    @pytest.mark.asyncio
    async def test_get_supplier_not_found(self, mock_db):
        service = SupplierService(mock_db)
        service.repo = AsyncMock()
        service.repo.get_by_supplier_no.return_value = None

        with pytest.raises(NotFoundException):
            await service.get_by_supplier_no("NONEXISTENT")

    @pytest.mark.asyncio
    async def test_soft_delete_supplier_not_found(self, mock_db):
        service = SupplierService(mock_db)
        service.repo = AsyncMock()
        service.repo.get_by_id.return_value = None

        with pytest.raises(NotFoundException):
            await service.soft_delete(999)


class TestCustomsInfoService:
    @pytest.mark.asyncio
    async def test_get_by_hs_code_not_found(self, mock_db):
        service = CustomsInfoService(mock_db)
        service.repo = AsyncMock()
        service.repo.get_by_hs_code.return_value = None

        with pytest.raises(NotFoundException):
            await service.get_by_hs_code("9999999999")
