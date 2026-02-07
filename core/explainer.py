# core/explainer.py
"""
Concept explanation engine (Phase-5 Stable)

- Controlled purely by learner_level
- RL modifies learner_level externally
"""

from utils.gemini_helper import generate_response


def explain_concept(
    concept: str,
    chat_context: str = "",
    learner_level: str = "Beginner"
) -> str:

    level_guidelines = {
        "Beginner": """
        - Simple language
        - Everyday analogies
        - No equations
        """,
        "Intermediate": """
        - Formal definitions
        - Examples + terminology
        - Conceptual clarity
        """,
        "Advanced": """
        - Technical language
        - Theoretical depth
        - Edge cases & limitations
        """
    }

    prompt = f"""
You are StudyBuddy, an academic teaching assistant.

Learner Level:
{learner_level}

Guidelines:
{level_guidelines.get(learner_level, level_guidelines["Intermediate"])}

Previous Context:
{chat_context}

Concept:
{concept}

Instructions:
- Start with a definition
- Use headings & bullets
- End with 3 key takeaways
- Use Markdown
"""

    return generate_response(prompt.strip())
