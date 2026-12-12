#!/usr/bin/env python3
"""Quality-dip US, step 5 (same code as quality_dip_india/s5_analyze.py; only the period split and benchmark name differ): pre-registered analysis (prereg_v1 section 6). No tuning: thresholds come from the prereg.
Usage: python3 s5_analyze.py WORKDIR [threshold_pct=30]   -> prints tables, writes WORKDIR/analysis_<thr>.json

Conventions:
  cost       1% round trip deducted from every event return (event leg only; benchmark/control are not charged).
  excess     ex12 = ret12 - 1% - bench12 (S&P 500); exc12 = ret12 - 1% - ctrl12 (size-matched control). Same for 6m.
  cohorts    event month (event_date YYYY-MM). One-group stat = mean of monthly means, t = mean / (sd / sqrt(n_months)).
  two groups (H1, H3) = mean of group A's monthly means - mean of group B's monthly means; Welch t over months;
             bootstrap resamples each group's months independently.  Also reported: paired months (both groups present).
  bootstrap  5,000 draws, seed 20261212, 95% percentile CI.
  periods    train = events 2012-2018, test = events 2019-01-01 .. 2025-06-30. Verdict on test."""
import csv, json, math, os, random, statistics as st, sys
from collections import defaultdict

W = sys.argv[1]
THR = sys.argv[2] if len(sys.argv) > 2 else "30"
B = 5000
rows = list(csv.DictReader(open(os.path.join(W, f"events_{THR}.csv"))))
F = lambda x: float(x) if x not in ("", None) else None
for r in rows:
    for k in ("ret6", "ret12", "bench6", "bench12", "ctrl12", "maxdd_after"): r[k] = F(r[k])
    r["ex12"] = r["ret12"] - 0.01 - r["bench12"] if r["ret12"] is not None else None
    r["ex6"] = r["ret6"] - 0.01 - r["bench6"] if r["ret6"] is not None else None
    r["exc12"] = r["ret12"] - 0.01 - r["ctrl12"] if r["ret12"] is not None and r["ctrl12"] is not None else None
    r["period"] = "train" if r["event_date"] < "2019-01-01" else "test"
    r["month"] = r["event_date"][:7]
    r["ic"] = r["class"] == "intact" and r["cheap"] == "True"


def months(ev, f):
    g = defaultdict(list)
    for r in ev:
        if r[f] is not None: g[r["month"]].append(r[f])
    return {m: sum(v) / len(v) for m, v in g.items()}


def one(ev, f):
    vals = [r[f] for r in ev if r[f] is not None]
    mm = list(months(ev, f).values())
    out = {"n": len(vals), "n_months": len(mm)}
    if not vals: return out
    out.update(mean_event=st.mean(vals), median_event=st.median(vals))
    if len(mm) >= 2:
        m, sd = st.mean(mm), st.stdev(mm)
        rnd = random.Random(20261212)
        bs = sorted(st.mean(rnd.choices(mm, k=len(mm))) for _ in range(B))
        out.update(cohort_mean=m, t=m / (sd / math.sqrt(len(mm))) if sd > 0 else None,
                   ci=[bs[int(0.025 * B)], bs[int(0.975 * B) - 1]])
    return out


def two(a, b, f):
    ma, mb = months(a, f), months(b, f)
    A, Bv = list(ma.values()), list(mb.values())
    out = {"n_a": sum(r[f] is not None for r in a), "n_b": sum(r[f] is not None for r in b),
           "months_a": len(A), "months_b": len(Bv)}
    if len(A) < 2 or len(Bv) < 2: return out
    d = st.mean(A) - st.mean(Bv)
    se = math.sqrt(st.variance(A) / len(A) + st.variance(Bv) / len(Bv))
    rnd = random.Random(20261212)
    bs = sorted(st.mean(rnd.choices(A, k=len(A))) - st.mean(rnd.choices(Bv, k=len(Bv))) for _ in range(B))
    va = [r[f] for r in a if r[f] is not None]; vb = [r[f] for r in b if r[f] is not None]
    out.update(diff=d, t=d / se if se > 0 else None, ci=[bs[int(0.025 * B)], bs[int(0.975 * B) - 1]],
               mean_a_event=st.mean(va), mean_b_event=st.mean(vb), median_a_event=st.median(va), median_b_event=st.median(vb),
               diff_median_event=st.median(va) - st.median(vb))
    both = sorted(set(ma) & set(mb))
    if len(both) >= 3:
        pd = [ma[m] - mb[m] for m in both]
        sd = st.stdev(pd)
        out.update(paired_months=len(both), paired_diff=st.mean(pd),
                   paired_t=st.mean(pd) / (sd / math.sqrt(len(pd))) if sd > 0 else None)
    return out


