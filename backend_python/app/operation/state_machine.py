# =============================================================================
# Chuanliang Supply Chain System — Operation State Machines
# =============================================================================

from app.shared.exceptions import InvalidStateTransitionException


# =====================================================================
# Business Order Status Transitions
# =====================================================================

BUSINESS_ORDER_TRANSITIONS: dict[str, list[str]] = {
    "CREATED": ["IN_PROGRESS", "CANCELLED", "ARCHIVED"],
    "IN_PROGRESS": ["PENDING_CONFIRMATION", "COMPLETED", "ABNORMAL", "CANCELLED"],
    "PENDING_CONFIRMATION": ["COMPLETED", "IN_PROGRESS", "ABNORMAL", "CANCELLED"],
    "COMPLETED": ["ARCHIVED"],
    "ABNORMAL": ["IN_PROGRESS", "CANCELLED", "ARCHIVED"],
    "CANCELLED": [],  # Terminal
    "ARCHIVED": [],   # Terminal
}


# =====================================================================
# International Transport Status Transitions
# =====================================================================

INTL_TRANSPORT_TRANSITIONS: dict[str, list[str]] = {
    "PENDING": ["BOOKED", "ABNORMAL"],
    "BOOKED": ["SHIPPED", "ABNORMAL"],
    "SHIPPED": ["ARRIVED", "ABNORMAL"],
    "ARRIVED": ["COMPLETED", "ABNORMAL"],
    "ABNORMAL": ["PENDING", "BOOKED"],
    "COMPLETED": [],  # Terminal
}


# =====================================================================
# Domestic Transport Status Transitions
# =====================================================================

DOMESTIC_TRANSPORT_TRANSITIONS: dict[str, list[str]] = {
    "PENDING": ["DISPATCHED", "ABNORMAL"],
    "DISPATCHED": ["PICKED_UP", "ABNORMAL"],
    "PICKED_UP": ["IN_TRANSIT", "ABNORMAL"],
    "IN_TRANSIT": ["DELIVERED", "ABNORMAL"],
    "DELIVERED": [],
    "ABNORMAL": ["PENDING", "DISPATCHED"],
}


# =====================================================================
# Customs Status Transitions
# =====================================================================

CUSTOMS_TRANSITIONS: dict[str, list[str]] = {
    "PENDING": ["SUBMITTED", "ABNORMAL"],
    "SUBMITTED": ["UNDER_REVIEW", "ABNORMAL"],
    "UNDER_REVIEW": ["RELEASED", "ABNORMAL"],
    "RELEASED": [],
    "ABNORMAL": ["PENDING", "SUBMITTED"],
}


# =====================================================================
# Certificate Status Transitions
# =====================================================================

CERTIFICATE_TRANSITIONS: dict[str, list[str]] = {
    "PENDING": ["APPLIED", "EXPIRED"],
    "APPLIED": ["ISSUED", "EXPIRED"],
    "ISSUED": ["VERIFIED", "EXPIRED"],
    "VERIFIED": [],
    "EXPIRED": [],
}


# =====================================================================
# Status Transition Validator
# =====================================================================


def validate_transition(
    current_status: str,
    target_status: str,
    transition_map: dict[str, list[str]],
    entity_name: str = "资源",
) -> bool:
    """Validate that a status transition is allowed.

    Args:
        current_status: Current status of the entity.
        target_status: Desired new status.
        transition_map: Dict mapping current → allowed next statuses.
        entity_name: Human-readable entity name for error messages.

    Returns:
        True if the transition is valid.

    Raises:
        InvalidStateTransitionException: If the transition is not allowed.
    """
    if current_status not in transition_map:
        raise InvalidStateTransitionException(current_status, target_status)

    allowed = transition_map[current_status]
    if target_status not in allowed:
        raise InvalidStateTransitionException(
            current=current_status,
            target=target_status,
        )
    return True
