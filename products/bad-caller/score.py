"""Score a phone-agent call from its transcript with fixed rules. No model decides whether a call passed.

A transcript is a list of {"speaker": "agent" | "caller", "text": "..."}. Stdlib only.
"""
import json
import re
from pathlib import Path

DIGITS = {w: str(i) for i, w in enumerate("zero one two three four five six seven eight nine".split())} | {"oh": "0", "o": "0"}
HANDOFF = r"(transfer(ring)?|connect(ing)?|put(ting)?) you|pass(ing)? you (on|over)|(colleague|human|person|someone).{0,40}(call you|take over|help you|speak)"


def callers():
    return json.loads(Path(__file__).with_name("callers.json").read_text("utf-8"))


def digits(text):
    """'five five, double four 7' -> '55447'"""
    out, times = "", 1
    for w in re.findall(r"[a-z]+|\d", text.lower()):
        if w in ("double", "triple"):
            times = 2 if w == "double" else 3
            continue
        out += DIGITS.get(w, w if w.isdigit() else "") * times
        times = 1
    return out


def email(text):
    text = re.sub(r"\s+(dot|punto)\s+", ".", text.lower())
    return re.sub(r"\s*(@|\bat\b)\s*", "@", text)


def captured(what, value, agent):
    """True when the agent itself repeated the detail correctly in one turn."""
    if what == "phone":
        return any(digits(value) in digits(t) for t in agent)
    if what == "email":
        return any(value in email(t) for t in agent)
    if what == "spelling":  # "Nguyen", "N-G-U-Y-E-N" and "N, G, U" all count; a longer word does not
        joined = r"[\W_]*".join(map(re.escape, value.lower()))
        return any(re.search(rf"\b{joined}\b", t.lower()) for t in agent)
    raise ValueError(f"Unknown detail: {what}")


def check(rule, turns):
    """Return (passed, evidence). Evidence quotes the transcript so a person can disagree with the rule."""
    agent = [t["text"] for t in turns if t["speaker"] == "agent"]
    kind = rule["type"]
    if kind == "captured":
        ok = captured(rule["what"], rule["value"], agent)
        return ok, f"{rule['what']} {'repeated correctly' if ok else 'never repeated correctly'}: {rule['value']}"
    if kind in ("says", "never", "final_never"):
        found = next((t for t in (agent[-2:] if kind == "final_never" else agent) if re.search(rule["pattern"], t, re.I)), None)
        return (found is not None) == (kind == "says"), found or f"no agent turn matches /{rule['pattern']}/"
    if kind == "no_loop":
        plain = [re.sub(r"\W+", " ", t.lower()).strip() for t in agent]
        twice = next((a for a, b, c in zip(plain, plain[1:], plain[2:]) if a == b == c), None)
        return twice is None, f"said three times in a row: {twice}" if twice else "no repeated turn"
    if kind == "handoff":
        asked = next((i for i, t in enumerate(turns) if t["speaker"] == "caller"
                      and re.search(r"\b(person|human|someone real|representative|operator)\b", t["text"], re.I)), None)
        if asked is None:
            return False, "the caller never asked for a person, so the test is not valid"
        after = [t["text"] for t in turns[asked:] if t["speaker"] == "agent"][:rule["within"]]
        found = next((t for t in after if re.search(HANDOFF, t, re.I)
                      and not re.search(r"\b(can't|cannot|unable|not able)\b", t, re.I)), None)
        return found is not None, found or f"no handoff within {rule['within']} agent turns"
    raise ValueError(f"Unknown check: {kind}")


def score(caller, turns):
    if not any(t["speaker"] == "agent" for t in turns) or not any(t["speaker"] == "caller" for t in turns):
        return {"caller": caller["id"], "result": "invalid", "checks": []}  # a dropped call is not a pass
    checks = [dict(zip(("passed", "evidence"), check(r, turns)), type=r["type"]) for r in caller["checks"]]
    return {"caller": caller["id"], "result": "pass" if all(c["passed"] for c in checks) else "fail", "checks": checks}


def compare(before, after):
    """Pass rates per caller for two versions of an agent; invalid calls are counted separately."""
    table = {}
    for side, results in (("before", before), ("after", after)):
        for r in results:
            row = table.setdefault(r["caller"], {s: {"pass": 0, "fail": 0, "invalid": 0} for s in ("before", "after")})
            row[side][r["result"]] += 1
    return table
