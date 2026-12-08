
import httpx
import streamlit as st


API_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="SmartInvoice AI",
    page_icon="🧾",
    layout="wide",
)

st.title("🧾 SmartInvoice AI")
st.write("AI-powered invoice extraction and human review system")

st.divider()

st.subheader("Upload an invoice")

uploaded_file = st.file_uploader(
    "Choose a PDF or image",
    type=["pdf", "png", "jpg", "jpeg", "webp"],
)

if uploaded_file is not None:
    st.write(f"Selected file: **{uploaded_file.name}**")

    if st.button("Extract invoice details", type="primary"):
        with st.spinner("Reading invoice with Gemini..."):
            try:
                response = httpx.post(
                    f"{API_URL}/invoices/upload",
                    files={
                        "file": (
                            uploaded_file.name,
                            uploaded_file.getvalue(),
                            uploaded_file.type or "application/octet-stream",
                        )
                    },
                    timeout=120,
                )

                if response.status_code == 200:
                    result = response.json()
                    invoice = result["invoice"]

                    st.success("Invoice processed and saved!")

                    if invoice["status"] == "NEEDS_HUMAN_REVIEW":
                        st.warning(
                            f"Human review required: "
                            f"{invoice['review_reason']}"
                        )
                    else:
                        st.success("No human review required.")

                    st.subheader("Extracted information")
                    st.json(invoice)

                else:
                    st.error(
                        f"Processing failed ({response.status_code}): "
                        f"{response.text}"
                    )

            except httpx.RequestError as exc:
                st.error(f"Could not connect to the API: {exc}")

st.divider()

st.subheader("Invoice database")

if st.button("Refresh invoice records"):
    st.rerun()

try:
    response = httpx.get(f"{API_URL}/invoices", timeout=15)
    response.raise_for_status()
    invoices = response.json()

    count_response = httpx.get(
        f"{API_URL}/invoices/counts",
        timeout=15,
    )
    count_response.raise_for_status()
    counts = count_response.json()

    col1, col2, col3 = st.columns(3)

    col1.metric("Total invoices", len(invoices))
    col2.metric("Processed", counts.get("PROCESSED", 0))
    col3.metric(
        "Needs human review",
        counts.get("NEEDS_HUMAN_REVIEW", 0),
    )

    if invoices:
        st.json(invoices, expanded=False)
    else:
        st.info("No invoices have been uploaded yet.")

except httpx.RequestError:
    st.warning("Start the FastAPI server to view invoice records.")
except httpx.HTTPStatusError as exc:
    st.error(f"Database request failed: {exc}")
