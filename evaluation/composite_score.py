import json
import numpy as np

def load_metric(log_file):
    rewards, stress = [], []

    with open(log_file, "r") as f:
        for line in f:
            row = json.loads(line)
            rewards.append(row["reward"])
            stress.append(row["state"]["stress_score"])

    return np.mean(rewards), np.mean(stress)

def composite_score(avg_reward, avg_stress, confidence):
    return (
        0.5 * avg_reward +
        0.3 * (1 - avg_stress) +
        0.2 * confidence
    )

def main():
    r5, s5 = load_metric("evaluation/logs/phase5_eval.jsonl")
    r6, s6 = load_metric("evaluation/logs/phase6_eval.jsonl")

    conf5 = 1.0
    conf6 = 1.0

    print("Phase-5 Composite Score:", composite_score(r5, s5, conf5))
    print("Phase-6 Composite Score:", composite_score(r6, s6, conf6))

if __name__ == "__main__":
    main()
