
import sqlite3
from pathlib import Path
from typing import Optional

from app.schemas import InvoiceResult


DATABASE_PATH = Path(__file__).resolve().parent.parent / "invoices.db"


def get_connection():
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database():
    with get_connection() as connection:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS invoices (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                source_filename TEXT NOT NULL,
                vendor_name TEXT,
                invoice_date TEXT,
                total_amount TEXT,
                tax_amount TEXT,
                status TEXT NOT NULL,
                review_reason TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
            """
        )


def save_invoice(invoice: InvoiceResult) -> int:
    with get_connection() as connection:
        cursor = connection.execute(
            """
            INSERT INTO invoices (
                source_filename,
                vendor_name,
                invoice_date,
                total_amount,
                tax_amount,
                status,
                review_reason
            )
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (
                invoice.source_filename,
                invoice.vendor_name,
                invoice.invoice_date.isoformat()
                if invoice.invoice_date else None,
                str(invoice.total_amount)
                if invoice.total_amount is not None else None,
                str(invoice.tax_amount)
                if invoice.tax_amount is not None else None,
                invoice.status,
                invoice.review_reason,
            ),
        )
        return cursor.lastrowid


def get_all_invoices():
    with get_connection() as connection:
        rows = connection.execute(
            "SELECT * FROM invoices ORDER BY id DESC"
        ).fetchall()
        return [dict(row) for row in rows]


def get_invoice_counts():
    with get_connection() as connection:
        rows = connection.execute(
            """
            SELECT status, COUNT(*) AS count
            FROM invoices
            GROUP BY status
            """
        ).fetchall()
        return {row["status"]: row["count"] for row in rows}
