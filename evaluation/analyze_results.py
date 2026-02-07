#evaluation/analyze_results
"""
Phase-5.2: Experimental Result Analysis for StudyBuddy
Compares Baseline (RL OFF) vs Adaptive RL (RL ON)
"""

import json
import pandas as pd
from pathlib import Path
from typing import Dict
from evaluation.metrics import generate_metrics

LOG_DIR = Path("evaluation/logs")
BASELINE_LOG = LOG_DIR / "baseline_session_logs.jsonl"
RL_LOG = LOG_DIR / "rl_session_logs.jsonl"


def load_logs(log_file: Path) -> pd.DataFrame:
    if not log_file.exists():
        return pd.DataFrame([])

    records = []
    with open(log_file, "r", encoding="utf-8") as f:
        for line in f:
            try:
                records.append(json.loads(line))
            except json.JSONDecodeError:
                continue

    return pd.DataFrame(records)


def interpret_metrics(metrics: Dict) -> Dict:
    interpretation = {}

    interaction_count = metrics["total_interactions"]
    interpretation["interaction_quality"] = (
        "Insufficient" if interaction_count < 10 else
        "Moderate" if interaction_count < 30 else
        "Sufficient"
    )

    avg_reward = metrics["average_reward"]
    interpretation["learning_effectiveness"] = (
        "Low" if avg_reward < 0.3 else
        "Moderate" if avg_reward < 0.6 else
        "High"
    )

    trend = metrics["reward_trend"]
    interpretation["learning_trend"] = (
        "Improving" if trend > 0 else
        "Stagnant" if trend == 0 else
        "Declining"
    )

    total_adaptations = sum(metrics["adaptation_counts"].values())
    interpretation["adaptivity_strength"] = (
        "None" if total_adaptations == 0 else
        "Weak" if total_adaptations < 3 else
        "Moderate" if total_adaptations < 8 else
        "Strong"
    )

    return interpretation


def run_analysis() -> Dict:
    baseline_df = load_logs(BASELINE_LOG)
    rl_df = load_logs(RL_LOG)

    baseline_metrics = generate_metrics(baseline_df)
    rl_metrics = generate_metrics(rl_df)

    return {
        "baseline": {
            "metrics": baseline_metrics,
            "interpretation": interpret_metrics(baseline_metrics)
        },
        "rl": {
            "metrics": rl_metrics,
            "interpretation": interpret_metrics(rl_metrics)
        }
    }


if __name__ == "__main__":
    results = run_analysis()

    print("\n📊 PHASE-5 COMPARATIVE ANALYSIS\n")
    for mode in ["baseline", "rl"]:
        print(f"\n--- {mode.upper()} MODE ---")
        for k, v in results[mode]["metrics"].items():
            print(f"{k}: {v}")
        print("Interpretation:")
        for k, v in results[mode]["interpretation"].items():
            print(f"  {k}: {v}")
