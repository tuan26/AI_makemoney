"""KPI tự chủ. Trả về None khi chưa có dữ liệu, không bao giờ thay bằng ước lượng."""
from datetime import datetime

from .core import usd


def compute(company, state, at):
    month = f"{at:%Y-%m}"
    entries = company.entries()
    current = [e for e in entries if e["at"].startswith(month)]
    s = company.summary(month)
    net = s["revenue"] - s["refund"]

    def spent(category):
        return sum(e["cents"] for e in current if e["kind"] == "expense" and e.get("category") == category)

    first = next((e for e in entries if e["kind"] == "revenue"), None)
    audit = state.audit_entries()
    auto = sum(a["event"] == "task_done" for a in audit)
    founder = [f for f in state.load("founder_time", []) if f["at"].startswith(month)]
    minutes = sum(f["minutes"] for f in founder)
    paid = {}
    for e in entries:
        paid[e["business"]] = paid.get(e["business"], 0) + {"revenue": 1, "refund": -1}.get(e["kind"], 0)
    sales = sum(e["kind"] == "revenue" for e in current)
    return {
        "Lợi nhuận ròng tháng": usd(s["profit"]),
        "Doanh thu định kỳ tháng (MRR)": usd(sum(e["cents"] for e in current if e["kind"] == "revenue" and e.get("recurring"))),
        "Tiền hiện có": usd(s["cash"]),
        "Chi phí mỗi giao dịch (CPA)": usd(spent("marketing") // sales) if sales else None,
        "Ngày tới doanh thu đầu tiên": (datetime.fromisoformat(first["at"]) - datetime.fromisoformat(company.project_start)).days if first else None,
        "Doanh thu / chi phí AI": round(net / spent("ai"), 2) if spent("ai") else None,
        "Tỷ lệ việc tự động": f"{auto / (auto + len(founder)):.0%}" if founder else None,  # chưa ghi việc của Founder thì tỷ lệ vô nghĩa
        "Thời gian Founder tháng (phút)": minutes,
        "Doanh thu / giờ Founder": usd(round(net * 60 / minutes)) if minutes else None,
        "Mô hình đã kiểm chứng (từ 2 giao dịch)": sum(n >= 2 for n in paid.values()),
        "Số tháng còn đủ tiền": round(s["cash"] / s["expense"], 1) if s["expense"] else None,
    }


def render(values):
    return "\n".join(["| Chỉ số | Giá trị |", "|---|---:|",
                      *[f"| {k} | {'chưa có dữ liệu' if v is None else v} |" for k, v in values.items()]])
