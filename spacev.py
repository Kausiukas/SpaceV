"""Offline delivery model. All peers and events are synthetic."""
from contextlib import closing
import json
from pathlib import Path
import sqlite3
from tempfile import TemporaryDirectory


def attempt(root, message_id, body, *, drop_ack=False):
    """One attempt, including a simulated interruption after receiver commit."""
    with closing(sqlite3.connect(root / "sender.db")) as tx:
        with tx:
            tx.execute("CREATE TABLE IF NOT EXISTS outbox "
                       "(id TEXT PRIMARY KEY, body TEXT, acked INTEGER DEFAULT 0)")
            tx.execute("INSERT OR IGNORE INTO outbox(id,body) VALUES (?,?)",
                       (message_id, body))
            original, acked = tx.execute(
                "SELECT body,acked FROM outbox WHERE id=?", (message_id,)).fetchone()
            if original != body:
                raise ValueError("ID reused with different body")
        if acked:
            return "already confirmed"

        with closing(sqlite3.connect(root / "receiver.db")) as rx:
            with rx:
                rx.execute("CREATE TABLE IF NOT EXISTS inbox "
                           "(id TEXT PRIMARY KEY, body TEXT)")
                rx.execute("INSERT OR IGNORE INTO inbox VALUES (?,?)", (message_id, body))
                saved, = rx.execute("SELECT body FROM inbox WHERE id=?",
                                    (message_id,)).fetchone()
                if saved != body:
                    raise ValueError("receiver conflict")
        if drop_ack:
            return "committed, ACK suppressed"
        with tx:
            tx.execute("UPDATE outbox SET acked=1 WHERE id=?", (message_id,))
        return "confirmed"


def snapshot(root):
    with closing(sqlite3.connect(root / "sender.db")) as tx, closing(
            sqlite3.connect(root / "receiver.db")) as rx:
        return dict(inbox=rx.execute("SELECT count(*) FROM inbox").fetchone()[0],
                    pending=tx.execute("SELECT count(*) FROM outbox WHERE acked=0").fetchone()[0])


def experiment():
    with TemporaryDirectory() as temp:
        root = Path(temp)
        rows = []
        for drop in (True, False):
            event = attempt(root, "fixture-1", "hello", drop_ack=drop)
            rows.append(dict(id="fixture-1", event=event, **snapshot(root)))
        return dict(evidence="SYNTHETIC", case="lost-ack", attempts=rows)


if __name__ == "__main__":
    print(json.dumps(experiment(), indent=2))
