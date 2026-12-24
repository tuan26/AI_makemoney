import argparse
import sys
from datetime import datetime, timezone
from pathlib import Path

from .core import KINDS, AMMError, Company, rank, usd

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
        else:
            e = Company(ROOT).record(a.kind, a.usd, a.business, a.evidence, a.approval)
            print(f"Đã ghi {e['kind']} {usd(e['cents'])}")
    except AMMError as err:
        sys.exit(f"TỪ CHỐI: {err}")


main()
