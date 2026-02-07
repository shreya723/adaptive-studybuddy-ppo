# evaluation/plot_rewards.py

import json
import os
import matplotlib.pyplot as plt


def load_rewards(log_file):
    rewards = []
    with open(log_file, "r", encoding="utf-8") as f:
        for line in f:
            row = json.loads(line)
            rewards.append(row["reward"])
    return rewards


def moving_average(data, window=20):
    return [
        sum(data[i:i + window]) / window
        for i in range(len(data) - window)
    ]


def main():
    # Log paths
    phase5_log = "evaluation/logs/phase5_eval.jsonl"
    phase6_log = "evaluation/logs/phase6_eval.jsonl"

    # Output directory
    fig_dir = "evaluation/figures"
    os.makedirs(fig_dir, exist_ok=True)

    # Load rewards
    phase5_rewards = load_rewards(phase5_log)
    phase6_rewards = load_rewards(phase6_log)

    # Plot
    plt.figure(figsize=(8, 5))
    plt.plot(moving_average(phase5_rewards), label="Phase-5 Baseline")
    plt.plot(moving_average(phase6_rewards), label="Phase-6 PPO")

    plt.xlabel("Episode")
    plt.ylabel("Reward")
    plt.title("Reward Comparison (Moving Average)")
    plt.legend()
    plt.grid(True)

    # Save figure
    output_path = os.path.join(fig_dir, "reward_comparison.png")
    plt.savefig(output_path, dpi=300, bbox_inches="tight")

    # Show plot
    plt.show()

    print(f"✅ Reward plot saved to: {output_path}")


if __name__ == "__main__":
    main()

