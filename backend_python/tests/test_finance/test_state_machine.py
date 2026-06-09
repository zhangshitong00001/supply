# =============================================================================
# Chuanliang Supply Chain System — Finance State Machine Tests
# =============================================================================

import pytest
from app.shared.exceptions import InvalidStateTransitionException
from app.finance.state_machine import (
    AR_TRANSITIONS,
    AP_TRANSITIONS,
    validate_ar_transition,
    validate_ap_transition,
)


class TestARTransitions:
    def test_pending_entry_to_pending_review(self):
        assert validate_ar_transition("PENDING_ENTRY", "PENDING_REVIEW") is True

    def test_pending_entry_to_cancelled(self):
        assert validate_ar_transition("PENDING_ENTRY", "CANCELLED") is True

    def test_pending_entry_to_collected_invalid(self):
        with pytest.raises(InvalidStateTransitionException) as exc:
            validate_ar_transition("PENDING_ENTRY", "COLLECTED")
        assert "PENDING_ENTRY" in str(exc.value)
        assert "COLLECTED" in str(exc.value)

    def test_reviewed_to_invoiced(self):
        assert validate_ar_transition("REVIEWED", "INVOICED") is True

    def test_reviewed_can_go_back_to_pending_review(self):
        assert validate_ar_transition("REVIEWED", "PENDING_REVIEW") is True

    def test_invoiced_to_collected(self):
        assert validate_ar_transition("INVOICED", "COLLECTED") is True

    def test_invoiced_can_go_back_to_reviewed(self):
        assert validate_ar_transition("INVOICED", "REVIEWED") is True

    def test_collected_to_completed(self):
        assert validate_ar_transition("COLLECTED", "COMPLETED") is True

    def test_collected_can_go_back_to_invoiced(self):
        assert validate_ar_transition("COLLECTED", "INVOICED") is True

    def test_completed_terminal(self):
        with pytest.raises(InvalidStateTransitionException):
            validate_ar_transition("COMPLETED", "PENDING_ENTRY")

    def test_cancelled_terminal(self):
        with pytest.raises(InvalidStateTransitionException):
            validate_ar_transition("CANCELLED", "PENDING_ENTRY")

    def test_unknown_status(self):
        with pytest.raises(InvalidStateTransitionException):
            validate_ar_transition("UNKNOWN", "PENDING_REVIEW")


class TestAPTransitions:
    def test_pending_entry_to_pending_review(self):
        assert validate_ap_transition("PENDING_ENTRY", "PENDING_REVIEW") is True

    def test_reviewed_to_invoiced(self):
        assert validate_ap_transition("REVIEWED", "INVOICED") is True

    def test_invoiced_to_paid(self):
        assert validate_ap_transition("INVOICED", "PAID") is True

    def test_paid_to_completed(self):
        assert validate_ap_transition("PAID", "COMPLETED") is True

    def test_paid_can_go_back_to_invoiced(self):
        assert validate_ap_transition("PAID", "INVOICED") is True

    def test_completed_terminal(self):
        with pytest.raises(InvalidStateTransitionException):
            validate_ap_transition("COMPLETED", "PENDING_ENTRY")

    def test_cancelled_terminal(self):
        with pytest.raises(InvalidStateTransitionException):
            validate_ap_transition("CANCELLED", "PENDING_ENTRY")

    def test_unknown_status(self):
        with pytest.raises(InvalidStateTransitionException):
            validate_ap_transition("UNKNOWN", "PENDING_REVIEW")
