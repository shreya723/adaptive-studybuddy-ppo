# evaluation/phase5_eval.py

import json
from pathlib import Path
from simulation.session_simulator import run_simulated_session

OUTPUT_FILE = Path("evaluation/logs/phase5_eval.jsonl")
OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

def main():
    print("▶ Running Phase-5 Evaluation")

    logs = run_simulated_session(
        steps=500,
        use_rl=False,        # Phase-5 rule-based controller
        log_file=OUTPUT_FILE
    )

    print(f"✅ Phase-5 evaluation complete: {len(logs)} steps logged")

if __name__ == "__main__":
    main()
