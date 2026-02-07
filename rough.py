# rough.py
"""
Temporary testing playground for StudyBuddy features.
Use this file to experiment with API calls, prompts, or UI elements
before integrating them into main.py or core modules.
"""

import google.generativeai as genai
import os

# Load API key from environment (make sure .env has GEMINI_API_KEY)
GEMINI_KEY = os.getenv("GEMINI_API_KEY")
if GEMINI_KEY:
    genai.configure(api_key=GEMINI_KEY)
else:
    print("❌ GEMINI_API_KEY not found. Please set it in your environment variables.")

# Initialize Gemini 2.5 Flash model
study_model = genai.GenerativeModel("models/gemini-2.5-flash")

# Sample prompt for testing
test_prompt = "Explain how a neural network adjusts its weights during training."

# Generate and print response
try:
    response = study_model.generate_content(test_prompt)
    output_text = response.text.strip() if response and getattr(response, "text", None) else "⚠️ No response generated."
    print("💡 StudyBuddy Test Response:\n", output_text)
except Exception as err:
    print(f"❌ Error while generating response: {err}")
