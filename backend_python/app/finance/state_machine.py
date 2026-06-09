# =============================================================================
# Chuanliang Supply Chain System — Finance State Machines
# =============================================================================

from app.shared.exceptions import InvalidStateTransitionException


AR_TRANSITIONS: dict[str, list[str]] = {
    "PENDING_ENTRY": ["PENDING_REVIEW", "CANCELLED"],
    "PENDING_REVIEW": ["REVIEWED", "PENDING_ENTRY", "CANCELLED"],
    "REVIEWED": ["INVOICED", "PENDING_REVIEW", "CANCELLED"],
    "INVOICED": ["COLLECTED", "REVIEWED", "CANCELLED"],
    "COLLECTED": ["COMPLETED", "INVOICED"],
    "COMPLETED": [],
    "CANCELLED": [],
}


AP_TRANSITIONS: dict[str, list[str]] = {
    "PENDING_ENTRY": ["PENDING_REVIEW", "CANCELLED"],
    "PENDING_REVIEW": ["REVIEWED", "PENDING_ENTRY", "CANCELLED"],
    "REVIEWED": ["INVOICED", "PENDING_REVIEW", "CANCELLED"],
    "INVOICED": ["PAID", "REVIEWED", "CANCELLED"],
    "PAID": ["COMPLETED", "INVOICED"],
    "COMPLETED": [],
    "CANCELLED": [],
}


def validate_ar_transition(current: str, target: str) -> bool:
    if current not in AR_TRANSITIONS:
        raise InvalidStateTransitionException(current, target)
    allowed = AR_TRANSITIONS[current]
    if target not in allowed:
        raise InvalidStateTransitionException(current, target)
    return True


def validate_ap_transition(current: str, target: str) -> bool:
    if current not in AP_TRANSITIONS:
        raise InvalidStateTransitionException(current, target)
    allowed = AP_TRANSITIONS[current]
    if target not in allowed:
        raise InvalidStateTransitionException(current, target)
    return True
