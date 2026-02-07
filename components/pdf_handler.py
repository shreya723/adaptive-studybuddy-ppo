# components/pdf_handler.py
import streamlit as st
from PyPDF2 import PdfReader

def handle_pdf_upload():
    """
    Upload a PDF, extract text, allow optional editing, and return content with user instructions.

    Returns:
        tuple: (extracted_text, user_extra_prompt, summarize_clicked)
    """
    uploaded_file = st.file_uploader("📄 Upload your study material (PDF)", type=["pdf"])
    pdf_text = ""
    user_extra_prompt = ""

    if not uploaded_file:
        return None, None, False

    # Extract text from PDF
    with st.spinner("📖 Extracting text from PDF…"):
        try:
            reader = PdfReader(uploaded_file)
            for page in reader.pages:
                pdf_text += page.extract_text() or ""
        except Exception as e:
            st.error(f"❌ Failed to read PDF: {e}")
            return None, None, False

    st.success("✅ PDF successfully processed!")

    # Initialize session storage for text
    last_file_name = uploaded_file.name if hasattr(uploaded_file, "name") else None
    if ("pdf_raw" not in st.session_state) or (st.session_state.get("last_file_name") != last_file_name):
        st.session_state["pdf_raw"] = pdf_text
        st.session_state["pdf_preview"] = pdf_text[:3000]
        st.session_state["last_file_name"] = last_file_name

    # Editable preview for user
    st.markdown("### ✏️ Review & Edit Extracted Text")
    st.text_area(
        "Edit the text below (optional):",
        value=st.session_state.get("pdf_preview", ""),
        height=300,
        help="You can modify, trim, or annotate the text before summarizing.",
        key="pdf_preview"
    )

    # Show character counts
    raw_len = len(st.session_state.get("pdf_raw", "").strip())
    edited_len = len(st.session_state.get("pdf_preview", "").strip())
    st.caption(f"Original text: {raw_len} chars — Current editable: {edited_len} chars")
    if raw_len < 50:
        st.info("⚠️ Extracted text is very short. Summarization may not work properly.")

    # Custom instructions for AI summarizer
    st.markdown("### 🎯 Extra Instructions")
    user_extra_prompt = st.text_input(
        "Any specific focus for the summary? (e.g., 'Exam-ready', 'Focus on examples')",
        placeholder="Leave blank for general summary"
    )

    # Buttons for Summarize or Clear
    col1, col2 = st.columns(2)
    summarize_clicked = False

    with col1:
        if st.button("🚀 Summarize", key="summarize_btn"):
            edited_text = st.session_state.get("pdf_preview", "").strip()
            text_to_use = edited_text if edited_text != pdf_text[:3000] else pdf_text

            if text_to_use and len(text_to_use) >= 50:
                summarize_clicked = True
                return text_to_use, user_extra_prompt, summarize_clicked
            else:
                st.warning("⚠️ PDF text too short for summarization.")
                return None, None, False

    with col2:
        if st.button("🔄 Clear Upload", key="clear_btn"):
            for k in ("pdf_raw", "pdf_preview", "last_file_name"):
                if k in st.session_state:
                    del st.session_state[k]
            st.experimental_rerun()

    return st.session_state.get("pdf_preview", pdf_text[:3000]), user_extra_prompt, summarize_clicked

