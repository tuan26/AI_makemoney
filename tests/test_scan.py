import base64
import json
import tempfile
import unittest
from pathlib import Path

from audit.scan import render, scan

DEMO = Path(__file__).resolve().parent.parent / "audit/examples/demo_app"


class ScanTest(unittest.TestCase):
    def run_scan(self, **files):
        with tempfile.TemporaryDirectory() as d:
            for name, text in files.items():
                (Path(d) / name.replace("__", ".")).write_text(text)
            return scan(d)

    def titles(self, sql):
        return [f"{f[0]}: {f[1]}" for f in self.run_scan(a__sql=sql)[0]]

    def test_demo(self):
        self.assertEqual([f[0] for f in scan(DEMO)[0]], ["Critical", "High", "High", "Medium", "Review"])

    def test_safe_schema_is_clean(self):
        self.assertEqual(self.titles('''
            create table if not exists "public"."Items" (id int, note text default 'a;b');
            ALTER TABLE ONLY "public"."Items" ENABLE ROW LEVEL SECURITY;
            create policy p on "Items" for all using (auth.uid() = id) with check (auth.uid() = id);
            create function f() returns int language plpgsql security definer set search_path = '' as $x$
              begin create table t (id int); return 1; end; $x$;
            create table private.secret (id int);
            -- create table ghost (id int);
        '''), [])

    def test_later_migrations_win(self):
        self.assertEqual(self.titles("create table a(id int); drop table a;"), [])
        self.assertEqual(len(self.titles(
            "create table a(id int); alter table a enable row level security; alter table a disable row level security;")), 1)
        self.assertEqual(self.titles(
            "create policy p on a for update using (true); drop policy p on a;"), [])

    def test_open_write_check(self):
        self.assertIn("INSERT", self.titles("create policy p on a for insert with check (true);")[0])

    def test_line_number_after_comments(self):
        found = self.run_scan(a__sql="-- x\n/* y\n z */\ncreate table a(id int);\n\ncreate table b(id int);")[0]
        self.assertEqual([f[2] for f in found], ["a.sql:4", "a.sql:6"])

    def test_service_role_jwt_flagged_anon_ignored_and_secret_not_echoed(self):
        def jwt(role):
            body = base64.urlsafe_b64encode(json.dumps({"role": role}).encode()).decode().rstrip("=")
            return f"eyJhbGciOiJIUzI1NiJ9.{body}.signature"
        self.assertEqual(self.run_scan(a__ts=f'k="{jwt("anon")}"')[0], [])
        result = self.run_scan(a__ts=f'k="{jwt("service_role")}"')
        self.assertEqual(result[0][0][0], "Critical")
        self.assertNotIn("signature", render("x", *result))

    def test_missing_migrations_is_stated(self):
        self.assertIn("NOT assessed", render("x", *self.run_scan(a__ts="")))


if __name__ == "__main__":
    unittest.main()
