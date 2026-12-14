"""LAB-06 offline FIFO comparison. All ticks, ACK loss and capacity are synthetic.

The ACK-aware timer uses the scenario's known capacity and ACK lag as an oracle
upper bound; this is a sensitivity test, not a deployable estimator.
"""
from collections import defaultdict, deque
from math import ceil
from random import Random
from statistics import mean
import unittest


def run_window(seed, capacity, lag, window, *, ack_aware, loss=.1):
    if not (1 <= window <= 100 and capacity >= 1 and lag >= 1 and 0 <= loss <= 1):
        raise ValueError("invalid scenario")
    rng = Random(seed)
    lost = {i for i in range(100) if rng.random() < loss}
    floor = lag + ceil(window / capacity) + 1 if ack_aware else 1
    queue, acks = deque(), defaultdict(set)
    inbox, confirmed, outstanding = set(), set(), set()
    due, delay = {}, {}
    next_id = attempts = peak_queue = peak_outstanding = 0

    for tick in range(1000):
        for i in acks.pop(tick, ()):
            confirmed.add(i)
            outstanding.discard(i)
            due.pop(i, None)
        if len(confirmed) == 100:
            return dict(seconds=tick, peak_queue=peak_queue,
                        peak_outstanding=peak_outstanding, retries=attempts - 100,
                        unique=len(inbox), residual=len(queue), confirmed=100)

        while next_id < 100 and len(outstanding) < window:
            i = next_id
            next_id += 1
            outstanding.add(i)
            due[i] = tick
            delay[i] = floor
        peak_outstanding = max(peak_outstanding, len(outstanding))

        for i in sorted(tuple(outstanding)):
            if due[i] == tick:
                queue.append(i)
                attempts += 1
                due[i] = tick + delay[i]
                delay[i] = min(max(8, floor), delay[i] * 2)

        for _ in range(min(capacity, len(queue))):
            i = queue.popleft()
            if i in inbox or i not in lost:
                acks[tick + lag].add(i)
            inbox.add(i)
        peak_queue = max(peak_queue, len(queue))
    raise TimeoutError("unconfirmed after 1000 synthetic seconds")


class WindowTest(unittest.TestCase):
    def test_ack_aware_no_premature_retry_without_loss(self):
        for capacity in (10, 25, 50):
            for lag in (1, 3):
                for window in (10, 25, 100):
                    row = run_window(42, capacity, lag, window,
                                     ack_aware=True, loss=0)
                    self.assertEqual(row["retries"], 0)

    def test_window_and_dedup(self):
        for seed in range(10):
            for window in (10, 25, 100):
                row = run_window(seed, 10, 3, window, ack_aware=True)
                self.assertEqual((row["confirmed"], row["unique"]), (100, 100))
                self.assertLessEqual(row["peak_outstanding"], window)

    def test_ack_aware_reduces_retry_work_in_fixture(self):
        base = run_window(42, 10, 3, 25, ack_aware=False)
        aware = run_window(42, 10, 3, 25, ack_aware=True)
        self.assertLess(aware["retries"], base["retries"])
        self.assertEqual(aware["unique"], base["unique"])


def compare():
    report = {}
    for capacity in (10, 25, 50):
        for lag in (1, 3):
            for window in (10, 25, 100):
                for aware in (False, True):
                    rows = [run_window(seed, capacity, lag, window,
                                       ack_aware=aware) for seed in range(50)]
                    key = f"capacity={capacity},lag={lag},window={window},aware={aware}"
                    report[key] = {k: round(mean(row[k] for row in rows), 2)
                                   for k in ("seconds", "peak_queue", "retries")}
    return report


if __name__ == "__main__":
    import json
    print(json.dumps({"evidence": "SYNTHETIC", "seeds": "0-49",
                      "comparison": compare()}, sort_keys=True))