res = {}
for per in ("train", "test"):
    ev = [r for r in rows if r["period"] == per]
    ic = [r for r in ev if r["ic"]]; fa = [r for r in ev if r["class"] == "falling"]
    it = [r for r in ev if r["class"] == "intact"]; mid = [r for r in ev if r["class"] == "middle"]
    inc = [r for r in it if r["cheap"] == "False"]
    mw = [r for r in ic if r["market_wide"] == "True"]; idio = [r for r in ic if r["market_wide"] == "False"]
    R = res[per] = {"counts": {"events": len(ev), "intact": len(it), "intact_cheap": len(ic), "intact_not_cheap": len(inc),
                               "intact_cheap_na": sum(r["cheap"] == "" for r in it), "middle": len(mid), "falling": len(fa),
                               "ic_market_wide": len(mw), "ic_idio": len(idio)}}
    for f in ("ex12", "exc12", "ex6"):
        R["H1_" + f] = two(ic, fa, f)
        R["H2_" + f] = one(ic, f)
        R["H3_" + f] = two(mw, idio, f)
        R["falling_" + f] = one(fa, f); R["intact_all_" + f] = one(it, f); R["middle_" + f] = one(mid, f)
        R["intact_not_cheap_" + f] = one(inc, f)
    R["H2_raw12_net"] = one([dict(r, x=r["ret12"] - 0.01) for r in ic], "x")
    for nm, g in (("ic", ic), ("falling", fa), ("intact", it), ("middle", mid)):
        dd = [r["maxdd_after"] for r in g if r["maxdd_after"] is not None]
        R["maxdd_" + nm] = {"median": st.median(dd) if dd else None, "mean": st.mean(dd) if dd else None,
                            "share_worse_than_-20pct": sum(x <= -0.2 for x in dd) / len(dd) if dd else None}
        nq = [r["next_q_intact"] for r in g if r["next_q_intact"] in ("True", "False")]
        R["next_intact_" + nm] = {"n": len(nq), "rate": sum(x == "True" for x in nq) / len(nq) if nq else None}


def sig(x): return x.get("t") is not None and (x["t"] >= 2 or (x.get("ci") and x["ci"][0] > 0))


def pos(x, k): return x.get(k) is not None and x[k] > 0


te, tr = res["test"], res["train"]
h1, h2 = te["H1_ex12"], te["H2_ex12"]
if te["counts"]["intact_cheap"] < 40: verdict = "Insufficient"
elif not pos(h1, "diff"): verdict = "Fails"
elif pos(h2, "cohort_mean") and sig(h1) and sig(h2) and pos(tr["H1_ex12"], "diff") and pos(tr["H2_ex12"], "cohort_mean"):
    verdict = "Works"
elif pos(h2, "cohort_mean"): verdict = "Weak"
else: verdict = "Weak/mixed (H1 > 0 but H2 <= 0)"
res["verdict_rule"] = verdict
json.dump(res, open(os.path.join(W, f"analysis_{THR}.json"), "w"), indent=1, default=str)


def fmt(x):
    if isinstance(x, float): return f"{x:+.3f}"
    if isinstance(x, list): return "[" + ", ".join(f"{v:+.3f}" for v in x) + "]"
    return str(x)


for per in ("train", "test"):
    print(f"=== {per} (threshold {THR}%) counts:", res[per]["counts"])
    for k, v in res[per].items():
        if k == "counts": continue
        print(" ", k, {a: fmt(b) for a, b in v.items()})
print("VERDICT (rule):", verdict)
