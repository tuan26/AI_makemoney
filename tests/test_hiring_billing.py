"""Chạy main.py với Actor giả để kiểm tra tính tiền, hạn mức và lỗi mà không cần tài khoản Apify."""
import asyncio
import sys
import types
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "products/hiring-monitor"))
PRICE = {"company-checked": 5, "job": 3}  # phần nghìn USD


class FakeActor:
    def __init__(self, options, store, budget):
        self.options, self.store, self.budget = options, store, budget
        self.rows, self.spent, self.status, self.failed = [], 0, None, False

    async def __aenter__(self):
        return self

    async def __aexit__(self, *_):
        return False

    async def get_input(self):
        return self.options

    async def open_key_value_store(self, name):
        return self

    async def get_value(self, key):
        return self.store.get(key)

    async def set_value(self, key, value):
        self.store[key] = value

    async def push_data(self, data, charged_event_name=None):
        data = data if isinstance(data, list) else [data]
        left = {e: (self.budget - self.spent) // p for e, p in PRICE.items()}
        count = len(data) if not charged_event_name else min(len(data), left[charged_event_name])
        self.rows += data[:count]
        if charged_event_name:
            self.spent += count * PRICE[charged_event_name]
        left = {e: (self.budget - self.spent) // p for e, p in PRICE.items()}
        reached = bool(charged_event_name) and (count < len(data) or left[charged_event_name] < 1)
        return types.SimpleNamespace(event_charge_limit_reached=reached, chargeable_within_limit=left,
                                     charged_count=count if charged_event_name else 0)

    async def set_status_message(self, text, is_terminal=False):
        self.status = text

    async def fail(self, status_message):
        self.failed, self.status = True, status_message


def board(*ids):
    return "lever", "acme", [{"jobId": i, "title": i, "url": None, "locations": [], "department": "Eng",
                              "salary": None, "description": "text"} for i in ids]


class BillingTest(unittest.TestCase):
    def run_actor(self, boards, store=None, budget=10_000, **options):
        from_apify = types.ModuleType("apify")
        from_apify.Actor = None
        with mock.patch.dict(sys.modules, {"apify": from_apify}):
            sys.modules.pop("src.main", None)
            from src import main
            from src.boards import BoardError
        actor = FakeActor({"companies": list(boards), **options}, {} if store is None else store, budget)

        def fetch(name):
            if boards[name] is None:
                raise BoardError("down")
            return boards[name]
        with mock.patch.object(main, "Actor", actor), mock.patch.object(main, "DELAY", 0), mock.patch.object(main, "fetch_company", fetch):
            asyncio.run(main.main())
        return actor

    def test_errors_are_reported_and_free(self):
        a = self.run_actor({"bad": None, "good": board("1")})
        self.assertEqual((a.spent, a.failed), (5, False))
        self.assertEqual(sorted(r["recordType"] for r in a.rows), ["error", "summary"])
        self.assertEqual((self.run_actor({"bad": None}).spent, self.run_actor({"bad": None}).failed), (0, True))
        self.assertTrue(self.run_actor({}).failed)

    def test_baseline_free_jobs_then_pay_only_for_changes(self):
        store = {}
        self.assertEqual(self.run_actor({"a": board("1", "2")}, store).spent, 5)
        self.assertEqual(self.run_actor({"a": board("1", "2")}, store).spent, 5)
        self.assertEqual(self.run_actor({"a": board("2", "3")}, store).spent, 5 + 2 * 3)

    def test_full_mode_charges_every_job_and_hides_descriptions(self):
        a = self.run_actor({"a": board("1", "2")}, onlyChanges=False)
        self.assertEqual(a.spent, 5 + 2 * 3)
        self.assertNotIn("description", a.rows[1])

    def test_same_board_twice_is_charged_once(self):
        self.assertEqual(self.run_actor({"a": board("1"), "https://a": board("1")}).spent, 5)

    def test_limit_is_never_exceeded_and_rest_comes_next_run(self):
        store = {}
        self.run_actor({"a": board()}, store)
        now = board("1", "2", "3")
        for budget in range(0, 17):
            state = dict(store)
            with self.subTest(budget):
                first = self.run_actor({"a": now}, state, budget)
                self.assertLessEqual(first.spent, budget)
                second = self.run_actor({"a": now}, state)
                jobs = [r["jobId"] for r in first.rows + second.rows if r["recordType"] == "job"]
                self.assertEqual(sorted(jobs), ["1", "2", "3"])  # không mất, không tính trùng


if __name__ == "__main__":
    unittest.main()
