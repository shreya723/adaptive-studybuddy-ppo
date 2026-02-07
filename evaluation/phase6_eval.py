# evaluation/phase6_eval.py

import json
from pathlib import Path
from simulation.session_simulator import run_simulated_session

OUTPUT_FILE = Path("evaluation/logs/phase6_eval.jsonl")

def main():
    print("▶ Running Phase-6 PPO Evaluation")

    logs = run_simulated_session(
        steps=500,
        use_rl=True,         # Phase-6 PPO controller
        log_file=OUTPUT_FILE
    )

    print(f"✅ Phase-6 evaluation complete: {len(logs)} steps logged")

if __name__ == "__main__":
    main()
