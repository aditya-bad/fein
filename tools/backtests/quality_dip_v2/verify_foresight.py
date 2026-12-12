#!/usr/bin/env python3
"""Independent re-check of foresight.py headline numbers (shares no code with foresight.py / stats.py / s5).
Reads the v1 events files (for ret12/bench12) and side_foresight_events.csv (for the forward TTM figures), re-derives
g_fwd, g_rev and the groups from the raw TTM columns, recomputes ex12 from v1, and prints cohort means (event month),
per-group n/share and held-minus-broke with a Welch t across months.
Usage: python3 verify_foresight.py EVENTS_INDIA EVENTS_US SIDE_EVENTS_CSV"""
import csv, math, sys
from collections import defaultdict

fi, fu, fs = sys.argv[1:4]
v1 = {}
for m, fn in (("india", fi), ("us", fu)):
    for r in csv.DictReader(open(fn)):
        if r["class"] == "intact": v1[(m, r["symbol"], r["event_date"])] = float(r["ret12"]) - 0.01 - float(r["bench12"])
side = list(csv.DictReader(open(fs)))
assert len(side) == len(v1), (len(side), len(v1))


def cohort(rows):
    g = defaultdict(list)
    for x in rows: g[x["mo"]].append(x["ex"])
    return [sum(v) / len(v) for v in g.values()]


def mean(a): return sum(a) / len(a)


def var(a):
    mu = mean(a); return sum((x - mu) ** 2 for x in a) / (len(a) - 1)


recs = []
for r in side:
    k = (r["market"], r["symbol"], r["event_date"])
    x = {"m": r["market"], "per": r["period"], "mo": r["event_date"][:7], "ex": v1[k], "A": None, "C": None}
    if r["ttm_eps0"] and r["ttm_eps_fwd"]:
        e0, e1 = float(r["ttm_eps0"]), float(r["ttm_eps_fwd"]); g = (e1 - e0) / abs(e0)
        x["A"] = "held" if g >= 0.10 else ("broke" if g <= -0.10 else "flat")
        assert x["A"] == r["A"], k
    if r["ttm_rev0"] and r["ttm_rev_fwd"]:
        x["C"] = "rev_ge5" if float(r["ttm_rev_fwd"]) / float(r["ttm_rev0"]) - 1 >= 0.05 else "rev_lt5"
        assert x["C"] == r["C"], k
    assert abs(x["ex"] - float(r["ex12"])) < 1e-5, k
    recs.append(x)

for m in ("india", "us"):
    for per in ("train", "test", "all"):
        cell = [x for x in recs if x["m"] == m and (per == "all" or x["per"] == per)]
        have = [x for x in cell if x["A"]]
        out = [f"{m}_{per}: intact {len(cell)}, excluded {len(cell) - len(have)}"]
        cm = {}
        for g in ("held", "flat", "broke"):
            ev = [x for x in have if x["A"] == g]; c = cohort(ev); cm[g] = c
            out.append(f"{g} n={len(ev)} share={len(ev) / len(have):.2f} cohort={mean(c):+.3f}")
        a, b = cm["held"], cm["broke"]
        d = mean(a) - mean(b); t = d / math.sqrt(var(a) / len(a) + var(b) / len(b))
        out.append(f"held-broke={d:+.3f} t={t:+.2f}")
        print(" | ".join(out))
print("all group labels re-derived from TTM columns and ex12 re-derived from v1 files: OK")
