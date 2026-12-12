#!/usr/bin/env python3
"""Quality-dip SIDE check: foresight upper bound (HINDSIGHT - not a tradable strategy).
Definitions frozen in research_notes/Quality dip finder/side_foresight_upper_bound.md section 0 (commit d146a73).

For each v1 Intact event (30%): L = latest quarter known at the event (v1 known_L). Using the v1 quarter loaders (via entries.Market,
which pulls the v1 functions out of s4_events.py with ast):
  A  g_fwd = (TTM EPS over L+1..L+4 - TTM EPS over L-3..L) / |TTM EPS over L-3..L|; held >= +10%, broke <= -10%, else flat.
  B  pace = g_fwd - ttm_eps_yoy at the event; kept >= -10 pts, else slowed.
  C  g_rev = TTM revenue L+1..L+4 / TTM revenue L-3..L - 1; >= +5% vs < +5%.
Outcome = v1 ex12 = ret12 - 1% - bench12 from the v1 events file. Stats = v1 s5 one/two (cohort = event month).
Usage: python3 foresight.py WORK_INDIA WORK_US EVENTS_INDIA EVENTS_US OUT_CSV OUT_JSON"""
import csv, datetime as dt, json, os, statistics as st, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from entries import Market
from stats import one, two, pct, shr, fmt_t

F = lambda x: float(x) if x not in ("", None) else None
SPLIT = {"india": "2022-01-01", "us": "2019-01-01"}


def ttm(qd, L, field, start):
    v = [(qd.get(L + start - i) or {}).get(field) for i in range(4)]   # quarters start, start-1, ..., start-3 (offset from L)
    return sum(v) if all(x is not None for x in v) else None


def measures(mk, row):
    co = mk.company(row)
    if co is None: return {"note": "no_prices"}
    px, qd = co
    f = mk.f; ed = dt.date.fromisoformat(row["event_date"])
    L = f["known_L"](qd, ed)
    out = {"L_qe": str(qd[L]["qe"]), "note": ""}
    fu = f["fundamentals"](qd, L)
    out["eps_yoy_event"] = fu.get("ttm_eps_yoy")
    out["eps_yoy_matches_v1"] = (fu.get("ttm_eps_yoy") is not None and abs(fu["ttm_eps_yoy"] - float(row["ttm_eps_yoy"])) < 1e-3)
    e0, e1 = ttm(qd, L, "eps_a", 0), ttm(qd, L, "eps_a", 4)
    r0, r1 = ttm(qd, L, "rev_rs", 0), ttm(qd, L, "rev_rs", 4)
    out.update(ttm_eps0=e0, ttm_eps_fwd=e1, ttm_rev0=r0, ttm_rev_fwd=r1)
    if e0 is not None and e1 is not None and e0 != 0:
        g = (e1 - e0) / abs(e0); out["g_fwd"] = g
        out["A"] = "held" if g >= 0.10 else ("broke" if g <= -0.10 else "flat")
        if out["eps_yoy_event"] is not None:
            out["pace"] = g - out["eps_yoy_event"]; out["B"] = "kept" if out["pace"] >= -0.10 else "slowed"
    else:
        out["note"] = "no_4_forward_eps_quarters"
    if r0 is not None and r1 is not None and r0 > 0:
        out["g_rev"] = r1 / r0 - 1; out["C"] = "rev_ge5" if out["g_rev"] >= 0.05 else "rev_lt5"
    return out


