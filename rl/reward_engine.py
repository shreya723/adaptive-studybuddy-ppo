# rl/reward_engine.py

def compute_reward(prev_state, current_state):
    reward = 0.0

    if current_state["stress"] < prev_state["stress"]:
        reward += 1.0
    elif current_state["stress"] > prev_state["stress"]:
        reward -= 1.0

    if current_state["interaction"] > prev_state["interaction"]:
        reward += 0.5

    if current_state["score"] >= prev_state["score"]:
        reward += 0.5

    return reward

