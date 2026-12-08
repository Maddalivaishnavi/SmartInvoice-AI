
import json
import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai
from google.genai import types

from app.schemas import InvoiceExtraction


load_dotenv()

MODEL_NAME = "gemini-3.5-flash-lite"

EXTRACTION_PROMPT = """
You are an invoice data extraction assistant.

Read the attached invoice and extract these four fields:
1. vendor_name
2. invoice_date (format: YYYY-MM-DD)
3. total_amount
4. tax_amount

Rules:
- Extract only information that is visibly present in the invoice.
- Do not guess or calculate missing values.
- If a field is missing or unclear, return null.
- Return monetary amounts as strings containing only the numeric value.
- Do not include currency symbols or thousands separators.
- Return only the requested structured JSON.
"""

INVOICE_JSON_SCHEMA = {
    "type": "OBJECT",
    "properties": {
        "vendor_name": {"type": ["STRING", "NULL"]},
        "invoice_date": {"type": ["STRING", "NULL"]},
        "total_amount": {"type": ["STRING", "NULL"]},
        "tax_amount": {"type": ["STRING", "NULL"]},
    },
    "required": [
        "vendor_name",
        "invoice_date",
        "total_amount",
        "tax_amount",
    ],
}


def extract_invoice(file_path: str | Path) -> InvoiceExtraction:
    """Extract invoice fields from a PDF or image using Gemini."""

    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise ValueError(
            "GEMINI_API_KEY is missing. Check your .env file."
        )

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"Invoice file not found: {path}")

    allowed_types = {
        ".pdf": "application/pdf",
        ".png": "image/png",
        ".jpg": "image/jpeg",
        ".jpeg": "image/jpeg",
        ".webp": "image/webp",
    }

    mime_type = allowed_types.get(path.suffix.lower())

    if mime_type is None:
        raise ValueError("Unsupported file type. Use PDF, PNG, JPG, or WEBP.")

    file_bytes = path.read_bytes()

    client = genai.Client(api_key=api_key)

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=[
            types.Part.from_text(text=EXTRACTION_PROMPT),
            types.Part.from_bytes(
                data=file_bytes,
                mime_type=mime_type,
            ),
        ],
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_json_schema=INVOICE_JSON_SCHEMA,
        ),
    )

    if not response.text:
        raise ValueError("Gemini returned an empty response.")

    extracted_data = json.loads(response.text)

    return InvoiceExtraction.model_validate(extracted_data)
