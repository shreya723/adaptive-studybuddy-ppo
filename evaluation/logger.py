#evaluation/logger

import json
from datetime import datetime
from pathlib import Path

LOG_DIR = Path("evaluation/logs")

BASELINE_LOG = LOG_DIR / "baseline_session_logs.jsonl"
RL_LOG = LOG_DIR / "rl_session_logs.jsonl"
SYNTHETIC_LOG = LOG_DIR / "synthetic_rl_logs.jsonl"


def _ensure_log_file(path: Path):
    path.parent.mkdir(parents=True, exist_ok=True)
    if not path.exists():
        path.touch()


def log_step(state, action, reward, mode="rl", note=None):
    record = {
        "timestamp": datetime.utcnow().isoformat(),
        "state": state,
        "action": action,
        "reward": reward,
        "note": note,
        "mode": mode
    }

    if mode == "synthetic":
        log_file = SYNTHETIC_LOG
    elif mode == "rl":
        log_file = RL_LOG
    else:
        log_file = BASELINE_LOG

    _ensure_log_file(log_file)

    with open(log_file, "a", encoding="utf-8") as f:
        f.write(json.dumps(record) + "\n")




