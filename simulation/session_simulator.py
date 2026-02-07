# simulation/session_simulator.py

import streamlit as st
from simulation.synthetic_learner import SyntheticLearner
from rl.controller import RLController
import json


def compute_reward(prev_state, curr_state, action):
    """
    Evaluation-time reward function
    (Used ONLY for Phase-5 vs Phase-6 comparison)
    """

    reward = 0.0

    # Stress reduction reward
    if curr_state["stress_score"] < prev_state["stress_score"]:
        reward += 1.0

    # Learning progression reward
    if curr_state["learning_level"] != prev_state["learning_level"]:
        reward += 1.5

    # Interaction stability
    if curr_state["interaction_count"] <= prev_state["interaction_count"] + 1:
        reward += 0.5

    # Penalize overload
    if curr_state["stress_score"] == "high":
        reward -= 1.0

    return reward


def run_simulated_session(
    steps=100,
    use_rl=True,
    controller=None,
    log_file=None
):
    """
    Synthetic learner session simulator

    - Phase-5: use_rl=False + log_file enabled
    - Phase-6: use_rl=True + log_file enabled
    - Default behavior remains unchanged
    """

    learner = SyntheticLearner()

    # Controller selection (safe)
    if controller:
        ctrl = controller
    else:
        ctrl = RLController(enabled=use_rl)

    # Reset Streamlit state
    st.session_state.clear()

    st.session_state.phase2_enabled = True
    st.session_state.summary_level = "medium"
    st.session_state.quiz_difficulty = "medium"
    st.session_state.is_synthetic = True

    logs = []
    prev_state = None

    for _ in range(steps):
        state = learner.step()

        st.session_state.learning_level = state["learning_level"]
        st.session_state.stress_score = state["stress_score"]
        st.session_state.interaction_count = state["interaction_count"]

        action = ctrl.step(st.session_state)

        # Default reward (Phase-5 compatible)
        reward = 0.0

        # Reward only computed when previous state exists
        if prev_state is not None:
            reward = compute_reward(prev_state, state, action)

        prev_state = state

        if log_file:
            logs.append({
                "state": state,
                "action": action,
                "reward": reward
            })

    # Persist logs ONLY if requested
    if log_file:
        with open(log_file, "w", encoding="utf-8") as f:
            for row in logs:
                f.write(json.dumps(row) + "\n")

    return logs
