import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "products/hiring-monitor"))
from src.boards import BoardError, apply, compare, fetch_company, parse_company, summary, text_of  # noqa: E402


def gh(*jobs):
    return {"jobs": [{"id": i, "title": t, "absolute_url": f"https://x/{i}", "location": {"name": "Berlin"},
                      "departments": [{"name": d}], "content": "&lt;p&gt;Hi &amp;amp; bye&lt;/p&gt;"} for i, t, d in jobs]}


class BoardsTest(unittest.TestCase):
    def jobs(self, *jobs):
        return fetch_company("greenhouse:acme", get=lambda url: gh(*jobs))[2]

    def test_parse(self):
        self.assertEqual(parse_company("https://jobs.lever.co/acme/123?x=1"), [("lever", "acme")])
        self.assertEqual(parse_company("https://boards.greenhouse.io/embed/job_board?for=acme"), [("greenhouse", "acme")])
        self.assertEqual(parse_company("jobs.ashbyhq.com/My%20Co"), [("ashby", "My Co")])
        self.assertEqual(len(parse_company("acme")), 4)
        for bad in ("https://evil.com/acme", "https://jobs.lever.co.evil.com/a", "workday:acme", "", "..", "https://jobs.lever.co/"):
            with self.subTest(bad), self.assertRaises(BoardError):
                parse_company(bad)

    def test_bare_name_tries_providers_and_skips_empty_match(self):
        def get(url):
            return {"jobs": []} if "greenhouse" in url else None if "lever" in url else {
                "jobs": [{"id": "a", "title": "T", "isListed": True}, {"id": "b", "title": "Hidden", "isListed": False}]}
        ats, _, jobs = fetch_company("acme", get)
        self.assertEqual((ats, [j["jobId"] for j in jobs]), ("ashby", ["a"]))

    def test_lever_fields(self):
        data = [{"id": "1", "text": "Dev", "createdAt": 0, "categories": {"location": "Oslo", "department": "Eng"},
                 "salaryRange": {"min": 1, "max": 2, "currency": "EUR"}}]
        job = fetch_company("lever:acme", lambda url: data)[2][0]
        self.assertEqual((job["postedAt"], job["locations"], job["salary"]["currency"]),
                         ("1970-01-01T00:00:00+00:00", ["Oslo"], "EUR"))

    def test_unexpected_format_is_an_error_not_an_empty_board(self):
        for data in ({"error": "x"}, {"jobs": [{"title": "no id"}]}, {"jobs": None}):
            with self.assertRaises(BoardError):
                fetch_company("greenhouse:acme", lambda url: data)

    def test_change_cycle(self):
        first = compare(self.jobs((1, "A", "Eng"), (2, "B", "Eng")), None)
        self.assertEqual({r["change"] for r in first}, {"baseline"})
        self.assertIsNone(summary(first, True)["newJobs"])
        state = apply(None, first)
        rows = compare(self.jobs((1, "A+", "Eng"), (3, "C", "Security")), state)
        self.assertEqual({r["jobId"]: r["change"] for r in rows}, {"1": "changed", "2": "closed", "3": "new"})
        s = summary(rows, False)
        self.assertEqual((s["openJobs"], s["openJobsLastRun"], s["growthPercent"]), (2, 2, 0.0))
        self.assertEqual(s["firstTimeDepartments"], ["Security"])

    def test_undelivered_changes_come_back_next_run(self):
        state = apply(None, compare(self.jobs((1, "A", "Eng")), None))
        now = self.jobs((2, "B", "Eng"), (3, "C", "Eng"))
        rows = compare(now, state)
        state = apply(state, rows[:1])
        again = {r["jobId"]: r["change"] for r in compare(now, state)}
        self.assertEqual(again, {"2": "unchanged", "3": "new", "1": "closed"})

    def test_empty_baseline_is_remembered(self):
        self.assertEqual([r["change"] for r in compare(self.jobs((1, "A", "Eng")), apply(None, []))], ["new"])

    def test_text(self):
        self.assertEqual(text_of("&lt;p&gt;Hi &amp;amp; bye&lt;/p&gt;&lt;p&gt;x&lt;/p&gt;"), "Hi & bye\nx")


if __name__ == "__main__":
    unittest.main()
