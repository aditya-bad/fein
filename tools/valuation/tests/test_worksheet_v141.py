"""v1.4.1 (L73): a scenario with a 5-yr multiple <= 0 must not crash the probability block; it counts as a 0x point mass."""
import copy
import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
VAL = os.path.dirname(HERE)
sys.path.insert(0, VAL)
import worksheet as ws  # noqa: E402


class NonPositiveMultiple(unittest.TestCase):
    def test_negative_bear_does_not_crash(self):
        d = ws.load_input(os.path.join(VAL, "examples", "CHENNPETRO_v14_path.json"))
        d = copy.deepcopy(d)
        bear = d["scenarios"][0]
        bear["eps_path"] = [-500.0] * min(5, d.get("years", 10))
        res = ws.run(d)
        sa = res["scenarios"] if "scenarios" in res and isinstance(res["scenarios"], dict) else res
        text = ws.render(res)
        self.assertIn("P(", text)
        # find the probability block wherever run() stores it
        found = [v for v in _walk(res) if isinstance(v, dict) and "p_ge_3x" in v]
        self.assertTrue(found, "probability block missing")
        blk = found[0]
        self.assertGreaterEqual(blk["ev_mult5"], 0.0)
        self.assertGreaterEqual(blk["p_le_half"], bear["prob"] - 1e-9)
        self.assertLessEqual(blk["p_ge_3x"], 1.0 - bear["prob"] + 1e-9)


def _walk(o):
    yield o
    if isinstance(o, dict):
        for v in o.values():
            yield from _walk(v)
    elif isinstance(o, list):
        for v in o:
            yield from _walk(v)


if __name__ == "__main__":
    unittest.main()
