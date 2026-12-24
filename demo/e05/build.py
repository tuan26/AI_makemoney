"""Build data.js for the replay from the saved traces, then (with --video) render demo.mp4 frame by frame."""
import json
import subprocess
import sys
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
WRITE, READ = 8.0, 0.2  # USD per million tokens, derived from the cost Claude Code reports for each call

load = lambda name: json.loads((ROOT / f"state/traces/{name}.json").read_text())  # noqa: E731
ts = lambda s: datetime.fromisoformat(s).timestamp()  # noqa: E731


def experiment():
    path = ROOT / "experiments/wait_cost.jsonl"
    rows = [json.loads(x) for x in path.read_text().splitlines()] if path.exists() else []
    points = []
    for r in rows:
        total = r["read"] + r["written"] + r["fresh"]
        if r["step"] == 0 or (r["cell"] == "90+ping" and r["step"] == 1):
            continue
        points.append([90 if r["cell"] == "90+ping" else r["waited_min"], round(100 * r["written"] / total, 1), r["cell"] == "90+ping"])
    return points


def main():
    build, worker = load("2026-12-24-build"), load("2026-12-24-worker")
    calls = [c for t in build["calls"] for c in t["calls"]]
    tools = [c for t in build["calls"] for c in t["tools"]]
    span = lambda c: [ts(c["start"]), ts(c["end"])]  # noqa: E731
    waits = [span(x) for x in tools if ts(x["end"]) - ts(x["start"]) > 600]
    wait = build["waits_for_human"][0]
    w = [x for t in worker["calls"] for x in t["calls"] + t["tools"]]
    minutes = (max(ts(x["end"]) for x in w) - min(ts(x["start"]) for x in w)) / 60
    searches = worker["tools"]["WebSearch"]["calls"]
    data = {
        "start": ts(calls[0]["start"]), "end": max(ts(c["end"]) for c in calls), "model": [span(c) for c in calls],
        "tools": [span(x) for x in tools if span(x) not in waits], "waits": waits,
        "waitText": f"{wait['seconds'] // 3600} h {wait['seconds'] % 3600 // 60} min", "rewritten": wait["tokens_rewritten_after"],
        "extra": wait["tokens_rewritten_after"] * (WRITE - READ) / 1e6, "exp": experiment(),
        "term": ['<span class="dim"># the queue when the run started, then what it did</span>',
                 '<span class="or">waiting</span>  Submit the contest entry      <span class="dim">needs: founder account</span>',
                 '<span class="or">waiting</span>  Publish the first product     <span class="dim">needs: founder account</span>',
                 '<span class="bl">doing</span>    Verify ten sales channels',
                 f'         {searches} web searches, {worker["model_calls"]} model calls, 0 waits',
                 '<span class="dim">$</span> python3 -m amm done channels-verify',
                 '<span class="dim">$</span> git push',
                 '<span class="bl">next</span>     Build the first samples for the best channel'],
        "fixCap": f"The first run with the queue took {minutes:.1f} minutes. Its two blocked tasks went to me as one list.",
    }
    (HERE / "data.js").write_text("const D=" + json.dumps(data) + "\n")
    if "--video" in sys.argv:
        subprocess.run(["node", str(HERE / "render.js"), *[a for a in sys.argv[1:] if a != "--video"]], check=True)


main()
