# core/quizzer.py
"""
Quiz module for StudyBuddy.

Phase-1.5 Enhancements:
- Explicit difficulty enforcement
- Controlled question count & complexity
- Structured evaluation output
- Score normalization (observational only)
"""

from utils.gemini_helper import generate_response
from typing import Dict


# -----------------------------
# Difficulty Configuration
# -----------------------------
DIFFICULTY_RULES = {
    "easy": {
        "question_count": "4–5",
        "cognitive_level": "Recall and basic understanding",
        "allowed_types": [
            "Multiple Choice",
            "True/False",
            "Fill-in-the-Blank"
        ]
    },
    "medium": {
        "question_count": "6–7",
        "cognitive_level": "Application and explanation",
        "allowed_types": [
            "Multiple Choice",
            "True/False",
            "Fill-in-the-Blank",
            "Short Answer"
        ]
    },
    "hard": {
        "question_count": "8–10",
        "cognitive_level": "Analysis, reasoning, and justification",
        "allowed_types": [
            "Multiple Choice",
            "Fill-in-the-Blank",
            "Short Answer",
            "Analytical / Reasoning"
        ]
    }
}


def generate_questions(
    content: str,
    difficulty: str = "medium",
    chat_context: str = ""
) -> str:
    """
    Generate quiz questions with enforced difficulty rules.
    """

    # Defensive fallback
    if difficulty not in DIFFICULTY_RULES:
        difficulty = "medium"

    rules = DIFFICULTY_RULES[difficulty]

    prompt = f"""
You are StudyBuddy, an academic quiz creator.

Difficulty Level:
{difficulty.upper()}

Difficulty Rules (STRICT):
- Number of questions: {rules['question_count']}
- Cognitive focus: {rules['cognitive_level']}
- Allowed question types ONLY:
{", ".join(rules['allowed_types'])}

Context:
{chat_context}

Content/Topic:
{content}

Instructions:
- Generate ONLY the allowed question types.
- Number all questions clearly.
- Provide brief hints if useful.
- Do NOT reveal answers inline.
- Provide a numbered answer key at the end.
- Format everything in Markdown.
"""

    return generate_response(prompt.strip())


def solve_questions(
    questions_text: str,
    chat_context: str = "",
    word_limit: int = 100
) -> str:
    """
    Solve exam-style questions.
    """

    prompt = f"""
You are StudyBuddy, an AI academic problem solver.

Questions:
{questions_text}

Previous context:
{chat_context}

Instructions:
- Adjust answer length based on expected marks:
  • Very short: 25–40 words
  • Short: 90–130 words
  • Long: 160–220 words
- Mention diagrams or visuals if relevant.
- Number answers clearly.
- Use Markdown formatting.
- Respect the word_limit if specified.
"""

    return generate_response(prompt.strip())


def evaluate_answers(
    questions_text: str,
    user_answers: str,
    chat_context: str = ""
) -> Dict:
    """
    Evaluate user answers and return structured results.
    """

    prompt = f"""
You are StudyBuddy, an AI academic evaluator.

Questions:
{questions_text}

User Answers:
{user_answers}

Previous context:
{chat_context}

Instructions:
- For each question:
  • Mark: Correct / Partially Correct / Incorrect
  • Assign marks out of 1
  • Provide 1–2 line improvement suggestion
- Provide total score at the end in EXACT format:
  TOTAL_SCORE: X / N
- Keep feedback concise and numbered.
"""

    raw_feedback = generate_response(prompt.strip())

    return {
        "raw_feedback": raw_feedback,
        "normalized_score": extract_score(raw_feedback),
        "max_score": extract_max_score(raw_feedback)
    }


def extract_score(feedback_text: str) -> float:
    """
    Extract normalized score (0–1).
    """

    try:
        marker = "TOTAL_SCORE:"
        if marker in feedback_text:
            score_part = feedback_text.split(marker)[1].strip()
            obtained, total = score_part.split("/")
            obtained = float(obtained.strip())
            total = float(total.strip())
            return obtained / total if total else 0.0
    except Exception:
        pass

    return 0.0


def extract_max_score(feedback_text: str) -> int:
    """
    Extract maximum possible score.
    """

    try:
        marker = "TOTAL_SCORE:"
        if marker in feedback_text:
            score_part = feedback_text.split(marker)[1].strip()
            _, total = score_part.split("/")
            return int(total.strip())
    except Exception:
        pass

    return 0
