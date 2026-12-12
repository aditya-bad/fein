#!/usr/bin/env python3
"""Quality-dip v2, Stage A (exploration on the v1 samples) + the mechanical selection rule (prereg_v2 section 4).
Usage: python3 stageA.py OUTDIR A_india.csv A_us.csv   (CSV files from entries.py on the v1 Intact events at 30%)
Writes OUTDIR/stageA.json and prints the all-rules x 4-cells table plus the selection result.
Cells (split by EVENT date, as v1): India train 2019-21 / test 2022-mid-25; US train 2012-18 / test 2019-mid-25.
Selection (frozen): a rule qualifies if cohort-mean 12-m excess vs the index > 0 in all 4 cells AND the paired difference
vs E0 > 0 in >= 3 of 4 cells (E0 excluded); among qualifiers, highest average t (excess vs index) across the 4 cells.
Implementation: 'paired difference' = cohort mean (by the rule's entry month) of the per-event difference rule - E0 on
events where both have a mature 12-m outcome."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stats import RULES, fmt_t, load, pct, rule_stats, shr

OUT, FI, FU = sys.argv[1:4]
cells = {}
for mkt, fn, split in (("india", FI, "2022-01-01"), ("us", FU, "2019-01-01")):
    rows = load(fn, split)
    for per in ("train", "test"):
        ev = [r for r in rows if r["period"] == per]
        cells[f"{mkt}_{per}"] = {rule: rule_stats(ev, rule) for rule in RULES}
    cells[f"{mkt}_all"] = {rule: rule_stats(rows, rule) for rule in RULES}
C4 = ("india_train", "india_test", "us_train", "us_test")

sel = {}
for rule in RULES[1:]:
    ex = [cells[c][rule]["ex12"].get("cohort_mean") for c in C4]
    pdf = [cells[c][rule]["paired"].get("cohort_mean") for c in C4]
    ts = [cells[c][rule]["ex12"].get("t") for c in C4]
    q = all(x is not None and x > 0 for x in ex) and sum(1 for x in pdf if x is not None and x > 0) >= 3
    sel[rule] = {"ex12_all_pos": all(x is not None and x > 0 for x in ex),
                 "paired_pos_cells": sum(1 for x in pdf if x is not None and x > 0), "qualifies": q,
                 "avg_t": sum(ts) / 4 if all(t is not None for t in ts) else None}
qual = [r for r in sel if sel[r]["qualifies"]]
chosen = max(qual, key=lambda r: sel[r]["avg_t"]) if qual else None
json.dump({"cells": cells, "selection": sel, "chosen": chosen}, open(os.path.join(OUT, "stageA.json"), "w"), indent=1, default=str)

hdr = "| Rule | Cell | Events | Entered | Never | Cohort mean ex12 | t | 95% CI | Months | Median | Hit | Paired vs E0 (cohort) | Paired t | Paired (event mean) | 6-m cohort (t) | Median further DD | Median wait (days) |"
print(hdr); print("|" + "---|" * 17)
for rule in RULES:
    for c in C4 + ("india_all", "us_all"):
        s = cells[c][rule]; e = s["ex12"]; p = s["paired"]; six = s["ex6"]
        ci = e.get("ci"); ci = f"{pct(ci[0])} to {pct(ci[1])}" if ci else "n/a"
        prd = "-" if rule == "E0" else pct(p.get("cohort_mean"))
        prt = "-" if rule == "E0" else fmt_t(p.get("t"))
        pre = "-" if rule == "E0" else pct(s["paired_event_mean"])
        print(f"| {rule} | {c} | {s['events']} | {s['entered']} | {s['never_entered']} ({shr(s['never_share'])}) | "
              f"{pct(e.get('cohort_mean'))} | {fmt_t(e.get('t'))} | {ci} | {e.get('n_months')} | {pct(e.get('median_event'))} | "
              f"{shr(s['hit'])} | {prd} | {prt} | {pre} | {pct(six.get('cohort_mean'))} ({fmt_t(six.get('t'))}) | "
              f"{pct(s['maxdd_median'])} | {s['wait_median_days']} |")
print()
print("| Rule | ex12 > 0 in all 4 cells | Paired > 0 cells | Qualifies | Average t (4 cells) |")
print("|---|---|---|---|---|")
for r, v in sel.items():
    print(f"| {r} | {v['ex12_all_pos']} | {v['paired_pos_cells']}/4 | {v['qualifies']} | {fmt_t(v['avg_t'])} |")
print("\nCHOSEN:", chosen or "none (no timing rule found)")
