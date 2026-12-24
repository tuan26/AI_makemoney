import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

from . import discover
from .core import CATEGORIES, KINDS, AMMError, Company, rank, usd
from .engine import Engine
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
    a = p.parse_args()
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
            state = State(ROOT)
            log = state.load("founder_time", [])
            state.save("founder_time", log + [{"at": iso(now()), "minutes": a.minutes, "what": a.what}])
        elif a.cmd == "verdict":
            state = State(ROOT)
            found = state.load("discover_apify", {})
            if a.id not in found:
                raise AMMError(f"Không có cơ hội {a.id}")
            found[a.id]["verdict"] = a.text
            state.save("discover_apify", found)
            state.audit("verdict", id=a.id, text=a.text)
        elif a.cmd == "probe":
            for query in a.query:
                print(json.dumps(discover.probe(query), ensure_ascii=False, indent=1))
        else:
            e = Company(ROOT).record(a.kind, a.usd, a.business, a.evidence, a.approval, a.category, a.recurring)
            print(f"Đã ghi {e['kind']} {usd(e['cents'])}")
    except AMMError as err:
        sys.exit(f"TỪ CHỐI: {err}")


main()
