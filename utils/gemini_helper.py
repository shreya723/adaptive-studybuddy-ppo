# utils/gemini_helper.py
"""
Helper module to interact with Google Gemini LLM.
Handles API configuration, key loading, and content generation.
"""

import os
from dotenv import load_dotenv
import google.generativeai as genai

# Load .env variables locally for development
load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

api_ready = False
_config_issue = ""

# Attempt to configure Gemini API
if GEMINI_API_KEY:
    try:
        genai.configure(api_key=GEMINI_API_KEY)
        api_ready = True
    except Exception as err:
        _config_issue = str(err)
        api_ready = False
else:
    _config_issue = "GEMINI_API_KEY is not set in environment variables."

# Default model for StudyBuddy
MODEL_NAME = "models/gemini-2.5-flash"


def generate_response(prompt_text: str) -> str:
    """
    Generate AI response using Gemini 2.5 Flash model.

    Args:
        prompt_text (str): The prompt/question to send to the model.

    Returns:
        str: The AI-generated response text, or an error message.
    """
    if not api_ready:
        return (
            "❌ Gemini API not configured. "
            "Please set GEMINI_API_KEY in your environment or Streamlit secrets. "
            f"Details: {_config_issue}"
        )

    try:
        model = genai.GenerativeModel(MODEL_NAME)
        result = model.generate_content(prompt_text)
        return result.text.strip() if result and getattr(result, "text", None) else "⚠️ No response generated."
    except Exception as e:
        return f"❌ Error generating response: {e}"
