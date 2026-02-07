#evaluation/confidence_curve
import json
import math
import matplotlib.pyplot as plt

MAX_ENTROPY = math.log(3)  # action_dim = 3

def load_confidence(log_file):
    confidence = []
    with open(log_file, "r") as f:
        for line in f:
            row = json.loads(line)
            entropy = row.get("entropy", 0)
            conf = 1 - (entropy / MAX_ENTROPY)
            confidence.append(conf)
    return confidence

def moving_average(data, window=20):
    return [
        sum(data[i:i+window]) / window
        for i in range(len(data) - window)
    ]

def main():
    phase5 = load_confidence("evaluation/logs/phase5_eval.jsonl")
    phase6 = load_confidence("evaluation/logs/phase6_eval.jsonl")

    plt.figure()
    plt.plot(moving_average(phase5), label="Phase-5 Baseline")
    plt.plot(moving_average(phase6), label="Phase-6 PPO")

    plt.xlabel("Episode")
    plt.ylabel("Confidence")
    plt.title("Policy Confidence Over Time")
    plt.legend()
    plt.grid(True)
    plt.show()

if __name__ == "__main__":
    main()
