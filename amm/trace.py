"""Đọc nhật ký phiên Claude Code thành trace. Chỉ lấy số đo, không bao giờ lấy nội dung hội thoại."""
import json
import os
from collections import defaultdict
from datetime import datetime

WAIT = 600  # lệnh gọi công cụ dài hơn 10 phút được coi là đang chờ người


def _time(text):
    return datetime.fromisoformat(text.replace("Z", "+00:00"))


def parse(path):
    """Trả về các lượt; mỗi lượt có lời gọi model và công cụ, kèm thời gian và token."""
    turns, calls, tools, last = [], {}, {}, None
    with open(path, encoding="utf-8") as f:
        for line in f:
            row = json.loads(line)
            if row.get("type") not in ("user", "assistant") or not row.get("timestamp"):
                continue
            at, message = _time(row["timestamp"]), row["message"]
            blocks = message["content"] if isinstance(message["content"], list) else []
            if row["type"] == "user":
                results = [b for b in blocks if b.get("type") == "tool_result"]
                for b in results:
                    if tool := tools.get(b["tool_use_id"]):
                        size = len(json.dumps(b.get("content"), ensure_ascii=False))
                        tool.update(end=at, chars=size, error=bool(b.get("is_error")))
                if not results and (not turns or turns[-1]["calls"]):
                    turns.append({"start": at, "calls": [], "tools": []})
            else:
                if not turns:
                    turns.append({"start": at, "calls": [], "tools": []})
                if message["id"] not in calls:  # một lời gọi được ghi thành nhiều dòng
                    calls[message["id"]] = {"start": last or at, "model": message.get("model")}
                    turns[-1]["calls"].append(calls[message["id"]])
                u = message.get("usage") or {}
                calls[message["id"]].update(
                    end=at, output=u.get("output_tokens", 0), cached=u.get("cache_read_input_tokens", 0),
                    written=u.get("cache_creation_input_tokens", 0), fresh=u.get("input_tokens", 0))
                for b in blocks:
                    if b.get("type") == "tool_use":
                        tools[b["id"]] = {"name": b["name"], "start": at, "end": at, "chars": 0, "error": False}
                        turns[-1]["tools"].append(tools[b["id"]])
            last = at
    return [t for t in turns if t["calls"]]


def pack(turns):
    """Dạng lưu được vào Git: thời gian và số đo, không có tên model hay nội dung."""
    def row(x):
        return {k: v.isoformat() if hasattr(v, "isoformat") else v for k, v in x.items() if k != "model"}
    return [{"start": t["start"].isoformat(), "calls": [row(c) for c in t["calls"]], "tools": [row(x) for x in t["tools"]]}
            for t in turns]


def unpack(rows, model):
    def full(x):
        return {**x, "start": _time(x["start"]), "end": _time(x["end"])}
    return [{"start": _time(t["start"]), "calls": [{**full(c), "model": model} for c in t["calls"]],
             "tools": [full(x) for x in t["tools"]]} for t in rows]


def summarize(turns):
    calls = [c for t in turns for c in t["calls"]]
    by_tool = defaultdict(lambda: {"calls": 0, "seconds": 0, "chars": 0, "errors": 0})
    waits = []
    for t in turns:
        for x in t["tools"]:
            seconds = (x["end"] - x["start"]).total_seconds()
            row = by_tool[x["name"]]
            row["calls"] += 1
            row["seconds"] = round(row["seconds"] + seconds, 1)
            row["chars"] += x["chars"]
            row["errors"] += x["error"]
            if seconds > WAIT:
                after = next((c for c in calls if c["start"] >= x["end"]), None)
                waits.append({"tool": x["name"], "seconds": round(seconds),
                              "tokens_rewritten_after": after["written"] if after else None})
    return {
        "turns": len(turns), "model_calls": len(calls),
        "model_seconds": round(sum((c["end"] - c["start"]).total_seconds() for c in calls)),
        "tokens": {k: sum(c[k] for c in calls) for k in ("fresh", "cached", "written", "output")},
        "largest_cache_write": max((c["written"] for c in calls), default=0),
        "waits_for_human": waits, "tools": dict(by_tool),
    }


def send(turns, dsn=None, transport=None, environment="build", conversation=None):
    """Gửi trace tới Sentry với thời gian gốc. Cần `pip install sentry-sdk>=3` và biến SENTRY_DSN."""
    import sentry_sdk
    sentry_sdk.init(dsn=dsn or os.environ["SENTRY_DSN"], traces_sample_rate=1.0, default_integrations=False,
                    environment=environment, transport=transport, server_name="amm")
    agent = {"gen_ai.agent.name": "ai-money-machine", "gen_ai.provider.name": "anthropic"}
    if conversation:
        agent["gen_ai.conversation.id"] = conversation
    everything = [c for t in turns for c in t["calls"]]

    def child(parent, op, name, start, end, extra, error=False):
        span = sentry_sdk.traces.start_span(
            name, {**agent, "sentry.op": f"gen_ai.{op}", "gen_ai.operation.name": op, **extra},
            parent_span=parent, active=False, start_timestamp=start)
        span.status = "error" if error else "ok"
        span.end(end)

    for n, t in enumerate(turns, 1):
        sentry_sdk.traces.new_trace()
        root = sentry_sdk.traces.start_span(
            f"invoke_agent ai-money-machine turn {n}",
            {**agent, "sentry.op": "gen_ai.invoke_agent", "gen_ai.operation.name": "invoke_agent"},
            parent_span=None, active=False, start_timestamp=t["start"])
        for c in t["calls"]:
            total = c["fresh"] + c["cached"] + c["written"]
            child(root, "chat", f"chat {c['model']}", c["start"], c["end"], {
                "gen_ai.request.model": c["model"], "gen_ai.usage.input_tokens": total,
                "gen_ai.usage.cache_read.input_tokens": c["cached"], "gen_ai.usage.cache_creation.input_tokens": c["written"],
                "gen_ai.usage.output_tokens": c["output"], "gen_ai.usage.total_tokens": total + c["output"]})
        for x in t["tools"]:
            seconds, wait = (x["end"] - x["start"]).total_seconds(), {}
            if seconds > WAIT:  # dấu hiệu trung tâm: chờ bao lâu, và lời gọi model kế tiếp phải nạp lại bao nhiêu
                after = next((c for c in everything if c["start"] >= x["end"]), None)
                wait = {"agent.waited_for_human": True, "agent.wait_seconds": seconds,
                        "agent.tokens_rewritten_after": after["written"] if after else 0}
            child(root, "execute_tool", f"execute_tool {x['name']}", x["start"], x["end"],
                  {"gen_ai.tool.name": x["name"], "tool.output_chars": x["chars"], **wait}, x["error"])
        root.end(max(x["end"] for x in t["calls"] + t["tools"]))
    sentry_sdk.flush(timeout=20)
    return len(turns)
