# =============================================================================
# Chuanliang Supply Chain System — Operation State Machine Tests
# =============================================================================

import pytest
from app.shared.exceptions import InvalidStateTransitionException
from app.operation.state_machine import (
    BUSINESS_ORDER_TRANSITIONS,
    INTL_TRANSPORT_TRANSITIONS,
    DOMESTIC_TRANSPORT_TRANSITIONS,
    CUSTOMS_TRANSITIONS,
    CERTIFICATE_TRANSITIONS,
    validate_transition,
)


class TestBusinessOrderTransitions:
    def test_created_to_in_progress(self):
        assert validate_transition("CREATED", "IN_PROGRESS", BUSINESS_ORDER_TRANSITIONS) is True

    def test_created_to_cancelled(self):
        assert validate_transition("CREATED", "CANCELLED", BUSINESS_ORDER_TRANSITIONS) is True

    def test_created_to_completed_invalid(self):
        with pytest.raises(InvalidStateTransitionException):
            validate_transition("CREATED", "COMPLETED", BUSINESS_ORDER_TRANSITIONS)

    def test_in_progress_to_completed(self):
        assert validate_transition("IN_PROGRESS", "COMPLETED", BUSINESS_ORDER_TRANSITIONS) is True

    def test_in_progress_to_abnormal(self):
        assert validate_transition("IN_PROGRESS", "ABNORMAL", BUSINESS_ORDER_TRANSITIONS) is True

    def test_completed_terminal(self):
        """COMPLETED is terminal; no transitions allowed."""
        with pytest.raises(InvalidStateTransitionException):
            validate_transition("COMPLETED", "IN_PROGRESS", BUSINESS_ORDER_TRANSITIONS)

    def test_cancelled_terminal(self):
        with pytest.raises(InvalidStateTransitionException):
            validate_transition("CANCELLED", "CREATED", BUSINESS_ORDER_TRANSITIONS)

    def test_archived_terminal(self):
        with pytest.raises(InvalidStateTransitionException):
            validate_transition("ARCHIVED", "CREATED", BUSINESS_ORDER_TRANSITIONS)

    def test_completed_to_archived(self):
        assert validate_transition("COMPLETED", "ARCHIVED", BUSINESS_ORDER_TRANSITIONS) is True

    def test_abnormal_to_in_progress(self):
        assert validate_transition("ABNORMAL", "IN_PROGRESS", BUSINESS_ORDER_TRANSITIONS) is True

    def test_abnormal_to_archived(self):
        assert validate_transition("ABNORMAL", "ARCHIVED", BUSINESS_ORDER_TRANSITIONS) is True

    def test_unknown_current_status(self):
        with pytest.raises(InvalidStateTransitionException):
            validate_transition("UNKNOWN", "CREATED", BUSINESS_ORDER_TRANSITIONS)


class TestInternationalTransportTransitions:
    def test_pending_to_booked(self):
        assert validate_transition("PENDING", "BOOKED", INTL_TRANSPORT_TRANSITIONS) is True

    def test_shipped_to_arrived(self):
        assert validate_transition("SHIPPED", "ARRIVED", INTL_TRANSPORT_TRANSITIONS) is True

    def test_completed_terminal(self):
        with pytest.raises(InvalidStateTransitionException):
            validate_transition("COMPLETED", "PENDING", INTL_TRANSPORT_TRANSITIONS)

    def test_abnormal_recovery_to_pending(self):
        assert validate_transition("ABNORMAL", "PENDING", INTL_TRANSPORT_TRANSITIONS) is True


class TestDomesticTransportTransitions:
    def test_pending_to_dispatched(self):
        assert validate_transition("PENDING", "DISPATCHED", DOMESTIC_TRANSPORT_TRANSITIONS) is True

    def test_in_transit_to_delivered(self):
        assert validate_transition("IN_TRANSIT", "DELIVERED", DOMESTIC_TRANSPORT_TRANSITIONS) is True

    def test_delivered_terminal(self):
        with pytest.raises(InvalidStateTransitionException):
            validate_transition("DELIVERED", "PENDING", DOMESTIC_TRANSPORT_TRANSITIONS)

    def test_abnormal_to_dispatched(self):
        assert validate_transition("ABNORMAL", "DISPATCHED", DOMESTIC_TRANSPORT_TRANSITIONS) is True


class TestCustomsTransitions:
    def test_pending_to_submitted(self):
        assert validate_transition("PENDING", "SUBMITTED", CUSTOMS_TRANSITIONS) is True

    def test_under_review_to_released(self):
        assert validate_transition("UNDER_REVIEW", "RELEASED", CUSTOMS_TRANSITIONS) is True

    def test_released_terminal(self):
        with pytest.raises(InvalidStateTransitionException):
            validate_transition("RELEASED", "PENDING", CUSTOMS_TRANSITIONS)

    def test_abnormal_to_submitted(self):
        assert validate_transition("ABNORMAL", "SUBMITTED", CUSTOMS_TRANSITIONS) is True


class TestCertificateTransitions:
    def test_pending_to_applied(self):
        assert validate_transition("PENDING", "APPLIED", CERTIFICATE_TRANSITIONS) is True

    def test_applied_to_issued(self):
        assert validate_transition("APPLIED", "ISSUED", CERTIFICATE_TRANSITIONS) is True

    def test_issued_to_verified(self):
        assert validate_transition("ISSUED", "VERIFIED", CERTIFICATE_TRANSITIONS) is True

    def test_verified_terminal(self):
        with pytest.raises(InvalidStateTransitionException):
            validate_transition("VERIFIED", "PENDING", CERTIFICATE_TRANSITIONS)

    def test_expired_terminal(self):
        with pytest.raises(InvalidStateTransitionException):
            validate_transition("EXPIRED", "APPLIED", CERTIFICATE_TRANSITIONS)
