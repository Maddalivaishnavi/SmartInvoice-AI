
from datetime import date, timedelta
from decimal import Decimal

from app.validators import determine_review_status


def test_valid_invoice_is_processed():
    status, reason = determine_review_status(
        invoice_date=date.today(),
        total_amount=Decimal("1500.00"),
    )

    assert status == "PROCESSED"
    assert reason is None


def test_missing_total_needs_review():
    status, reason = determine_review_status(
        invoice_date=date.today(),
        total_amount=None,
    )

    assert status == "NEEDS_HUMAN_REVIEW"
    assert "Total amount" in reason


def test_future_invoice_date_needs_review():
    future_date = date.today() + timedelta(days=5)

    status, reason = determine_review_status(
        invoice_date=future_date,
        total_amount=Decimal("1500.00"),
    )

    assert status == "NEEDS_HUMAN_REVIEW"
    assert "future" in reason


def test_missing_invoice_date_needs_review():
    status, reason = determine_review_status(
        invoice_date=None,
        total_amount=Decimal("1500.00"),
    )

    assert status == "NEEDS_HUMAN_REVIEW"
    assert "Invoice date" in reason
