"""Lõi quản trị AMM: chấm điểm cơ hội, sổ cái, giới hạn chi. Chỉ dùng thư viện chuẩn."""
import csv
import hashlib
import json
from datetime import datetime, timezone
from decimal import Decimal, InvalidOperation
from pathlib import Path

WEIGHTS = {"profit": 25, "speed": 25, "demand": 15, "automation": 15, "scale": 10, "capital": 10}
KINDS = ("revenue", "refund", "expense")
CATEGORIES = ("ai", "infra", "marketing", "fee", "other")


class AMMError(Exception):
    """Thao tác bị từ chối do vi phạm quy tắc hoặc dữ liệu sai."""


def to_cents(text):
    try:
        cents = Decimal(str(text)) * 100
    except InvalidOperation:
        raise AMMError(f"Số tiền không hợp lệ: {text}")
    if not cents.is_finite() or cents <= 0 or cents != cents.to_integral_value():
        raise AMMError("Số tiền phải lớn hơn 0 và có tối đa 2 chữ số thập phân")
    return int(cents)


def usd(cents):
    return f"{'-' if cents < 0 else ''}${abs(cents) / 100:,.2f}"


def rank(path):
    """Loại cơ hội bị chặn TRƯỚC khi chấm điểm, rồi xếp hạng phần còn lại."""
    eligible, blocked = [], []
    with open(path, encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            if row["gate"] != "ok":
                blocked.append(row)
                continue
            total = 0
            for key, weight in WEIGHTS.items():
                value = int(row[key])
                if not 1 <= value <= 10:
                    raise AMMError(f"{row['id']}: {key} phải từ 1 đến 10")
                total += value * weight
            eligible.append({**row, "score": total / 10})
    eligible.sort(key=lambda r: (-r["score"], r["id"]))
    return eligible, blocked


class Company:
    project_start = "2026-12-24T00:00:00+00:00"  # ngày bắt đầu dự án

    def __init__(self, root):
        self.root = Path(root)
        self.ledger = self.root / "data" / "ledger.jsonl"
        self.policy = json.loads((self.root / "governance/policy.json").read_text("utf-8"))

    def entries(self):
        """Đọc sổ cái và kiểm tra chuỗi hash; sửa/xóa dòng ở giữa sẽ bị phát hiện."""
        result, prev = [], ""
        if not self.ledger.exists():
            return result
        for n, line in enumerate(self.ledger.read_text("utf-8").splitlines(), 1):
            entry = json.loads(line)
            digest = entry.pop("hash")
            if entry["prev"] != prev or self._hash(entry) != digest:
                raise AMMError(f"Sổ cái bị sửa đổi ở dòng {n}")
            result.append(entry)
            prev = digest
        self._last = prev
        return result

    @staticmethod
    def _hash(entry):
        return hashlib.sha256(json.dumps(entry, sort_keys=True).encode()).hexdigest()

    def summary(self, month=None):
        entries = self.entries()
        cash = self.policy["initial_capital_cents"]
        totals = dict.fromkeys(KINDS, 0)
        for e in entries:
            cash += e["cents"] if e["kind"] == "revenue" else -e["cents"]
            if month is None or e["at"].startswith(month):
                totals[e["kind"]] += e["cents"]
        profit = totals["revenue"] - totals["refund"] - totals["expense"]
        return {**totals, "profit": profit, "cash": cash}

    def record(self, kind, amount, business, evidence, approval=None, category="other", recurring=False):
        if kind not in KINDS:
            raise AMMError(f"Loại giao dịch không hợp lệ: {kind}")
        if category not in CATEGORIES:
            raise AMMError(f"Nhóm chi phí không hợp lệ: {category}")
        if not business.strip() or not evidence.strip():
            raise AMMError("Phải có mô hình kinh doanh và mã chứng từ thật")
        cents = to_cents(amount)
        entries = self.entries()
        if any(e["kind"] == kind and e["evidence"] == evidence for e in entries):
            raise AMMError("Chứng từ này đã được ghi")
        if kind == "expense":
            self._check_spend(cents, business, approval, entries)
        entry = {
            "at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "kind": kind, "cents": cents, "business": business,
            "evidence": evidence, "approval": approval,
            "category": category, "recurring": bool(recurring),
            "prev": self._last if entries else "",
        }
        entry["hash"] = self._hash(entry)
        self.ledger.parent.mkdir(exist_ok=True)
        with open(self.ledger, "a", encoding="utf-8") as f:
            f.write(json.dumps(entry, ensure_ascii=False) + "\n")
        return entry

    def _check_spend(self, cents, business, approval, entries):
        if (self.root / "governance/KILL_SWITCH").exists():
            raise AMMError("Kill switch đang bật: mọi khoản chi bị chặn")
        if cents > self.summary()["cash"]:
            raise AMMError("Vượt quá số tiền hiện có")
        if approval is None:
            if cents > self.policy["auto_spend_limit_cents"]:
                raise AMMError("Khoản chi cần Founder phê duyệt")
            return
        approvals = json.loads((self.root / "governance/approvals.json").read_text("utf-8"))
        match = next((a for a in approvals if a["id"] == approval), None)
        if match is None or match["business"] != business:
            raise AMMError("Không tìm thấy phê duyệt phù hợp")
        used = sum(e["cents"] for e in entries if e["approval"] == approval)
        if used + cents > match["max_cents"]:
            raise AMMError("Vượt hạn mức của phê duyệt")

    def allocation(self, month):
        """Đề xuất chia lợi nhuận tháng, không vượt tiền có thật. Không tự chuyển tiền."""
        s = self.summary(month)
        base = max(0, min(s["profit"], s["cash"]))
        pct = self.policy["allocation_percent"]
        if sum(pct.values()) != 100:
            raise AMMError("Tổng tỷ lệ phân bổ phải là 100")
        parts = {k: base * v // 100 for k, v in pct.items()}
        parts["reserve"] += base - sum(parts.values())
        return parts

    def report(self, month):
        s, a = self.summary(month), self.allocation(month)
        lines = [f"# Báo cáo {month}", "", "| Chỉ số | Giá trị |", "|---|---:|"]
        for label, value in (("Doanh thu đã nhận", s["revenue"]), ("Hoàn tiền", s["refund"]),
                             ("Chi phí", s["expense"]), ("Lợi nhuận ròng", s["profit"]),
                             ("Tiền hiện có (gồm vốn)", s["cash"])):
            lines.append(f"| {label} | {usd(value)} |")
        if s["revenue"] == 0:
            lines += ["", "Chưa có giao dịch thực tế nào trong tháng."]
        if s["profit"] > 0:
            lines += ["", "Đề xuất phân bổ (chờ Founder duyệt): "
                      f"tái đầu tư {usd(a['reinvest'])}, dự phòng {usd(a['reserve'])}, "
                      f"Founder {usd(a['founder'])}."]
        return "\n".join(lines) + "\n"
