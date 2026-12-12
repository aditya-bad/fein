#!/usr/bin/env python3
"""Independent re-check of the v3 headline numbers (shares no code with v3_traits.py / stats.py / s5).
Recomputes P/E-relative from the v1 event files, labels and ex12 from side_foresight_events.csv, terciles with pandas average
ranks, held-rate gap + pooled two-proportion z, ex12 cohort means (mean of event-month means) and Welch t across months.
Usage: python3 verify_v3.py EVENTS_INDIA EVENTS_US LABELS_CSV"""
import math, sys
import pandas as pd

ev_in, ev_us, lab_fn = sys.argv[1:4]
lab = pd.read_csv(lab_fn)
lab = lab[lab["A"].isin(["held", "flat", "broke"])]
for mkt, fn in (("india", ev_in), ("us", ev_us)):
    e = pd.read_csv(fn)
    e = e[e["class"] == "intact"][["symbol", "event_date", "pe", "pe_median5y"]]
    d = lab[lab["market"] == mkt].merge(e, on=["symbol", "event_date"], how="inner")
    d["pe_rel"] = d["pe"] / d["pe_median5y"]
    d = d.dropna(subset=["pe_rel"]).copy()
    n = len(d); ar = d["pe_rel"].rank(method="average")
    d["terc"] = ((3 * (ar - 0.5) / n).apply(math.floor) + 1).clip(upper=3)
    d["held"] = (d["A"] == "held").astype(int)
    top, bot = d[d["terc"] == 3], d[d["terc"] == 1]
    p1, p0 = top["held"].mean(), bot["held"].mean(); pp = (top["held"].sum() + bot["held"].sum()) / (len(top) + len(bot))
    z = (p1 - p0) / math.sqrt(pp * (1 - pp) * (1 / len(top) + 1 / len(bot)))
    mt = top.groupby(top["event_date"].str[:7])["ex12"].mean(); mb = bot.groupby(bot["event_date"].str[:7])["ex12"].mean()
    t = (mt.mean() - mb.mean()) / math.sqrt(mt.var(ddof=1) / len(mt) + mb.var(ddof=1) / len(mb))
    print(f"{mkt}: n {n}; top {top['held'].sum()}/{len(top)} bottom {bot['held'].sum()}/{len(bot)}; held gap {100 * (p1 - p0):+.1f} "
          f"z {z:+.2f}; ex12 cohort top {100 * mt.mean():+.1f} bottom {100 * mb.mean():+.1f} diff {100 * (mt.mean() - mb.mean()):+.1f} "
          f"Welch t {t:+.2f}; medians top {100 * top['ex12'].median():+.1f} bottom {100 * bot['ex12'].median():+.1f}")
