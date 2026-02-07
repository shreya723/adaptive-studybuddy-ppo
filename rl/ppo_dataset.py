# rl/ppo_dataset.py

import json
import torch
from pathlib import Path

LOG_FILE = Path("evaluation/logs/synthetic_rl_logs.jsonl")


def encode_learning_level(level):
    return {"Beginner": 0, "Intermediate": 1, "Advanced": 2}.get(level, 0)


def encode_stress(level):
    return {"low": 0, "medium": 1, "high": 2}.get(level, 0)


def encode_interaction(level):
    return {"low": 0, "medium": 1, "high": 2}.get(level, 0)


def encode_summary(level):
    return {"short": 0, "medium": 1, "long": 2}.get(level, 1)


def encode_quiz(level):
    return {"easy": 0, "medium": 1, "hard": 2}.get(level, 1)


def load_synthetic_data():
    states, actions, rewards = [], [], []

    if not LOG_FILE.exists():
        raise FileNotFoundError("Synthetic RL log file not found.")

    with open(LOG_FILE, "r", encoding="utf-8") as f:
        for line in f:
            record = json.loads(line)

            if record["action"] is None or record["reward"] is None:
                continue

            s = record["state"]
            a = record["action"]

            state_vector = [
                encode_learning_level(s.get("learning_level")),
                encode_stress(s.get("stress")),
                encode_interaction(s.get("interaction")),
                encode_summary(s.get("summary_level")),
                encode_quiz(s.get("quiz_difficulty")),
            ]

            states.append(state_vector)
            actions.append(a.get("policy_id", 0))
            rewards.append(record["reward"])

    return (
        torch.tensor(states, dtype=torch.float32),
        torch.tensor(actions, dtype=torch.long),
        torch.tensor(rewards, dtype=torch.float32),
    )
