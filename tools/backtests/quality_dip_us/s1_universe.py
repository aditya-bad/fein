#!/usr/bin/env python3
"""Quality-dip US, step 1: universe (prereg_v1 section 1).
Candidates = every CIK that appears in the SEC XBRL frames dei/EntityPublicFloat (USD, instants CY2011Q1I..CY2025Q2I)
with a public float >= $1bn at least once (impl prefilter: float <= market cap, so a firm that never had $1bn float
rarely reaches the $2bn band; documented as a deviation). Sorted by CIK, shuffled with seed 20261212.
SIC exclusion (6000-6799, 4900-4999) and the $2bn-$1tn band are applied later (s2 / s4) from submissions and prices.
Usage: python3 s1_universe.py WORKDIR  -> WORKDIR/sample.txt (CIKs in walk order)
Survivorship: only firms with a current ticker get Yahoo prices (s2), so delisted firms mostly drop (reported)."""
import os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import sec_get

W = sys.argv[1]
frames = [f"CY{y}Q{q}I" for y in range(2011, 2026) for q in range(1, 5)][:-2]   # ..CY2025Q2I
best = {}
for fr in frames:
    d = sec_get(f"https://data.sec.gov/api/xbrl/frames/dei/EntityPublicFloat/USD/{fr}.json",
                os.path.join(W, "frames", f"float_{fr}.json"))
    for r in (d or {}).get("data", []):
        best[r["cik"]] = max(best.get(r["cik"], 0), r["val"])
ciks = sorted(c for c, v in best.items() if v >= 1e9)
random.Random(20261212).shuffle(ciks)
open(os.path.join(W, "sample.txt"), "w").write("\n".join(map(str, ciks)) + "\n")
print(len(best), "CIKs in float frames;", len(ciks), "with float >= $1bn; first 5:", ciks[:5])
