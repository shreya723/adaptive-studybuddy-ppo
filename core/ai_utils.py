# core/ai_utils.py
"""
Handles API selection, loading keys, and initializing the LLM clients.
Supports OpenAI and Gemini APIs.
"""

import os
from dotenv import load_dotenv
from openai import OpenAI
import google.generativeai as genai

# Load environment variables from .env
load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")


def get_llm_client(api_choice="openai"):
    """
    Initialize and return the language model client based on the selected API.

    Args:
        api_choice (str): "openai" or "gemini"

    Returns:
        tuple: (client_object, api_name)

    Raises:
        ValueError: If API key is missing or invalid API choice
    """
    api_choice = api_choice.strip().lower()

    if api_choice == "openai":
        if not OPENAI_API_KEY:
            raise ValueError("❌ OpenAI API key not found in environment.")
        client = OpenAI(api_key=OPENAI_API_KEY)
        return client, "OpenAI"

    elif api_choice == "gemini":
        if not GEMINI_API_KEY:
            raise ValueError("❌ Gemini API key not found in environment.")
        genai.configure(api_key=GEMINI_API_KEY)
        return genai, "Gemini"

    else:
        raise ValueError("Invalid API selection. Choose 'openai' or 'gemini'.")


# Development status logs
print("🔑 OpenAI API key present:", bool(OPENAI_API_KEY))
print("🔑 Gemini API key present:", bool(GEMINI_API_KEY))



