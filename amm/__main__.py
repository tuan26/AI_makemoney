import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

from . import discover, trace
from .core import CATEGORIES, KINDS, AMMError, Company, rank, usd
from .engine import Engine
from .queue import Queue
from .state import State, iso, now

ROOT = Path(__file__).resolve().parent.parent


def main():
    p = argparse.ArgumentParser(prog="amm")
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("rank", help="xếp hạng cơ hội")
    r = sub.add_parser("report", help="báo cáo tháng từ sổ cái")
    r.add_argument("--month", default=datetime.now(timezone.utc).strftime("%Y-%m"))
    rec = sub.add_parser("record", help="ghi giao dịch THẬT")
    rec.add_argument("kind", choices=KINDS)
    rec.add_argument("usd")
    rec.add_argument("--business", required=True)
    rec.add_argument("--evidence", required=True, help="mã giao dịch, không ghi thông tin cá nhân")
    rec.add_argument("--approval")
    rec.add_argument("--category", choices=CATEGORIES, default="other")
    rec.add_argument("--recurring", action="store_true")
    sub.add_parser("tick", help="chạy một vòng tự vận hành")
    ft = sub.add_parser("founder-time", help="ghi số phút Founder đã bỏ ra")
    ft.add_argument("minutes", type=int)
    ft.add_argument("what")
    v = sub.add_parser("verdict", help="ghi kết luận thẩm định một cơ hội")
    v.add_argument("id")
    v.add_argument("text")
    pr = sub.add_parser("probe", help="đo cung cầu một ngách trên Apify Store")
    pr.add_argument("query", nargs="+")
    er = sub.add_parser("earn", help="doanh thu nền tảng báo, CHƯA phải tiền; tiền về thì dùng record")
    er.add_argument("business"); er.add_argument("period"); er.add_argument("stage", choices=("accrued", "confirmed", "paid"))
    er.add_argument("cents", type=int); er.add_argument("source")
    lg = sub.add_parser("log", help="nhật ký cho báo cáo ngày")
    lg.add_argument("kind", choices=("done", "found", "result", "next")); lg.add_argument("text")
    tr = sub.add_parser("trace", help="đo token, thời gian và chỗ lãng phí của một phiên Claude Code")
    tr.add_argument("transcript"); tr.add_argument("--save"); tr.add_argument("--sentry", action="store_true")
    q = sub.add_parser("add", help="thêm việc vào hàng đợi; rank nhỏ làm trước")
    q.add_argument("id"); q.add_argument("title"); q.add_argument("--rank", type=int, default=50)
    q.add_argument("--due"); q.add_argument("--after")
    sub.add_parser("next", help="lấy việc tiếp theo không bị chặn")
    for name, text in (("done", "xong việc"), ("park", "gác lại, cần Founder"), ("note", "lưu tiến độ dở dang"),
                       ("free", "Founder đã xử lý, làm tiếp được")):
        q = sub.add_parser(name, help=text)
        q.add_argument("id"); q.add_argument("note")
    a = p.parse_args()
    state = State(ROOT)
    try:
        if a.cmd == "rank":
            eligible, blocked = rank(ROOT / "business/opportunities/opportunities.csv")
            print("| Hạng | ID | Cơ hội | Điểm | Bằng chứng |\n|---:|---|---|---:|---|")
            for n, o in enumerate(eligible, 1):
                print(f"| {n} | {o['id']} | {o['name']} | {o['score']:.1f} | {o['evidence']} |")
            print("\nBị loại trước khi chấm điểm:\n")
            for o in blocked:
                print(f"- {o['id']} {o['name']}: {o['gate']}")
        elif a.cmd == "report":
            print(Company(ROOT).report(a.month), end="")
        elif a.cmd == "tick":
            print(Engine(ROOT).tick())
        elif a.cmd == "founder-time":
            log = state.load("founder_time", [])
            state.save("founder_time", log + [{"at": iso(now()), "minutes": a.minutes, "what": a.what}])
        elif a.cmd == "verdict":
            found = state.load("discover_apify", {})
            if a.id not in found:
                raise AMMError(f"Không có cơ hội {a.id}")
            found[a.id]["verdict"] = a.text
            state.save("discover_apify", found)
            state.audit("verdict", id=a.id, text=a.text)
        elif a.cmd == "earn":
            if a.cents < 0:
                raise AMMError("Số tiền không được âm")
            rows = [x for x in state.load("earnings", []) if (x["business"], x["period"]) != (a.business, a.period)]
            rows.append({"business": a.business, "period": a.period, "stage": a.stage, "cents": a.cents,
                         "source": a.source, "at": iso(now())})
            state.save("earnings", rows)
            state.audit("earning", business=a.business, period=a.period, stage=a.stage, cents=a.cents)
        elif a.cmd == "log":
            state.save("journal", (state.load("journal", []) + [{"at": iso(now()), "kind": a.kind, "text": a.text}])[-300:])
        elif a.cmd == "trace":
            session = trace.parse(a.transcript)
            result = trace.summarize(session)
            if a.save:
                state.save(f"traces/{a.save}", {**result, "calls": trace.pack(session)})
            if a.sentry:
                print("Đã gửi", trace.send(session), "lượt tới Sentry")
            print(json.dumps(result, ensure_ascii=False, indent=1))
        elif a.cmd == "add":
            Queue(state).add(a.id, a.title, a.rank, a.due, a.after)
        elif a.cmd == "next":
            item = Queue(state).next()
            print(json.dumps(item, ensure_ascii=False, indent=1) if item else "Hết việc không bị chặn")
        elif a.cmd in ("done", "park", "note", "free"):
            status = {"done": "done", "park": "waiting", "note": "doing", "free": "ready"}[a.cmd]
            Queue(state).set(a.id, status, a.note)
        elif a.cmd == "probe":
            for query in a.query:
                print(json.dumps(discover.probe(query), ensure_ascii=False, indent=1))
        else:
            e = Company(ROOT).record(a.kind, a.usd, a.business, a.evidence, a.approval, a.category, a.recurring)
            print(f"Đã ghi {e['kind']} {usd(e['cents'])}")
    except AMMError as err:
        sys.exit(f"TỪ CHỐI: {err}")


main()
