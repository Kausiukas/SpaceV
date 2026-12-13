"""LAB-03. Synthetic seconds, unlimited link capacity, immediate ACKs."""
import json
from pathlib import Path
from random import Random
from tempfile import TemporaryDirectory
import unittest

from spacev import attempt, snapshot


def simulate(backoff, seed=42, duration=30, count=100):
    rng = Random(seed)
    arrivals = [rng.randrange(duration) for _ in range(count)]
    lost = {i for i in range(count) if rng.random() < 0.1}
    calls = confirmed = repeats = drain = 0
    with TemporaryDirectory() as temp:
        root = Path(temp)
        for i, t in enumerate(arrivals):
            delay = 1
            received = False
            while t <= duration + 16:
                calls += 1
                if t >= duration:
                    repeats += int(received)
                    state = attempt(root, str(i), "fixture", drop_ack=i in lost and not received)
                    received = True
                    if state == "confirmed":
                        confirmed += 1
                        drain = max(drain, t - duration)
                        break
                t += delay
                if backoff:
                    delay = min(8, delay * 2)
        return dict(queued=count, confirmed=confirmed, attempts=calls,
                    replayed=repeats, drain_seconds=drain, **snapshot(root))


class Outage(unittest.TestCase):
    def test_delivery(self):
        for policy in (True, False):
            row = simulate(policy)
            self.assertEqual((row["confirmed"], row["inbox"], row["pending"]), (100, 100, 0))
            self.assertGreater(row["replayed"], 0)

    def test_retry_cost(self):
        fixed, capped = simulate(False), simulate(True)
        self.assertEqual(fixed["replayed"], capped["replayed"])
        self.assertLess(capped["attempts"], fixed["attempts"])
        self.assertGreater(capped["drain_seconds"], fixed["drain_seconds"])


if __name__ == "__main__":
    print(json.dumps(dict(evidence="SYNTHETIC", fixed=simulate(False), capped=simulate(True))))
