"""Hàng đợi việc: gặp việc cần Founder thì gác lại và lấy việc độc lập tiếp theo, không ngồi chờ."""
from .core import AMMError
from .state import iso, now

NAME = "queue"
STATUSES = ("ready", "doing", "waiting", "done")


class Queue:
    def __init__(self, state, clock=now):
        self.state, self.clock = state, clock

    def items(self):
        return self.state.load(NAME, [])

    def add(self, id, title, rank, due=None, after=None):
        items = self.items()
        if any(x["id"] == id for x in items):
            raise AMMError(f"Việc {id} đã có")
        if after and not any(x["id"] == after for x in items):
            raise AMMError(f"Không có việc {after}")
        self.state.save(NAME, items + [{"id": id, "title": title, "rank": rank, "due": due, "after": after,
                                        "status": "ready", "note": "", "at": iso(self.clock())}])

    def set(self, id, status, note):
        items = self.items()
        item = next((x for x in items if x["id"] == id), None)
        if not item:
            raise AMMError(f"Không có việc {id}")
        item.update(status=status, note=note, at=iso(self.clock()))
        self.state.save(NAME, items)
        self.state.audit("queue", id=id, status=status, note=note)

    def next(self):
        """Việc đang làm dở trước, rồi hạng nhỏ trước. Bỏ qua việc chờ Founder và việc phụ thuộc chưa xong."""
        items = self.items()
        done = {x["id"] for x in items if x["status"] == "done"}
        free = [x for x in items if x["status"] in ("doing", "ready") and (not x["after"] or x["after"] in done)]
        if not free:
            return None
        item = min(free, key=lambda x: (x["status"] != "doing", x["rank"], x["due"] or "9999"))
        if item["status"] == "ready":
            self.set(item["id"], "doing", item["note"])
        return item

    def waiting(self):
        """Các yêu cầu Founder, gom thành một nhóm; việc có hạn đứng trước."""
        return sorted((x for x in self.items() if x["status"] == "waiting"), key=lambda x: (x["due"] or "9999", x["rank"]))
