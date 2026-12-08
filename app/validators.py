
from datetime import date
from decimal import Decimal
from typing import Optional


def determine_review_status(
    invoice_date: Optional[date],
    total_amount: Optional[Decimal],
) -> tuple[str, Optional[str]]:
    """
    Decide whether an invoice can be processed automatically
    or needs human review.
    """

    reasons = []

    if total_amount is None:
        reasons.append("Total amount could not be extracted.")

    if invoice_date is None:
        reasons.append("Invoice date could not be extracted.")
    elif invoice_date > date.today():
        reasons.append("Invoice date is in the future.")

    if reasons:
        return "NEEDS_HUMAN_REVIEW", " ".join(reasons)

    return "PROCESSED", None
