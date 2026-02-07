# evaluation/plot_stress.py

import json
import os
import matplotlib.pyplot as plt

def load_stress(log_file):
    stress = []
    with open(log_file, "r") as f:
        for line in f:
            row = json.loads(line)
            stress.append(row["state"]["stress_score"])
    return stress

def moving_average(data, window=20):
    return [
        sum(data[i:i+window]) / window
        for i in range(len(data) - window)
    ]

def main():
    phase5_stress = load_stress("evaluation/logs/phase5_eval.jsonl")
    phase6_stress = load_stress("evaluation/logs/phase6_eval.jsonl")

    plt.figure()
    plt.plot(moving_average(phase5_stress), label="Phase-5 Baseline")
    plt.plot(moving_average(phase6_stress), label="Phase-6 PPO")

    plt.xlabel("Episode")
    plt.ylabel("Stress Level")
    plt.title("Learner Stress Comparison")
    plt.legend()
    

     # Output directory
    fig_dir = "evaluation/figures"
    os.makedirs(fig_dir, exist_ok=True)
    # Save figure
    output_path = os.path.join(fig_dir, "stress_comparison.png")
    plt.savefig(output_path, dpi=300, bbox_inches="tight")
    print(f"✅ Reward plot saved to: {output_path}")

    plt.show()

if __name__ == "__main__":
    main()
