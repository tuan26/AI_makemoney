"""Does waiting for a human make the next model call more expensive?

Each cell is its own Claude Code session with a unique ~11k-token context. It asks one question, waits, then
asks a second one. Only the wait changes. "90+ping" sends a tiny request at minute 50 to keep the cache warm.
Writes one JSON line per model call: timings and token counts only.
"""
import json
import random
import subprocess
import sys
import tempfile
import threading
import time
from datetime import datetime, timezone

CELLS = {"5": [5], "30": [30], "55": [55], "65": [65], "90": [90], "90+ping": [50, 40]}
REPS = 3
WORDS = "ledger invoice queue cache trace token budget agent review market price signal report batch order delay".split()
lock = threading.Lock()


def ask(prompt, cwd, resume=None):
    cmd = ["claude", "-p", "--output-format", "json", "--tools", "", "--setting-sources", ""]
    start = time.time()
    done = subprocess.run(cmd + (["--resume", resume] if resume else []), input=prompt, text=True,
                          capture_output=True, timeout=180, cwd=cwd)
    return start, time.time(), json.loads(done.stdout)


def cell(name, waits, rep, out):
    rng = random.Random(f"{name}-{rep}-{time.time()}")
    notes = "\n".join(f"{i:04d} " + " ".join(rng.choices(WORDS, k=12)) for i in range(420))
    with tempfile.TemporaryDirectory() as cwd:
        session = None
        for step, wait in enumerate([0, *waits]):
            time.sleep(wait * 60)
            start, end, r = ask("Reply with only: ok" + ("" if session else "\nReference notes:\n" + notes), cwd, session)
            session, u = r["session_id"], r["usage"]
            row = {"cell": name, "rep": rep, "step": step, "waited_min": wait, "error": r["is_error"],
                   "start": datetime.fromtimestamp(start, timezone.utc).isoformat(), "seconds": round(end - start, 2),
                   "read": u["cache_read_input_tokens"], "written": u["cache_creation_input_tokens"],
                   "fresh": u["input_tokens"], "output": u["output_tokens"], "list_usd": r["total_cost_usd"]}
            with lock, open(out, "a") as f:
                f.write(json.dumps(row) + "\n")


if __name__ == "__main__":
    threads = []
    for rep in range(REPS):
        for name, waits in CELLS.items():
            threads.append(threading.Thread(target=cell, args=(name, waits, rep, sys.argv[1])))
            threads[-1].start()
            time.sleep(3)
    for t in threads:
        t.join()
