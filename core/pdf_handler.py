# core/pdf_handler.py
"""
PDF text extraction (Phase-5 Stable)

- Deterministic
- No RL dependency
"""

import pdfplumber
import io


def extract_text_from_pdf(uploaded_file) -> str:
    if uploaded_file is None:
        return ""

    try:
        text = ""
        with pdfplumber.open(io.BytesIO(uploaded_file.read())) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
        return text.strip()

    except Exception as e:
        return f"Error extracting PDF text: {e}"
