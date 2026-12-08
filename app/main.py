
from pathlib import Path
from tempfile import NamedTemporaryFile

from fastapi import FastAPI, File, HTTPException, UploadFile

from app.database import (
    get_all_invoices,
    get_invoice_counts,
    initialize_database,
    save_invoice,
)
from app.schemas import InvoiceResult
from app.services.invoice_extractor import extract_invoice
from app.validators import determine_review_status


app = FastAPI(
    title="SmartInvoice AI",
    description="AI-powered invoice extraction and validation",
    version="1.0.0",
)

ALLOWED_EXTENSIONS = {".pdf", ".png", ".jpg", ".jpeg", ".webp"}
MAX_FILE_SIZE = 10 * 1024 * 1024  # 10 MB


@app.on_event("startup")
def startup():
    initialize_database()


@app.get("/")
def home():
    return {"message": "SmartInvoice AI API is running!"}


@app.post("/invoices/upload")
async def upload_invoice(file: UploadFile = File(...)):
    extension = Path(file.filename or "").suffix.lower()

    if extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail="Unsupported file type. Upload a PDF or image.",
        )

    file_bytes = await file.read()

    if not file_bytes:
        raise HTTPException(status_code=400, detail="Uploaded file is empty.")

    if len(file_bytes) > MAX_FILE_SIZE:
        raise HTTPException(status_code=413, detail="File exceeds 10 MB.")

    temp_path = None

    try:
        with NamedTemporaryFile(
            suffix=extension, delete=False
        ) as temp_file:
            temp_file.write(file_bytes)
            temp_path = Path(temp_file.name)

        extracted = extract_invoice(temp_path)

        status, reason = determine_review_status(
            extracted.invoice_date,
            extracted.total_amount,
        )

        result = InvoiceResult(
            **extracted.model_dump(),
            status=status,
            review_reason=reason,
            source_filename=Path(file.filename or "invoice").name,
        )

        invoice_id = save_invoice(result)

        return {
            "message": "Invoice processed successfully",
            "invoice_id": invoice_id,
            "invoice": result.model_dump(mode="json"),
        }

    except Exception as exc:
        raise HTTPException(
            status_code=500,
            detail=f"Invoice processing failed: {str(exc)}",
        ) from exc

    finally:
        if temp_path and temp_path.exists():
            temp_path.unlink()


@app.get("/invoices")
def list_invoices():
    return get_all_invoices()


@app.get("/invoices/counts")
def invoice_counts():
    return get_invoice_counts()
