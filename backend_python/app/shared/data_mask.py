# =============================================================================
# Chuanliang Supply Chain System — Data Masking (5-Level)
# =============================================================================
#
# Data sensitivity levels:
#   L1 (Public)      — no masking
#   L2 (Internal)    — name masking: 张**
#   L3 (Sensitive)   — phone masking: 138****8888
#   L4 (Confidential)— email/bank/tax masking: j***@example.com / ****1234
#   L5 (Secret)      — never returned in API responses
#
# Role visibility:
#   ADMIN       → all levels
#   FINANCE     → up to L4
#   MANAGER     → up to L3
#   OPERATOR    → up to L2
#   SALES       → up to L2
#   CUSTOMER    → L1 only
#   SUPPLIER    → L1 only
#   DRIVER      → L1 only
# =============================================================================

from enum import IntEnum
import re
import logging

logger = logging.getLogger(__name__)


class DataLevel(IntEnum):
    L1_PUBLIC = 1
    L2_INTERNAL = 2
    L3_SENSITIVE = 3
    L4_CONFIDENTIAL = 4
    L5_SECRET = 5


# Maximum data level each role can see unmasked
ROLE_MAX_LEVEL: dict[str, DataLevel] = {
    "ADMIN": DataLevel.L5_SECRET,
    "FINANCE": DataLevel.L4_CONFIDENTIAL,
    "MANAGER": DataLevel.L3_SENSITIVE,
    "OPERATOR": DataLevel.L2_INTERNAL,
    "SALES": DataLevel.L2_INTERNAL,
    "CUSTOMER": DataLevel.L1_PUBLIC,
    "SUPPLIER": DataLevel.L1_PUBLIC,
    "DRIVER": DataLevel.L1_PUBLIC,
}


class DataMaskPolicy:
    """Centralized data masking policy with role-based visibility."""

    # ========================
    # Individual mask functions
    # ========================

    @staticmethod
    def mask_name(name: str) -> str:
        """张三 → 张**"""
        if not name or len(name) <= 1:
            return name or ""
        return name[0] + "*" * (len(name) - 1)

    @staticmethod
    def mask_phone(phone: str) -> str:
        """13812348888 → 138****8888"""
        if not phone or len(phone) < 7:
            return phone or ""
        return phone[:3] + "****" + phone[-4:]

    @staticmethod
    def mask_email(email: str) -> str:
        """john.smith@example.com → j***@example.com"""
        if not email or "@" not in email:
            return email or ""
        local, domain = email.split("@", 1)
        return local[0] + "***@" + domain

    @staticmethod
    def mask_bank_account(account: str) -> str:
        """6222021234567890 → ****7890"""
        if not account:
            return ""
        if len(account) <= 4:
            return "****"
        return "****" + account[-4:]

    @staticmethod
    def mask_id_card(id_card: str) -> str:
        """310101199001011234 → 3101**********1234"""
        if not id_card or len(id_card) < 8:
            return id_card or ""
        return id_card[:4] + "*" * (len(id_card) - 8) + id_card[-4:]

    @staticmethod
    def mask_tax_no(tax_no: str) -> str:
        """91110108MA1234567 → 9111*********4567"""
        if not tax_no or len(tax_no) <= 8:
            return "****"
        return tax_no[:4] + "*" * (len(tax_no) - 8) + tax_no[-4:]

    # ========================
    # Role-based masking
    # ========================

    @classmethod
    def can_view(cls, data_level: DataLevel, role: str) -> bool:
        """Check if a role can view data at the given sensitivity level."""
        max_level = ROLE_MAX_LEVEL.get(role, DataLevel.L1_PUBLIC)
        return max_level >= data_level

    @classmethod
    def apply_mask(cls, value: str | None, data_level: DataLevel, role: str) -> str:
        """Apply masking if the role does not have sufficient clearance."""
        if value is None:
            return ""
        if cls.can_view(data_level, role):
            return value

        # Select mask function by level
        mask_map = {
            DataLevel.L2_INTERNAL: cls.mask_name,
            DataLevel.L3_SENSITIVE: cls.mask_phone,
            DataLevel.L4_CONFIDENTIAL: cls.mask_email,
        }
        mask_func = mask_map.get(data_level)
        if mask_func:
            return mask_func(value)
        return "***"

    @classmethod
    def mask_phone_for_role(cls, phone: str | None, role: str) -> str:
        return cls.apply_mask(phone, DataLevel.L3_SENSITIVE, role)

    @classmethod
    def mask_email_for_role(cls, email: str | None, role: str) -> str:
        return cls.apply_mask(email, DataLevel.L4_CONFIDENTIAL, role)

    @classmethod
    def mask_name_for_role(cls, name: str | None, role: str) -> str:
        return cls.apply_mask(name, DataLevel.L2_INTERNAL, role)

    @classmethod
    def mask_bank_for_role(cls, account: str | None, role: str) -> str:
        return cls.apply_mask(account, DataLevel.L4_CONFIDENTIAL, role)

    @classmethod
    def mask_tax_for_role(cls, tax_no: str | None, role: str) -> str:
        return cls.apply_mask(tax_no, DataLevel.L4_CONFIDENTIAL, role)

    # ========================
    # Log masking (always masked)
    # ========================

    @classmethod
    def mask_for_log(cls, text: str) -> str:
        """Mask sensitive data in log messages. Always masks regardless of role."""
        # Mask phone numbers (Chinese mobile: 1xx-xxxx-xxxx)
        text = re.sub(r"(1[3-9]\d)\d{4}(\d{4})", r"\1****\2", text)
        # Mask emails
        text = re.sub(r"([a-zA-Z0-9._%+-])[a-zA-Z0-9._%+-]*@", r"\1***@", text)
        # Mask ID card (18 digits)
        text = re.sub(r"(\d{4})\d{10}(\d{4})", r"\1**********\2", text)
        return text
