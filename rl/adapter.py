# rl/adapter.py

def apply_policy(action, session):
    """
    Applies symbolic RL action to session state
    """

    summary_map = {
        "short": "low",
        "medium": "medium",
        "detailed": "high"
    }

    session["summary_level"] = summary_map.get(
        action.get("summary_level", "medium"),
        "medium"
    )

    session["quiz_difficulty"] = action.get(
        "quiz_difficulty", "medium"
    )

    explanation_map = {
        "easy": "Beginner",
        "medium": "Intermediate",
        "hard": "Advanced"
    }

    session["learning_level"] = explanation_map.get(
        action.get("explanation", "medium"),
        "Beginner"
    )
