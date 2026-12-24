import tempfile
import unittest

from amm.core import AMMError
from amm.queue import Queue
from amm.state import State


class QueueTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = tmp.name
        self.q = Queue(State(tmp.name))
        self.q.add("post", "Đăng bài", 1, due="2026-12-28")
        self.q.add("follow", "Theo dõi bài", 2, after="post")
        self.q.add("build", "Sửa sản phẩm", 3)

    def test_blocked_task_does_not_stop_the_others(self):
        self.assertEqual(self.q.next()["id"], "post")
        self.q.set("post", "waiting", "Cần Founder bấm đăng")
        self.assertEqual(self.q.next()["id"], "build")  # "follow" phụ thuộc "post" nên cũng bị bỏ qua
        self.assertEqual([x["id"] for x in self.q.waiting()], ["post"])
        self.q.set("build", "done", "xong")
        self.assertIsNone(self.q.next())
        self.q.set("post", "done", "Founder đã đăng")
        self.assertEqual(self.q.next()["id"], "follow")

    def test_next_session_resumes_unfinished_work(self):
        self.q.set("build", "doing", "xong nửa đầu")
        item = Queue(State(self.root)).next()
        self.assertEqual((item["id"], item["note"]), ("build", "xong nửa đầu"))

    def test_bad_ids(self):
        for call in (lambda: self.q.add("post", "x", 1), lambda: self.q.add("y", "x", 1, after="z"),
                     lambda: self.q.set("z", "done", "")):
            self.assertRaises(AMMError, call)


if __name__ == "__main__":
    unittest.main()
