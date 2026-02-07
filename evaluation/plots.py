# evaluation/plots.py

"""
Phase-5.3: Visualization for RL vs Baseline Comparison
"""

import json
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# -----------------------------
# Paths
# -----------------------------

LOG_DIR = Path("evaluation/logs")
BASELINE_LOG = LOG_DIR / "baseline_session_logs.jsonl"
RL_LOG = LOG_DIR / "rl_session_logs.jsonl"

OUTPUT_DIR = Path("evaluation/figures")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


# -----------------------------
# Utilities
# -----------------------------

def load_logs(log_file: Path) -> pd.DataFrame:
    if not log_file.exists():
        print(f"⚠️ Log file not found: {log_file}")
        return pd.DataFrame([])

    records = []
    with open(log_file, "r", encoding="utf-8") as f:
        for line in f:
            try:
                records.append(json.loads(line))
            except json.JSONDecodeError:
                continue

    if not records:
        return pd.DataFrame([])

    return pd.DataFrame(records)


# -----------------------------
# Plot Functions
# -----------------------------

def plot_reward_trend(df: pd.DataFrame, label: str):
    if df.empty or "reward" not in df:
        print(f"⚠️ Skipping reward plot ({label}) — no data")
        return None

    rewards = (
        df["reward"]
        .infer_objects(copy=False)
        .fillna(0)
        .astype(float)
        .tolist()
    )

    if len(rewards) == 0:
        print(f"⚠️ No reward values for {label}")
        return None

    plt.figure()
    plt.plot(range(1, len(rewards) + 1), rewards)
    plt.xlabel("Interaction Count")
    plt.ylabel("Reward")
    plt.title(f"Reward Trend ({label})")

    path = OUTPUT_DIR / f"reward_trend_{label}.png"
    plt.savefig(path)
    plt.close()

    print(f"✅ Saved {path}")
    return path


def plot_learning_level(df: pd.DataFrame, label: str):
    if df.empty or "state" not in df:
        print(f"⚠️ Skipping learning plot ({label}) — no data")
        return None

    level_map = {"Beginner": 0, "Intermediate": 1, "Advanced": 2}

    levels = []
    for state in df["state"]:
        if isinstance(state, dict):
            levels.append(level_map.get(state.get("learning_level"), 0))

    if not levels:
        print(f"⚠️ No learning-level data for {label}")
        return None

    plt.figure()
    plt.plot(range(1, len(levels) + 1), levels)
    plt.yticks([0, 1, 2], ["Beginner", "Intermediate", "Advanced"])
    plt.xlabel("Interaction Count")
    plt.ylabel("Learning Level")
    plt.title(f"Learning Progression ({label})")

    path = OUTPUT_DIR / f"learning_progression_{label}.png"
    plt.savefig(path)
    plt.close()

    print(f"✅ Saved {path}")
    return path


# -----------------------------
# Master Runner
# -----------------------------

def generate_all_plots():
    baseline_df = load_logs(BASELINE_LOG)
    rl_df = load_logs(RL_LOG)

    plot_reward_trend(baseline_df, "baseline")
    plot_reward_trend(rl_df, "rl")
    plot_learning_level(baseline_df, "baseline")
    plot_learning_level(rl_df, "rl")


# -----------------------------
# Entry Point
# -----------------------------

if __name__ == "__main__":
    print("\n📈 Generating Phase-5 Comparison Plots...\n")
    generate_all_plots()
    print("\n✅ Plot generation complete.")
