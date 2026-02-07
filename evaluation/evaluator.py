# evaluation/evaluator.py

import json
import pandas as pd
from pathlib import Path
from evaluation.metrics import generate_metrics

LOG_DIR = Path("evaluation/logs")
BASELINE_LOG = LOG_DIR / "baseline_session_logs.jsonl"
RL_LOG = LOG_DIR / "rl_session_logs.jsonl"


def load_logs(path: Path) -> pd.DataFrame:
    if not path.exists():
        return pd.DataFrame([])

    with open(path, "r", encoding="utf-8") as f:
        return pd.DataFrame(json.loads(line) for line in f)


def evaluate():
    return {
        "baseline": generate_metrics(load_logs(BASELINE_LOG)),
        "rl": generate_metrics(load_logs(RL_LOG))
    }


