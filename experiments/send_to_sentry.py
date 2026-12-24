"""Send the saved traces and the wait experiment to Sentry with their original timestamps.

    pip install sentry-sdk==3.1.0
    SENTRY_DSN=... python experiments/send_to_sentry.py MODEL_NAME

MODEL_NAME is the model the sessions ran on; the saved traces do not contain it. Metadata only: no prompts, no output.
"""
import json
import sys
from datetime import datetime, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from amm import trace  # noqa: E402

SESSIONS = {"2026-12-24-build": "before", "2026-12-24-worker": "after", "2026-12-24-worker2": "after"}


def experiment(rows, model):
    """One conversation per cell and repeat; the wait is shown as the approval tool call it stands for."""
    cells = {}
    for r in sorted(rows, key=lambda r: r["start"]):
        start = datetime.fromisoformat(r["start"])
        call = {"start": start, "end": start + timedelta(seconds=r["seconds"]), "model": model, "fresh": r["fresh"],
                "cached": r["read"], "written": r["written"], "output": r["output"]}
        turn = cells.setdefault(f"wait-{r['cell']}min-{r['rep']}", {"start": start, "calls": [], "tools": []})
        if turn["calls"]:
            turn["tools"].append({"name": "wait_for_approval", "start": turn["calls"][-1]["end"], "end": start,
                                  "chars": 0, "error": False})
        turn["calls"].append(call)
    return cells


def main(model, transport=None):
    sent = 0
    for name, environment in SESSIONS.items():
        path = ROOT / f"state/traces/{name}.json"
        if path.exists():
            turns = trace.unpack(json.loads(path.read_text())["calls"], model)
            sent += trace.send(turns, transport=transport, environment=environment, conversation=name)
    path = ROOT / "experiments/wait_cost.jsonl"
    if path.exists():
        rows = [json.loads(line) for line in path.read_text().splitlines()]
        for name, turn in experiment(rows, model).items():
            sent += trace.send([turn], transport=transport, environment="experiment", conversation=name)
    return sent


if __name__ == "__main__":
    print("Sent", main(sys.argv[1]), "traces")
