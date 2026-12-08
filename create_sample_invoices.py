
from pathlib import Path
import pymupdf


OUTPUT_DIR = Path("sample_invoices")
OUTPUT_DIR.mkdir(exist_ok=True)

invoices = [
    {
        "filename": "invoice_01_valid.pdf",
        "content": [
            "INVOICE",
            "Vendor: ABC Technologies Pvt Ltd",
            "Invoice Number: ABC-001",
            "Invoice Date: 2026-12-01",
            "Description: Software development services",
            "Subtotal: 10000.00",
            "Tax (GST): 1800.00",
            "Total Amount: 11800.00",
        ],
    },
    {
        "filename": "invoice_02_missing_total.pdf",
        "content": [
            "INVOICE",
            "Vendor: Bright Office Supplies",
            "Invoice Number: BOS-002",
            "Invoice Date: 2026-11-25",
            "Description: Office stationery",
            "Subtotal: 2500.00",
            "Tax (GST): 450.00",
            "Total Amount:",
        ],
    },
    {
        "filename": "invoice_03_future_date.pdf",
        "content": [
            "INVOICE",
            "Vendor: FutureTech Solutions",
            "Invoice Number: FTS-003",
            "Invoice Date: 2027-01-15",
            "Description: IT consulting",
            "Subtotal: 5000.00",
            "Tax (GST): 900.00",
            "Total Amount: 5900.00",
        ],
    },
    {
        "filename": "invoice_04_missing_date.pdf",
        "content": [
            "INVOICE",
            "Vendor: City Print Works",
            "Invoice Number: CPW-004",
            "Description: Printing services",
            "Subtotal: 3000.00",
            "Tax (GST): 540.00",
            "Total Amount: 3540.00",
        ],
    },
    {
        "filename": "invoice_05_valid.pdf",
        "content": [
            "TAX INVOICE",
            "Vendor: GreenLeaf Foods",
            "Invoice Number: GLF-005",
            "Invoice Date: 2026-12-05",
            "Description: Office refreshments",
            "Subtotal: 1500.00",
            "Tax (GST): 75.00",
            "Total Amount: 1575.00",
        ],
    },
]


for invoice in invoices:
    document = pymupdf.open()
    page = document.new_page()

    y_position = 70

    for line in invoice["content"]:
        page.insert_text(
            (70, y_position),
            line,
            fontsize=12,
        )
        y_position += 30

    output_path = OUTPUT_DIR / invoice["filename"]
    document.save(output_path)
    document.close()

    print(f"Created: {output_path}")

print("\nAll five sample invoices created successfully!")
