import json
import tempfile
import unittest
from pathlib import Path

from amm import trace


def user(at, content):
    return {"type": "user", "timestamp": f"2026-12-24T{at}Z", "message": {"content": content}}


def model(at, id, *blocks, written=10):
    return {"type": "assistant", "timestamp": f"2026-12-24T{at}Z", "message": {
        "id": id, "model": "m", "content": list(blocks),
        "usage": {"input_tokens": 1, "cache_read_input_tokens": 5, "cache_creation_input_tokens": written, "output_tokens": 2}}}


def use(id, name):
    return {"type": "tool_use", "id": id, "name": name, "input": {"secret": "hush"}}


def result(id, error=False):
    return [{"type": "tool_result", "tool_use_id": id, "content": "private", "is_error": error}]


class TraceTest(unittest.TestCase):
    def setUp(self):
        rows = [user("01:00:00", "private question"), model("01:00:05", "a", use("t1", "Bash")),
                model("01:00:06", "a", use("t2", "Approve")), user("01:00:08", result("t1", True)),
                user("02:00:06", result("t2")), model("02:00:10", "b", written=999),
                {"type": "system", "content": "x"}, user("02:01:00", "next"), model("02:01:01", "c")]
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "s.jsonl"
            path.write_text("\n".join(map(json.dumps, rows)))
            self.turns = trace.parse(path)

    def test_summary(self):
        s = trace.summarize(self.turns)
        self.assertEqual((s["turns"], s["model_calls"]), (2, 3))  # hai dòng cùng id là một lời gọi
        self.assertEqual(s["tokens"], {"fresh": 3, "cached": 15, "written": 1019, "output": 6})
        self.assertEqual(s["waits_for_human"], [{"tool": "Approve", "seconds": 3600, "tokens_rewritten_after": 999}])
        self.assertEqual(s["tools"]["Bash"]["errors"], 1)

    def test_saved_trace_can_be_replayed(self):
        packed = json.loads(json.dumps(trace.pack(self.turns)))
        self.assertNotIn("model", json.dumps(packed))
        self.assertEqual(trace.unpack(packed, "m"), self.turns)

    def test_content_never_leaves_the_transcript(self):
        kept = json.dumps([self.turns, trace.summarize(self.turns)], default=str)
        self.assertNotIn("private", kept)
        self.assertNotIn("hush", kept)


if __name__ == "__main__":
    unittest.main()
