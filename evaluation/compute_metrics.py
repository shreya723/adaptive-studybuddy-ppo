# evaluation/compute_metrics.py

import json
import numpy as np
from pathlib import Path


BASELINE_LOG = Path("evaluation/logs/phase5_eval.jsonl")
PPO_LOG = Path("evaluation/logs/phase6_eval.jsonl")


def load_logs(log_file):
    rewards = []
    stress = []
    interactions = []

    with open(log_file, "r", encoding="utf-8") as f:
        for line in f:
            row = json.loads(line)

            rewards.append(row.get("reward", 0))

            state = row.get("state", {})
            stress.append(state.get("stress_score", 0))
            interactions.append(state.get("interaction_count", 0))

    return {
        "rewards": np.array(rewards),
        "stress": np.array(stress),
        "interactions": np.array(interactions)
    }


def summarize(name, data):
    return {
        "model": name,
        "avg_reward": float(np.mean(data["rewards"])),
        "reward_std": float(np.std(data["rewards"])),

        "avg_stress": float(np.mean(data["stress"])),
        "stress_reduction": float(data["stress"][0] - data["stress"][-1]),

        "avg_interactions": float(np.mean(data["interactions"]))
    }


def main():
    print("▶ Computing Evaluation Metrics\n")

    baseline = load_logs(BASELINE_LOG)
    ppo = load_logs(PPO_LOG)

    baseline_metrics = summarize("Phase-5 (Baseline)", baseline)
    ppo_metrics = summarize("Phase-6 (PPO)", ppo)

    print("📊 Evaluation Summary\n")

    for m in [baseline_metrics, ppo_metrics]:
        print(f"Model: {m['model']}")
        print(f"  Avg Reward          : {m['avg_reward']:.4f}")
        print(f"  Reward Std Dev      : {m['reward_std']:.4f}")
        print(f"  Avg Stress          : {m['avg_stress']:.4f}")
        print(f"  Stress Reduction    : {m['stress_reduction']:.4f}")
        print(f"  Avg Interactions    : {m['avg_interactions']:.2f}")
        print("-" * 45)

    print("\n✅ Metrics computed successfully")


if __name__ == "__main__":
    main()

