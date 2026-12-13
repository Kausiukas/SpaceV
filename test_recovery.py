"""LAB-02 synthetic process interruption. Run with python -m unittest."""
from contextlib import closing
import os
from pathlib import Path
import sqlite3
import subprocess
import sys
import tempfile
import unittest

from spacev import attempt, snapshot


def recover(root):
    with closing(sqlite3.connect(root / "sender.db")) as db:
        pending = db.execute("SELECT id,body FROM outbox WHERE acked=0").fetchall()
    for key, body in pending:
        attempt(root, key, body)


class Recovery(unittest.TestCase):
    def test_restart(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            cmd = [sys.executable, __file__, directory]
            first = subprocess.run(cmd + ["interrupt"], timeout=10)
            self.assertEqual(first.returncode, 42)
            self.assertEqual(snapshot(root), {"inbox": 1, "pending": 1})
            subprocess.run(cmd + ["recover"], timeout=10, check=True)
            self.assertEqual(snapshot(root), {"inbox": 1, "pending": 0})
            with closing(sqlite3.connect(root / "receiver.db")) as db:
                self.assertEqual(db.execute("SELECT id,body FROM inbox").fetchall(),
                                 [("restart-1", "fixture")])


if __name__ == "__main__":
    if len(sys.argv) == 1:
        unittest.main()
    else:
        root = Path(sys.argv[1])
        if sys.argv[2] == "interrupt":
            event = attempt(root, "restart-1", "fixture", drop_ack=True)
            if event == "committed, ACK suppressed":
                os._exit(42)
            raise RuntimeError(event)
        elif sys.argv[2] == "recover":
            recover(root)
        else:
            raise ValueError("unknown scenario")
