# rl/state_builder.py

def build_state(session_state):
    """
    Builds symbolic RL state from session variables
    """

    # Interaction abstraction
    if session_state.interaction_count < 3:
        interaction = "low"
    elif session_state.interaction_count < 7:
        interaction = "medium"
    else:
        interaction = "high"

    # Stress abstraction
    if session_state.stress_score == 0:
        stress = "low"
    elif session_state.stress_score <= 2:
        stress = "medium"
    else:
        stress = "high"

    # Performance proxy (quiz or engagement)
    score = "medium"
    if "last_normalized_score" in session_state:
        if session_state.last_normalized_score < 0.4:
            score = "low"
        elif session_state.last_normalized_score > 0.7:
            score = "high"

    return {
        "interaction": interaction,
        "stress": stress,
        "score": score,
        "learning_level": session_state.learning_level
    }
