
from datetime import date
from decimal import Decimal
from typing import Literal, Optional

from pydantic import BaseModel, Field


class InvoiceExtraction(BaseModel):
    vendor_name: Optional[str] = None
    invoice_date: Optional[date] = None
    total_amount: Optional[Decimal] = None
    tax_amount: Optional[Decimal] = None


class InvoiceResult(InvoiceExtraction):
    status: Literal["PROCESSED", "NEEDS_HUMAN_REVIEW"]
    review_reason: Optional[str] = None
    source_filename: str
