import json
import shutil
import tempfile
import unittest
from datetime import timedelta
from pathlib import Path

from amm import discover
from amm.core import AMMError
from amm.engine import Engine
from amm.state import iso, now

REPO = Path(__file__).resolve().parent.parent


def actor(user, title, users, model="PAY_PER_EVENT"):
    return {"username": user, "name": title.replace(" ", "-"), "title": title,
            "stats": {"totalUsers30Days": users}, "currentPricingInfo": {"pricingModel": model}}


class EngineTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        shutil.copytree(REPO / "governance", self.root / "governance")
        self.time = now()
        self.calls = []

        def source(name):
            def run():
                self.calls.append(name)
                return []
            return run
        self.sources = {n: source(n) for n in ("discover_apify",)}
        self.engine = Engine(self.root, clock=lambda: self.time, sources=self.sources)

    def test_runs_when_due_and_resumes_from_disk(self):
        self.engine.tick()
        self.assertEqual(len(self.calls), 1)
        Engine(self.root, clock=lambda: self.time, sources=self.sources).tick()
        self.assertEqual(len(self.calls), 1)
        self.time += timedelta(days=1)
        self.engine.tick()
        self.assertEqual(len(self.calls), 1)
        self.time += timedelta(days=6)
        self.engine.tick()
        self.assertEqual(len(self.calls), 2)

    def test_failure_retries_then_blocks_without_stopping_others(self):
        def boom():
            raise OSError("down")
        self.sources["discover_apify"] = boom
        for _ in range(3):
            report = self.engine.tick()
            self.time += timedelta(hours=9)
        self.assertIn("last_ok", self.engine.state.load("tasks", {})["review_experiments"])
        self.assertIn("discover_apify: OSError: down", report)
        self.assertEqual(self.engine.state.load("tasks", {})["discover_apify"]["status"], "blocked")

    def test_kill_switch(self):
        (self.root / "governance/KILL_SWITCH").touch()
        self.engine.tick()
        self.assertEqual(self.calls, [])

    def experiment(self, days):
        self.engine.state.save("experiments", {"E9": {
            "name": "t", "status": "running", "started_at": iso(self.time - timedelta(days=days)),
            "scale_at_paid": 2, "stop_after_days": 30}})

    def status(self):
        self.engine.review()
        return self.engine.state.load("experiments", {})["E9"]["status"]

    def test_experiment_decisions_use_received_money_only(self):
        self.experiment(29)
        self.assertEqual(self.status(), "running")
        self.engine.company.record("revenue", "1", "E9", "t1")
        self.assertEqual(self.status(), "running")
        self.engine.company.record("revenue", "1", "E9", "t2")
        self.assertEqual(self.status(), "scale")
        self.experiment(30)
        self.engine.company.record("refund", "1", "E9", "t3")
        self.assertEqual(self.status(), "running")  # vẫn còn một khoản đã nhận
        self.engine.company.record("refund", "1", "E9", "t4")
        self.assertEqual(self.status(), "stopped")

    def test_merge_keeps_verdict(self):
        item = {"id": "a", "name": "a"}
        self.engine.merge("x", [item])
        found = self.engine.state.load("x", {})
        found["a"]["verdict"] = "loại"
        self.engine.state.save("x", found)
        self.engine.merge("x", [{"id": "b", "name": "b"}])
        self.assertEqual(self.engine.state.load("x", {})["a"]["verdict"], "loại")

    def test_account_registry_rejects_secrets(self):
        self.engine.state.save("accounts", {"x": {"status": "requested", "founder_task": "t", "api_token": "1"}})
        with self.assertRaises(AMMError):
            self.engine.accounts()

    def test_kpi_never_invents_values(self):
        report = self.engine.tick()
        self.assertIn("| Doanh thu / chi phí AI | chưa có dữ liệu |", report)
        self.assertIn("| Tiền hiện có | $10.00 |", report)

    def test_unpaid_platform_revenue_waits_instead_of_stopping(self):
        self.engine.state.save("earnings", [{"business": "E9", "period": "2027-01", "stage": "accrued", "cents": 900,
                                             "source": "t"}])
        self.experiment(31)
        self.assertEqual(self.status(), "running")
        report = self.engine.tick()
        self.assertIn("| Doanh thu phát sinh, chờ xác nhận | $9.00 |", report)
        self.assertIn("| Tiền đã nhận tháng này | $0.00 |", report)

    def test_portfolio_sorted_by_expected_value(self):
        case = {"probability": 0.1, "net_cents": 1000, "initial_cents": 0, "operating_cents": 0, "days_to_payout": 5}
        self.engine.state.save("experiments", {
            "A": {"name": "thap", "status": "parked"}, "B": {"name": "cao", "status": "parked", "case": case}})
        report = self.engine.tick()
        self.assertLess(report.index("| B | cao"), report.index("| A | thap"))
        self.assertIn("| 10% | $1.00 | 5 |", report)


class DiscoverTest(unittest.TestCase):
    def test_niche_metrics(self):
        items = [actor("a", "Patent Filings Scraper", 100), actor("b", "Patent Filings API", 40),
                 actor("c", "Patent Filings Export", 20, "FREE"), actor("d", "LinkedIn Jobs", 900),
                 actor("e", "LinkedIn Jobs Scraper", 500), actor("f", "Linkedin Jobs API", 400)]
        found = {n["name"]: n for n in discover.niches(items)}
        n = found["patent filings"]
        self.assertEqual((n["actors"], n["users30"], n["typical"]), (3, 160, 30))
        self.assertIsNone(n["blocked"])
        self.assertTrue(found["linkedin jobs"]["blocked"])

    def test_one_author_cannot_make_a_niche(self):
        items = [actor("a", f"Patent Filings {x}", 100) for x in ("One", "Two", "Three")]
        self.assertEqual(discover.niches(items), [])

    def test_store_pagination_stops_and_dedupes(self):
        pages = [[actor("a", "T", 1)], [actor("a", "T", 1), actor("b", "U", 1)], []]
        got = discover.fetch_store(pages=9, get=lambda url: {"data": {"items": pages.pop(0)}})
        self.assertEqual(len(got), 2)

    def test_probe_reports_newcomer_positions(self):
        items = [actor(str(n), "T", n) for n in range(30)] + [actor("x", "Khac", 999)]
        got = discover.probe("t", get=lambda url: {"data": {"items": items}})
        self.assertEqual((got["found"], got["rank10"], got["rank25"], got["median"]), (30, 20, 5, 14.5))
        self.assertEqual(discover.probe("t", get=lambda url: {"data": {"items": []}})["median"], 0)

if __name__ == "__main__":
    unittest.main()
