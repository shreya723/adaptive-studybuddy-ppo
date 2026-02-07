#evaluation/metrics
"""
Evaluation Metrics for StudyBuddy (Phase-5.1)

This module computes quantitative metrics from RL session logs
to validate adaptive learning behavior.
"""

import pandas as pd
from typing import Dict


# -----------------------------
# Core Metric Computations
# -----------------------------

def compute_average_reward(df: pd.DataFrame) -> float:
    """
    Compute average reward across all interactions.
    """
    if "reward" not in df or df["reward"].isnull().all():
        return 0.0
    return df["reward"].mean()


def compute_reward_trend(df: pd.DataFrame) -> float:
    """
    Compute reward trend as slope approximation.
    Positive → learning improving.
    """
    if len(df) < 2 or "reward" not in df:
        return 0.0

    rewards = df["reward"].fillna(0).values
    return rewards[-1] - rewards[0]


def count_adaptations(df: pd.DataFrame) -> Dict[str, int]:
    """
    Count how many times adaptive parameters changed.
    Safely ignores baseline and warm-up steps.
    """
    changes = {
        "summary_depth_changes": 0,
        "quiz_difficulty_changes": 0,
        "learner_level_changes": 0
    }

    prev_action = None
    prev_state = None

    for _, row in df.iterrows():
        action = row.get("action")
        state = row.get("state")

        # Skip steps without actions (baseline / warm-up)
        if not isinstance(action, dict):
            prev_state = state
            continue

        if prev_action:
            if action.get("summary_level") != prev_action.get("summary_level"):
                changes["summary_depth_changes"] += 1

            if action.get("quiz_difficulty") != prev_action.get("quiz_difficulty"):
                changes["quiz_difficulty_changes"] += 1

        if prev_state and state:
            if state.get("learning_level") != prev_state.get("learning_level"):
                changes["learner_level_changes"] += 1

        prev_action = action
        prev_state = state

    return changes


def compute_state_distribution(df: pd.DataFrame) -> Dict[str, Dict]:
    """
    Distribution of key learner states.
    """
    distribution = {
        "learning_level": {},
        "stress": {},
        "interaction": {}
    }

    for _, row in df.iterrows():
        state = row.get("state", {})

        for key in distribution.keys():
            value = state.get(key)
            if value:
                distribution[key][value] = distribution[key].get(value, 0) + 1

    return distribution


# -----------------------------
# Master Metric Aggregator
# -----------------------------

def generate_metrics(df: pd.DataFrame) -> Dict:
    """
    Generate all evaluation metrics for Phase-5.
    """
    metrics = {
        "total_interactions": len(df),
        "average_reward": compute_average_reward(df),
        "reward_trend": compute_reward_trend(df),
        "adaptation_counts": count_adaptations(df),
        "state_distribution": compute_state_distribution(df),
    }

    return metrics
