"""Vòng tự vận hành. Mỗi lần `tick`: chạy việc đến hạn, tự thử lại, xét thử nghiệm, viết báo cáo.

Engine không có khả năng tiêu tiền, đăng bài hay nhắn khách. Những việc đó cần Founder.
"""
import json
import os
import urllib.parse
import urllib.request
from datetime import datetime, timedelta

from . import discover, kpi
from .core import AMMError, Company
from .state import State, iso, now

MAX_ATTEMPTS = 3
SCHEDULE = {"discover_apify": 24 * 7, "review_experiments": 24}
SECRET_WORDS = ("password", "token", "secret", "api_key", "apikey", "mat_khau")


class Engine:
    def __init__(self, root, clock=now, sources=None):
        self.root, self.clock = root, clock
        self.state, self.company = State(root), Company(root)
        self.sources = sources or {
            "discover_apify": lambda: discover.niches(discover.fetch_store())[:300],
        }

    def tick(self):
        if (self.state.root / "governance/KILL_SWITCH").exists():
            self.state.audit("tick_blocked", reason="kill switch")
            return "Kill switch đang bật, không chạy việc nào."
        tasks = self.state.load("tasks", {})
        for name in SCHEDULE:
            tasks.setdefault(name, {"status": "ready", "attempts": 0, "run_after": iso(self.clock())})
        for name, task in tasks.items():
            if name in SCHEDULE and datetime.fromisoformat(task["run_after"]) <= self.clock():
                self._run(name, task)
                self.state.save("tasks", tasks)
        return self.report(tasks)

    def _run(self, name, task):
        try:
            detail = self.review() if name == "review_experiments" else self.merge(name, self.sources[name]())
        except Exception as err:  # một nguồn hỏng không được làm dừng cả vòng
            task["attempts"] += 1
            stuck = task["attempts"] >= MAX_ATTEMPTS
            task.update(status="blocked" if stuck else "retry", error=f"{type(err).__name__}: {err}"[:200],
                        run_after=iso(self.clock() + timedelta(hours=24 if stuck else 2 ** task["attempts"])))
            self.state.audit("task_failed", task=name, error=task["error"], attempt=task["attempts"])
            return
        task.pop("error", None)
        task.update(status="ready", attempts=0, last_ok=iso(self.clock()),
                    run_after=iso(self.clock() + timedelta(hours=SCHEDULE[name], minutes=-30)))
        self.state.audit("task_done", task=name, detail=detail)

    def merge(self, source, found):
        """Giữ ngày phát hiện và nhận định cũ; bỏ mục cũ của cùng nguồn không còn xuất hiện."""
        old = self.state.load(source, {})
        merged = {}
        for o in found:
            prev = old.get(o["id"], {})
            merged[o["id"]] = {**o, "first_seen": prev.get("first_seen", iso(self.clock())),
                               "verdict": prev.get("verdict")}
        merged.update({k: v for k, v in old.items() if k not in merged and v.get("verdict")})
        self.state.save(source, merged)
        return f"{len(found)} mục, {len(set(merged) - set(old))} mới"

    def review(self):
        """Áp điều kiện dừng/mở rộng đã đặt trước, chỉ dựa trên tiền đã nhận."""
        experiments = self.state.load("experiments", {})
        entries, changed = self.company.entries(), []
        for eid, e in experiments.items():
            if e["status"] != "running":
                continue
            started = datetime.fromisoformat(e["started_at"])
            paid = sum(x["kind"] == "revenue" and x["business"] == eid for x in entries)
            paid -= sum(x["kind"] == "refund" and x["business"] == eid for x in entries)
            if paid >= e["scale_at_paid"]:
                e["status"] = "scale"
            elif self.clock() - started >= timedelta(days=e["stop_after_days"]):
                e["status"] = "stopped"
            if e["status"] != "running":
                changed.append(f"{eid}:{e['status']}")
                self.state.audit("experiment_decision", experiment=eid, status=e["status"], paid=paid)
        self.state.save("experiments", experiments)
        return ", ".join(changed) or "không đổi"

    def accounts(self):
        accounts = self.state.load("accounts", {})
        for name, a in accounts.items():
            if bad := [k for k in a if any(w in k.lower() for w in SECRET_WORDS)]:
                raise AMMError(f"Sổ tài khoản {name} chứa trường bí mật: {bad}")
        return accounts

    def report(self, tasks):
        exps = self.state.load("experiments", {})
        need = [f"{n}: {a['founder_task']}" for n, a in self.accounts().items() if a["status"] == "requested"]
        stuck = [f"{n}: {t['error']}" for n, t in tasks.items() if t["status"] == "blocked"]
        top = [n for n in self.state.load("discover_apify", {}).values() if not n["blocked"] and not n["verdict"]]
        top.sort(key=lambda n: -n["score"])
        lines = [f"# Báo cáo vận hành {self.clock():%Y-%m-%d %H:%M} UTC", "",
                 "## Cần Founder", *([f"- {x}" for x in need] or ["- Không có"]), "",
                 "## Thử nghiệm", "| ID | Tên | Trạng thái |", "|---|---|---|",
                 *[f"| {k} | {e['name']} | {e['status']} |" for k, e in exps.items()], "",
                 "## KPI", kpi.render(kpi.compute(self.company, self.state, self.clock())), "",
                 "## Ngách chờ AI thẩm định",
                 "| Ngách | Actor | Người dùng 30 ngày | Người mới điển hình | Điểm |", "|---|---:|---:|---:|---:|",
                 *[f"| {n['name']} | {n['actors']} | {n['users30']} | {n['typical']:g} | {n['score']} |" for n in top[:15]],
                 "", "## Việc bị kẹt", *([f"- {x}" for x in stuck] or ["- Không có"]), ""]
        text = "\n".join(lines)
        (self.state.root / "reports").mkdir(exist_ok=True)
        (self.state.root / "reports/LATEST.md").write_text(text, "utf-8")
        self._notify(need + stuck)
        return text

    def _notify(self, items):
        """Báo Telegram khi danh sách việc cần xử lý thay đổi; bỏ qua nếu chưa cấu hình."""
        token, chat = os.environ.get("TELEGRAM_BOT_TOKEN"), os.environ.get("TELEGRAM_CHAT_ID")
        if not (token and chat) or items == self.state.load("notified", []):
            return
        body = urllib.parse.urlencode({"chat_id": chat, "text": "AMM cần xử lý:\n" + "\n".join(items or ["Đã xong hết"])})
        try:
            urllib.request.urlopen(f"https://api.telegram.org/bot{token}/sendMessage", body.encode(), timeout=20).close()
        except OSError as err:
            self.state.audit("notify_failed", error=type(err).__name__)  # không ghi URL vì có token
            return
        self.state.save("notified", items)
