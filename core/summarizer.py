# core/summarizer.py
"""
Summarizer module for StudyBuddy.
Generates structured, exam-ready summaries from study material.

Phase-1.5:
- Explicit depth enforcement (short / medium / detailed)
- Prompt-controlled (non-learning, non-adaptive)
"""

from utils.gemini_helper import generate_response


def summarize_text(
    content: str,
    chat_context: str = "",
    summary_level: str = "medium",
    extra_instruction: str = ""
) -> str:
    """
    Produce a structured summary of study material.

    Args:
        content (str): The text to summarize.
        chat_context (str): Optional previous chat context.
        summary_level (str): 'short' | 'medium' | 'detailed'.
        extra_instruction (str): Optional additional guidance.

    Returns:
        str: Markdown-formatted academic summary.
    """

    # Guard clause for insufficient content
    if not content or len(content.strip()) < 50:
        return "The text is too short to summarize. Please provide more detailed material."

    # -----------------------------
    # Phase-1.5 Depth Enforcement
    # -----------------------------
    level_config = {
        "short": {
            "verbosity": "very concise",
            "bullet_limit": "1–2 bullets per section",
            "word_guidance": "Aim for 120–180 words total."
        },
        "medium": {
            "verbosity": "balanced and clear",
            "bullet_limit": "2–4 bullets per section",
            "word_guidance": "Aim for 250–350 words total."
        },
        "detailed": {
            "verbosity": "conceptually deep",
            "bullet_limit": "4–6 bullets per section with sub-points",
            "word_guidance": "Aim for 450–600 words total."
        }
    }

    # Defensive fallback
    if summary_level not in level_config:
        summary_level = "medium"

    depth_rules = level_config[summary_level]

    prompt = f"""
You are StudyBuddy, an academic summarization assistant.

Summary Depth Level:
{summary_level.upper()}

Enforced Depth Rules:
- Verbosity: {depth_rules['verbosity']}
- Bullet constraint: {depth_rules['bullet_limit']}
- Length guidance: {depth_rules['word_guidance']}

STRICT STRUCTURE (do not skip sections):

### 1. Core Definitions
### 2. Key Concepts / Points
### 3. Important Formulas / Diagrams (describe textually if needed)
### 4. Applications / Examples
### 5. Quick Revision Points
### 6. Practice Questions (2–3 conceptual questions)

Additional Instructions:
{extra_instruction}

Reference Chat Context (if useful):
{chat_context}

Content:
{content}

Important:
- Follow the depth rules strictly.
- Do NOT add extra sections.
- Keep language exam-oriented and academic.
"""

    return generate_response(prompt.strip())
