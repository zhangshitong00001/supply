# =============================================================================
# Chuanliang Supply Chain System — Data Masking Tests
# =============================================================================

import pytest
from app.shared.data_mask import DataMaskPolicy, DataLevel, ROLE_MAX_LEVEL


class TestMaskFunctions:
    def test_mask_name_chinese_two_chars(self):
        assert DataMaskPolicy.mask_name("张三") == "张*"

    def test_mask_name_chinese_three_chars(self):
        assert DataMaskPolicy.mask_name("张三丰") == "张**"

    def test_mask_name_empty(self):
        assert DataMaskPolicy.mask_name("") == ""

    def test_mask_name_single_char(self):
        assert DataMaskPolicy.mask_name("A") == "A"

    def test_mask_name_none(self):
        assert DataMaskPolicy.mask_name(None) == ""

    def test_mask_phone(self):
        assert DataMaskPolicy.mask_phone("13812348888") == "138****8888"

    def test_mask_phone_short(self):
        assert DataMaskPolicy.mask_phone("12345") == "12345"

    def test_mask_phone_none(self):
        assert DataMaskPolicy.mask_phone(None) == ""

    def test_mask_email(self):
        result = DataMaskPolicy.mask_email("john.smith@example.com")
        assert result == "j***@example.com"

    def test_mask_email_no_at(self):
        assert DataMaskPolicy.mask_email("notanemail") == "notanemail"

    def test_mask_email_none(self):
        assert DataMaskPolicy.mask_email(None) == ""

    def test_mask_bank_account(self):
        assert DataMaskPolicy.mask_bank_account("6222021234567890") == "****7890"

    def test_mask_bank_account_short(self):
        assert DataMaskPolicy.mask_bank_account("1234") == "****"

    def test_mask_bank_account_none(self):
        assert DataMaskPolicy.mask_bank_account(None) == ""

    def test_mask_id_card(self):
        result = DataMaskPolicy.mask_id_card("310101199001011234")
        assert len(result) == 18
        assert result.startswith("3101")
        assert result.endswith("1234")
        assert "*" * 10 in result

    def test_mask_tax_no(self):
        result = DataMaskPolicy.mask_tax_no("91110108MA1234567")
        assert result.startswith("9111")
        assert result.endswith("4567")

    def test_mask_tax_no_short(self):
        assert DataMaskPolicy.mask_tax_no("short") == "****"


class TestRoleVisibility:
    def test_admin_can_view_all_levels(self):
        assert DataMaskPolicy.can_view(DataLevel.L5_SECRET, "ADMIN") is True
        assert DataMaskPolicy.can_view(DataLevel.L1_PUBLIC, "ADMIN") is True

    def test_finance_up_to_l4(self):
        assert DataMaskPolicy.can_view(DataLevel.L4_CONFIDENTIAL, "FINANCE") is True
        assert DataMaskPolicy.can_view(DataLevel.L5_SECRET, "FINANCE") is False

    def test_manager_up_to_l3(self):
        assert DataMaskPolicy.can_view(DataLevel.L3_SENSITIVE, "MANAGER") is True
        assert DataMaskPolicy.can_view(DataLevel.L4_CONFIDENTIAL, "MANAGER") is False

    def test_operator_up_to_l2(self):
        assert DataMaskPolicy.can_view(DataLevel.L2_INTERNAL, "OPERATOR") is True
        assert DataMaskPolicy.can_view(DataLevel.L3_SENSITIVE, "OPERATOR") is False

    def test_customer_only_l1(self):
        assert DataMaskPolicy.can_view(DataLevel.L1_PUBLIC, "CUSTOMER") is True
        assert DataMaskPolicy.can_view(DataLevel.L2_INTERNAL, "CUSTOMER") is False

    def test_unknown_role_defaults_to_l1(self):
        assert DataMaskPolicy.can_view(DataLevel.L1_PUBLIC, "UNKNOWN_ROLE") is True
        assert DataMaskPolicy.can_view(DataLevel.L2_INTERNAL, "UNKNOWN_ROLE") is False


class TestApplyMask:
    def test_no_mask_when_role_has_clearance(self):
        result = DataMaskPolicy.apply_mask("张三", DataLevel.L2_INTERNAL, "ADMIN")
        assert result == "张三"

    def test_mask_when_role_insufficient(self):
        result = DataMaskPolicy.apply_mask("张三", DataLevel.L2_INTERNAL, "CUSTOMER")
        assert result == "张*"

    def test_none_value_returns_empty_string(self):
        result = DataMaskPolicy.apply_mask(None, DataLevel.L2_INTERNAL, "ADMIN")
        assert result == ""

    def test_l5_always_masked_for_non_admin(self):
        result = DataMaskPolicy.apply_mask("secret_data", DataLevel.L5_SECRET, "FINANCE")
        assert result == "***"
