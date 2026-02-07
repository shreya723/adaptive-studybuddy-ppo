# rl/encoder.py

def encode_state(state):
    """
    Phase-6 Encoder
    Extends Phase-5 state with one additional pedagogical signal
    """

    interaction_map = {"low": 0, "medium": 1, "high": 2}
    stress_map = {"low": 0, "medium": 1, "high": 2}
    score_map = {"low": 0, "medium": 1, "high": 2}
    level_map = {"Beginner": 0, "Intermediate": 1, "Advanced": 2}
    quiz_map = {"easy": 0, "medium": 1, "hard": 2}

    return [
        interaction_map.get(state.get("interaction"), 0),
        stress_map.get(state.get("stress"), 0),
        score_map.get(state.get("score"), 0),
        level_map.get(state.get("learning_level"), 0),
        quiz_map.get(state.get("quiz_difficulty"), 1),  # ⭐ NEW (Phase-6)
    ]


