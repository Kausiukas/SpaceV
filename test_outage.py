"""LAB-03. Synthetic seconds, unlimited link capacity, immediate ACKs."""
from collections import Counter
from statistics import mean
import json
from pathlib import Path
from random import Random
from tempfile import TemporaryDirectory
import unittest

from spacev import attempt, snapshot


def simulate(backoff, seed=42, duration=30, count=100, *, reconnect=None):
    """Reconnect replaces pending timers and resets backoff. Jitter spans 0–3 s."""
    if reconnect not in (None, "immediate", "jitter"):
        raise ValueError(reconnect)
    bursts = Counter()
    jitter = Random(seed + 1000000)
    rng = Random(seed)
    arrivals = [rng.randrange(duration) for _ in range(count)]
    lost = {i for i in range(count) if rng.random() < 0.1}
    calls = confirmed = repeats = drain = 0
    with TemporaryDirectory() as temp:
        root = Path(temp)
        for i, t in enumerate(arrivals):
            delay = 1
            received = False
            triggered = False
            while t <= duration + 16:
                calls += 1
                if t >= duration:
                    if reconnect and not triggered:
                        t = duration + (jitter.randrange(4) if reconnect == "jitter" else 0)
                        delay = 1
                        triggered = True
                    bursts[t] += 1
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
        return dict(peak=max(bursts.values(), default=0), queued=count, confirmed=confirmed, attempts=calls,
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


    def test_reconnect(self):
        for seed in range(3):
            base = simulate(True, seed)
            for mode in ("immediate", "jitter"):
                row = simulate(True, seed, reconnect=mode)
                for key in ("confirmed", "inbox", "attempts", "replayed", "pending"):
                    self.assertEqual(row[key], base[key])
                if mode == "immediate":
                    self.assertEqual(row["peak"], 100)
                    self.assertEqual(row["drain_seconds"], 1)
                else:
                    self.assertLessEqual(row["drain_seconds"], 4)


def compare():
    """Paired seeds, peak measured in one-second bins after restoration."""
    report = {}
    for mode in (None, "immediate", "jitter"):
        rows = [simulate(True, seed, reconnect=mode) for seed in range(50)]
        if any((r["confirmed"], r["inbox"], r["pending"]) != (100, 100, 0)
               for r in rows):
            raise AssertionError("incomplete recovery")
        report[mode or "capped"] = {
            key: dict(mean=mean(r[key] for r in rows), worst=max(r[key] for r in rows))
            for key in ("peak", "drain_seconds", "attempts")}
    return report


if __name__ == "__main__":
    print(json.dumps(dict(evidence="SYNTHETIC", seeds="0-49", comparison=compare())))
