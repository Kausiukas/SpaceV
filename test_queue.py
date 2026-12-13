"""LAB-05 synthetic FIFO. Integer seconds after a 30 s outage.
Unlimited buffer, limited service. ACKs arrive before timers fire.
Queued copies still consume service after sender confirmation.
"""
from collections import defaultdict, deque
from random import Random
from statistics import mean
import unittest

POLICIES = ("capped", "immediate", "jitter")


def run(policy, seed, capacity, lag, loss=.1):
    if policy not in POLICIES or capacity < 1 or lag < 1:
        raise ValueError("invalid scenario")
    rng, jitter = Random(seed), Random(seed + 1000000)
    due = [rng.randrange(30) - 30 for _ in range(100)]
    lost = {i for i in range(100) if rng.random() < loss}
    delay = [1] * 100
    for i in range(100):
        if policy == "capped":
            while due[i] < 0:
                due[i] += delay[i]
                delay[i] = min(8, delay[i] * 2)
        else:
            due[i] = jitter.randrange(4) if policy == "jitter" else 0
    queue, acks = deque(), defaultdict(set)
    confirmed, inbox = set(), set()
    peak = attempts = 0
    for tick in range(1000):
        confirmed.update(acks.pop(tick, ()))
        if len(confirmed) == 100:
            return dict(seconds=tick, peak=peak, retries=attempts-100,
                        unique=len(inbox), residual=len(queue))
        for i, t in enumerate(due):
            if t == tick and i not in confirmed:
                attempts += 1
                queue.append(i)
                due[i] += delay[i]
                delay[i] = min(8, delay[i] * 2)
        for _ in range(min(capacity, len(queue))):
            i = queue.popleft()
            if i in inbox or i not in lost:
                acks[tick + lag].add(i)
            inbox.add(i)
        peak = max(peak, len(queue))
    raise TimeoutError("unconfirmed after 1000 seconds")


class QueueTest(unittest.TestCase):
    def test_ack_precedes_timer(self):
        self.assertEqual(run("immediate", 0, 100, 1, 0),
                         dict(seconds=1, peak=0, retries=0, unique=100, residual=0))

    def test_late_ack(self):
        result = run("immediate", 0, 100, 2, 0)
        self.assertEqual((result["seconds"], result["retries"]), (2, 100))

    def test_fifo(self):
        result = run("immediate", 0, 50, 1, 0)
        self.assertEqual((result["seconds"], result["peak"], result["residual"]), (2, 50, 50))

    def test_all_confirmed(self):
        for policy in POLICIES:
            self.assertEqual(run(policy, 42, 10, 3)["unique"], 100)


if __name__ == "__main__":
    print("SYNTHETIC capacity lag policy seconds peak retries unique residual")
    for capacity in (10, 25, 50):
        for lag in (1, 3):
            for policy in POLICIES:
                rows = [run(policy, seed, capacity, lag) for seed in range(50)]
                print(capacity, lag, policy, *(mean(r[k] for r in rows) for k in rows[0]))