def main(wi, wu, fi, fu, out_csv, out_json):
    allrows = []
    for mkt, W, fn in (("india", wi, fi), ("us", wu, fu)):
        mk = Market(mkt, W)
        for r in csv.DictReader(open(fn)):
            if r["class"] != "intact": continue
            m = measures(mk, r)
            ret12, b12 = F(r["ret12"]), F(r["bench12"])
            allrows.append(dict(market=mkt, symbol=r["symbol"], event_date=r["event_date"], entry_date=r["entry_date"],
                                cheap=r["cheap"], period="train" if r["event_date"] < SPLIT[mkt] else "test",
                                month=r["event_date"][:7], ex12=None if ret12 is None else ret12 - 0.01 - b12,
                                ttm_eps_yoy_v1=F(r["ttm_eps_yoy"]), **m))
    cols = ["market", "symbol", "event_date", "entry_date", "period", "cheap", "ex12", "L_qe", "ttm_eps0", "ttm_eps_fwd", "g_fwd",
            "A", "ttm_eps_yoy_v1", "eps_yoy_event", "eps_yoy_matches_v1", "pace", "B", "ttm_rev0", "ttm_rev_fwd", "g_rev", "C", "note"]
    with open(out_csv, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols, extrasaction="ignore"); w.writeheader()
        for x in allrows: w.writerow({k: (round(v, 6) if isinstance(v, float) else ("" if v is None else v)) for k, v in
                                      ((k, x.get(k)) for k in cols)})
    res = {}
    groups = {"A": ("held", "flat", "broke"), "B": ("kept", "slowed"), "C": ("rev_ge5", "rev_lt5")}
    diffs = {"A": ("held", "broke"), "B": ("kept", "slowed"), "C": ("rev_ge5", "rev_lt5")}
    for mkt in ("india", "us"):
        for per in ("train", "test", "all"):
            cell = [r for r in allrows if r["market"] == mkt and (per == "all" or r["period"] == per) and r["ex12"] is not None]
            c = res[f"{mkt}_{per}"] = {"intact_events": len(cell), "base": one(cell, "ex12")}
            for meas, gs in groups.items():
                have = [r for r in cell if r.get(meas)]
                c[meas] = {"computable": len(have), "excluded": len(cell) - len(have)}
                for g in gs:
                    ev = [r for r in have if r[meas] == g]
                    s = one(ev, "ex12"); s["share"] = len(ev) / len(have) if have else None
                    s["hit"] = sum(r["ex12"] > 0 for r in ev) / len(ev) if ev else None
                    c[meas][g] = s
                a, b = diffs[meas]
                c[meas]["diff"] = two([r for r in have if r[meas] == a], [r for r in have if r[meas] == b], "ex12")
    probs = {"eps_yoy_mismatch_vs_v1": sum(1 for r in allrows if r.get("eps_yoy_matches_v1") is False),
             "no_prices": sum(1 for r in allrows if r.get("note") == "no_prices")}
    json.dump({"cells": res, "problems": probs}, open(out_json, "w"), indent=1, default=str)
    print("problems", probs)
    for meas, gs in groups.items():
        print(f"\n## Measure {meas}")
        print("| Cell | Intact | Excl. | Group | n | Share | Cohort mean ex12 | t | Months | Median | Hit |")
        print("|---|---|---|---|---|---|---|---|---|---|---|")
        for k, c in res.items():
            for g in gs:
                s = c[meas][g]
                print(f"| {k} | {c['intact_events']} | {c[meas]['excluded']} | {g} | {s['n']} | {shr(s['share'])} | "
                      f"{pct(s.get('cohort_mean'))} | {fmt_t(s.get('t'))} | {s['n_months']} | {pct(s.get('median_event'))} | {shr(s['hit'])} |")
        a, b = diffs[meas]
        print(f"\n| Cell | {a} − {b} (cohort) | Welch t | 95% CI | Event-mean diff | Median diff |")
        print("|---|---|---|---|---|---|")
        for k, c in res.items():
            d = c[meas]["diff"]; ci = d.get("ci")
            print(f"| {k} | {pct(d.get('diff'))} | {fmt_t(d.get('t'))} | "
                  f"{(pct(ci[0]) + ' to ' + pct(ci[1])) if ci else 'n/a'} | "
                  f"{pct(d['mean_a_event'] - d['mean_b_event']) if 'mean_a_event' in d else 'n/a'} | {pct(d.get('diff_median_event'))} |")
    print("\n## Base (all intact, ex12)")
    for k, c in res.items():
        b = c["base"]; print(k, c["intact_events"], pct(b.get("cohort_mean")), fmt_t(b.get("t")), b["n_months"])


if __name__ == "__main__":
    main(*sys.argv[1:7])
