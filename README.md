# SmartInvoice AI — Invoice Extraction and Human Review System

## 1. Project Overview

SmartInvoice AI is an AI-powered invoice extraction and validation system designed to reduce manual invoice data entry.

Users can upload invoice PDFs or images. The application uses the Gemini API to extract important invoice information, validates the extracted data, assigns a processing status and stores the results in an SQLite database.

Invoices with missing total amounts, missing invoice dates or future invoice dates are flagged for human review.

### Key Features

- Upload invoice PDFs and images.
- AI-based extraction using the Gemini API.
- Extract vendor name, invoice date, total amount and tax amount.
- Validate extracted invoice information.
- Automatically flag invoices requiring human review.
- Store invoice records in an SQLite database.
- Display extraction results and database counts through a Streamlit dashboard.
- Provide REST API endpoints using FastAPI.

## 2. Technology Stack

| Component | Technology |
|---|---|
| Programming language | Python |
| Backend API | FastAPI |
| Frontend dashboard | Streamlit |
| AI extraction | Google Gemini API |
| Database | SQLite |
| PDF/image input | PyMuPDF and Pillow |
| Data validation | Pydantic |
| Testing | Pytest |
| Environment variables | python-dotenv |

## 3. Application Workflow

1. The user uploads an invoice PDF or image through the Streamlit dashboard.
2. Streamlit sends the file to the FastAPI upload endpoint.
3. The Gemini API analyses the invoice and extracts the required fields.
4. Pydantic validates the extracted data.
5. The validation module checks whether the invoice requires human review.
6. The invoice is assigned one of two statuses:
   - `PROCESSED`
   - `NEEDS_HUMAN_REVIEW`
7. The extracted information, status and review reason are saved in SQLite.
8. The dashboard displays the extraction result and database counts.

### Human Review Conditions

An invoice is marked `NEEDS_HUMAN_REVIEW` when:

- The total amount could not be extracted.
- The invoice date could not be extracted.
- The invoice date is in the future.

The application records the reason for human review.

## 4. Extracted Invoice Fields

| Field | Description |
|---|---|
| `vendor_name` | Name of the invoice vendor |
| `invoice_date` | Date mentioned on the invoice |
| `total_amount` | Total invoice amount |
| `tax_amount` | Tax amount mentioned on the invoice |
| `status` | Processing or human review status |
| `review_reason` | Reason for human review, if applicable |
| `source_filename` | Original uploaded filename |

## 5. Project Structure

```text
SmartInvoice-AI/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── database.py
│   ├── schemas.py
│   ├── validators.py
│   │
│   └── services/
│       ├── __init__.py
│       └── invoice_extractor.py
│
├── tests/
│   ├── __init__.py
│   └── test_validators.py
│
├── sample_invoices/
│
├── docs/
│
├── streamlit_app.py
├── create_sample_invoices.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## 6. Installation and Setup

### Prerequisites

- Python 3.10 or later.
- A Google Gemini API key.
- Git.

### Step 1: Clone the repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd SmartInvoice-AI
```

### Step 2: Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 3: Install dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 4: Configure the API key

Create a `.env` file in the project root directory.

Add:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Do not commit the `.env` file or share your API key publicly.

### Step 5: Generate sample invoices

```bash
python create_sample_invoices.py
```

This creates five mock invoice PDFs in the `sample_invoices/` directory.

## 7. Running the Application

### Start the FastAPI backend

```bash
python -m uvicorn app.main:app --reload
```

API base URL:

`http://127.0.0.1:8000`

Interactive API documentation:

`http://127.0.0.1:8000/docs`

### Start the Streamlit dashboard

Open a second terminal, activate the virtual environment and run:

```bash
python -m streamlit run streamlit_app.py
```

Dashboard URL:

`http://localhost:8501`

## 8. API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | Check API availability |
| POST | `/invoices/upload` | Upload and process an invoice |
| GET | `/invoices` | Retrieve saved invoice records |
| GET | `/invoices/counts` | Retrieve processing counts |

## 9. Database

The application uses SQLite to store extracted invoice information.

The database is initialized automatically when the FastAPI application starts.

The `invoices` table stores:

- Invoice ID
- Source filename
- Vendor name
- Invoice date
- Total amount
- Tax amount
- Processing status
- Human review reason
- Record creation timestamp

## 10. Testing and Validation

The application was tested using five synthetic invoice PDFs.

| Test invoice | Test scenario | Expected outcome |
|---|---|---|
| `invoice_01_valid.pdf` | All required information available | PROCESSED |
| `invoice_02_missing_total.pdf` | Total amount missing | NEEDS_HUMAN_REVIEW |
| `invoice_03_future_date.pdf` | Future invoice date | NEEDS_HUMAN_REVIEW |
| `invoice_04_missing_date.pdf` | Invoice date missing | NEEDS_HUMAN_REVIEW |
| `invoice_05_valid.pdf` | All required information available | PROCESSED |

