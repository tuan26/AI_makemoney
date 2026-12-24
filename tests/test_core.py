import json
import tempfile
import unittest
from pathlib import Path

from amm.core import WEIGHTS, AMMError, Company, rank

REPO = Path(__file__).resolve().parent.parent


class CompanyTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        (self.root / "governance").mkdir()
        (self.root / "governance/policy.json").write_text((REPO / "governance/policy.json").read_text())
        self.approve([])
        self.co = Company(self.root)

    def approve(self, items):
        (self.root / "governance/approvals.json").write_text(json.dumps(items))

    def test_spend_needs_matching_approval_and_cumulative_cap(self):
        with self.assertRaises(AMMError):
            self.co.record("expense", "1", "O01", "e1")
        self.approve([{"id": "A1", "business": "O01", "max_cents": 300}])
        self.co.record("expense", "2", "O01", "e1", "A1")
        with self.assertRaises(AMMError):
            self.co.record("expense", "1.01", "O01", "e2", "A1")
        with self.assertRaises(AMMError):
            self.co.record("expense", "1", "O02", "e2", "A1")
        self.assertEqual(self.co.summary()["cash"], 800)

    def test_cannot_exceed_capital_or_bypass_kill_switch(self):
        self.approve([{"id": "A1", "business": "O01", "max_cents": 99999}])
        with self.assertRaises(AMMError):
            self.co.record("expense", "10.01", "O01", "e1", "A1")
        (self.root / "governance/KILL_SWITCH").touch()
        with self.assertRaises(AMMError):
            self.co.record("expense", "1", "O01", "e1", "A1")

    def test_revenue_needs_unique_evidence(self):
        with self.assertRaises(AMMError):
            self.co.record("revenue", "5", "O01", " ")
        self.co.record("revenue", "5", "O01", "tx1")
        with self.assertRaises(AMMError):
            self.co.record("revenue", "5", "O01", "tx1")

    def test_bad_amounts(self):
        for bad in ("0", "-1", "1.001", "NaN", "Infinity", "abc"):
            with self.subTest(bad), self.assertRaises(AMMError):
                self.co.record("revenue", bad, "O01", "x")

    def test_tampering_is_detected(self):
        self.co.record("revenue", "5", "O01", "tx1")
        self.co.record("revenue", "6", "O01", "tx2")
        self.co.ledger.write_text(self.co.ledger.read_text().replace('"cents": 500', '"cents": 900'))
        with self.assertRaises(AMMError):
            self.co.summary()

    def test_allocation_matches_brd_example(self):
        self.co.record("revenue", "1000", "O01", "tx1")
        month = self.co.entries()[0]["at"][:7]
        self.assertEqual(self.co.allocation(month), {"reinvest": 50000, "reserve": 20000, "founder": 30000})
        self.assertEqual(self.co.allocation("2000-01"), {"reinvest": 0, "reserve": 0, "founder": 0})


class RankTest(unittest.TestCase):
    def test_weights_and_real_dataset(self):
        self.assertEqual(sum(WEIGHTS.values()), 100)
        ok, blocked = rank(REPO / "business/opportunities/opportunities.csv")
        self.assertGreaterEqual(len(ok + blocked), 30)
        self.assertEqual(len({o["id"] for o in ok + blocked}), len(ok + blocked))
        self.assertEqual(ok, sorted(ok, key=lambda o: (-o["score"], o["id"])))


if __name__ == "__main__":
    unittest.main()
