#evaluation/reward_model.py

def compute_reward(prev_state, curr_state, action):
    """
    Lightweight evaluation-time reward function
    (Used ONLY for Phase-5 vs Phase-6 comparison)
    """

    reward = 0.0

    # Stress reduction
    if curr_state["stress_score"] < prev_state["stress_score"]:
        reward += 1.0

    # Learning progression
    if curr_state["learning_level"] != prev_state["learning_level"]:
        reward += 1.5

    # Interaction stability
    if curr_state["interaction_count"] <= prev_state["interaction_count"] + 1:
        reward += 0.5

    # Penalize overload
    if curr_state["stress_score"] == "high":
        reward -= 1.0

    return reward
