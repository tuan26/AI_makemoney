"""Trạng thái bền vững trong state/: JSON, ghi nguyên tử, dễ xem khác biệt trong Git."""
import json
import os
from datetime import datetime, timezone
from pathlib import Path


def now():
    return datetime.now(timezone.utc)


def iso(moment):
    return moment.isoformat(timespec="seconds")


class State:
    def __init__(self, root):
        self.root = Path(root)
        self.dir = self.root / "state"
        self.dir.mkdir(exist_ok=True)

    def load(self, name, default):
        path = self.dir / f"{name}.json"
        return json.loads(path.read_text("utf-8")) if path.exists() else default

    def save(self, name, data):
        path = self.dir / f"{name}.json"
        path.parent.mkdir(parents=True, exist_ok=True)
        tmp = path.with_suffix(".tmp")
        tmp.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", "utf-8")
        os.replace(tmp, path)

    def audit(self, event, **detail):
        with open(self.dir / "audit.jsonl", "a", encoding="utf-8") as f:
            f.write(json.dumps({"at": iso(now()), "event": event, **detail}, ensure_ascii=False) + "\n")

    def audit_entries(self):
        path = self.dir / "audit.jsonl"
        return [json.loads(x) for x in path.read_text("utf-8").splitlines()] if path.exists() else []
