import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from spacev import attempt, experiment, snapshot


class Delivery(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)

    def test_interruption(self):
        result = experiment()
        self.assertEqual(result["evidence"], "SYNTHETIC")
        self.assertEqual([(r["inbox"], r["pending"]) for r in result["attempts"]],
                         [(1, 1), (1, 0)])

    def test_repeated_loss(self):
        for _ in range(10):
            attempt(self.root, "a", "data", drop_ack=True)
        self.assertEqual(snapshot(self.root), dict(inbox=1, pending=1))

    def test_conflict(self):
        attempt(self.root, "a", "data", drop_ack=True)
        with self.assertRaises(ValueError):
            attempt(self.root, "a", "changed")
        self.assertEqual(snapshot(self.root), dict(inbox=1, pending=1))

    def test_distinct_messages(self):
        attempt(self.root, "a", "same")
        attempt(self.root, "b", "same", drop_ack=True)
        self.assertEqual(attempt(self.root, "a", "same"), "already confirmed")
        self.assertEqual(snapshot(self.root), dict(inbox=2, pending=1))