### Automated Test Results

Run the tests using:

```bash
python -m pytest -v
```

Result:

- 4 automated validation tests passed.
- 0 automated validation tests failed.

The automated tests cover valid invoices, missing total amounts, future invoice dates and missing invoice dates.

### Five-Invoice Test Summary

| Metric | Result |
|---|---:|
| Total test invoices | 5 |
| Processed | 2 |
| Flagged for human review | 3 |
| Human review share | 60% |

These are results from a small synthetic test set, not a production pilot.

## 11. Pilot Metrics and Evaluation Plan

For a proposed pilot involving 100 invoices, the following metrics will be measured.

### Extraction Accuracy

Extraction accuracy will be calculated by comparing extracted field values against manually verified ground-truth values.

**Formula:**

`Extraction Accuracy = Correctly extracted field values / Total expected field values × 100`

Proposed target: Greater than 95%.

### Human Review Share

**Formula:**

`Human Review Share = Invoices flagged for human review / Total invoices processed × 100`

Proposed target: Less than 5%.

### Pilot Baseline and 30-Day Target

The following baseline is an illustrative assumption for planning purposes and has not been measured from an actual business workflow.

| Metric | Assumed baseline | 30-day target |
|---|---:|---:|
| Manual invoice data entry | 100% | Less than 10% |
| Extraction accuracy | Not measured | Greater than 95% |
| Human review share | Not measured | Less than 5% |

Actual pilot performance must be measured using a representative set of 100 invoices and manually verified ground truth.

## 12. Engineering & AI Log

### Tools Used

- Python and VS Code for development.
- FastAPI for backend API development.
- Streamlit for the user interface.
- Google Gemini API for invoice extraction.
- SQLite for persistent storage.
- Pytest for automated testing.
- AI assistance for implementation guidance, debugging and documentation.

### AI Contributions

AI assistance was used to support:

- Planning the application architecture.
- Developing the invoice extraction workflow.
- Structuring the extraction prompt and JSON response schema.
- Implementing validation logic.
- Writing and reviewing test cases.
- Troubleshooting integration issues.
- Preparing project documentation.

All generated code and suggestions were reviewed and tested during implementation.

### Design Decisions and Alternatives

**1. Gemini API for invoice extraction**

A vision-capable Gemini model was used to extract structured information from uploaded invoice files.

Alternative: Traditional OCR followed by regular-expression-based extraction.

Reason: A vision model can interpret invoice layouts and identify the requested fields without relying entirely on fixed text patterns.

**2. SQLite for storage**

SQLite was selected for this prototype because it is lightweight and does not require a separate database server.

Alternative: PostgreSQL for a larger multi-user deployment.

**3. Separate validation logic**

Invoice review conditions were implemented in a separate validation module instead of mixing them into the extraction service.

Reason: This makes the validation rules easier to test and maintain.

**4. Human review for uncertain records**

Missing or invalid critical fields are not silently guessed. Such invoices are flagged for human review.

Reason: This reduces the risk of storing incomplete or potentially incorrect invoice information as successfully processed.

### Rejected or Modified AI Suggestions

AI-generated suggestions were not accepted automatically.

The implementation was checked against the assignment requirements, and changes were made where necessary during debugging and integration.

No additional AI-generated implementation was retained as a verified production improvement without testing.

### Hardest Bugs and Their Resolution

**1. Gemini API availability error**

During testing, the Gemini API returned a `503 UNAVAILABLE` response due to temporary service demand.

The issue was investigated as an external API availability problem rather than an invoice validation or database issue. A subsequent request completed successfully.

**2. Streamlit and pandas display error**

The dashboard encountered a pandas initialization error while displaying database records through `st.dataframe()`.

The database records had already been saved successfully. The display was changed to use Streamlit's JSON rendering instead.

**Verification:** The dashboard subsequently displayed the invoice results and database counts correctly.

### Test Verifying the Validation Fix

The automated test suite in `tests/test_validators.py` verifies:

- Valid invoice data is marked `PROCESSED`.
- Missing total amounts trigger human review.
- Future invoice dates trigger human review.
- Missing invoice dates trigger human review.

All four automated tests passed.

## 13. Limitations and Future Improvements

- Evaluate extraction accuracy using a larger and more diverse invoice dataset.
- Add support for more invoice formats and languages.
- Introduce a human review interface for correcting extracted fields.
- Add duplicate invoice detection.
- Improve API error handling and retry behaviour for temporary model-service failures.
- Consider PostgreSQL for production deployment.
- Add authentication and role-based access control.
- Track extraction accuracy and review rates over time.

## 14. Conclusion

SmartInvoice AI demonstrates an invoice processing workflow that combines AI-based data extraction, validation, human review and database storage.

The prototype was tested using five synthetic invoices, and all four automated validation tests passed. It provides a foundation for evaluating invoice automation through a larger business pilot.
