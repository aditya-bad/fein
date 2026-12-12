#!/usr/bin/env python3
"""Quality-dip India, step 1: universe (prereg_v1 section 1).
Current NSE equity list (EQUITY_L.csv, series EQ/BE), listed on or before 30-Jun-2018, sorted, then shuffled with
seed 20261212. Later steps walk this order until 600 usable companies.
Usage: python3 s1_universe.py WORKDIR EQUITY_L.csv   -> WORKDIR/sample.txt
Survivorship: the current list misses delisted firms (accepted bias, reported)."""
import csv, datetime as dt, os, random, sys
W, SRC = sys.argv[1], sys.argv[2]
rows = list(csv.reader(open(SRC, encoding="utf-8", errors="replace")))
hdr = [h.strip() for h in rows[0]]
syms = []
for r in rows[1:]:
    d = dict(zip(hdr, [x.strip() for x in r]))
    if d.get("SERIES") not in ("EQ", "BE"): continue
    try: lst = dt.datetime.strptime(d["DATE OF LISTING"], "%d-%b-%Y").date()
    except Exception: continue
    if lst > dt.date(2018, 6, 30): continue
    syms.append(d["SYMBOL"])
syms.sort()
random.Random(20261212).shuffle(syms)
open(os.path.join(W, "sample.txt"), "w").write("\n".join(syms) + "\n")
print(len(syms), "eligible symbols; first 5:", syms[:5])
