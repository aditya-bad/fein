#!/usr/bin/env python3
"""MF-selling test - analysis exactly as mf_selling_prereg.md (+ Amendments 1-2). Written 07-Dec-2026 before the bulk SHP data existed.

    FEIN_DATA=~/fein-data python3 -I research_notes/Backtests/mf_selling_outputs/analyse.py [--shp FILE] [--counts-only]

--counts-only prints event/control counts and coverage and computes NO returns (safe to run before the verdict step).
Without it: writes results.json + results.md in this folder.
Inputs: $FEIN_DATA/shp_run.csv (shp.py run), $FEIN_DATA/prices/<SYM>.NS.json and IDX_CRSLDX.json (prices.py),
universe.csv / industry_map.csv (india_pead_live)."""
import csv, json, os, sys, time, datetime as dt
from collections import defaultdict
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
D = os.environ.get("FEIN_DATA", os.path.expanduser("~/fein-data"))
PR = os.path.join(D, "prices")
LIVE = os.path.join(HERE, "..", "india_pead_live")
SEED, NBOOT = 20261207, 10000
H6, H12 = 126, 252
Q_FIRST, Q_LAST = "2018-06-30", "2025-12-31"
HALF_SPLIT = "2022-01-01"            # Amendment 2.1: halves by Q
BAND = (1000.0, 20000.0)             # Rs cr
QEND = {"03-31", "06-30", "09-30", "12-31"}


def prevq(q):
    y, m = int(q[:4]), int(q[5:7])
    return {3: f"{y-1}-12-31", 6: f"{y}-03-31", 9: f"{y}-06-30", 12: f"{y}-09-30"}[m]


def bdate(s):
    for f in ("%d-%b-%Y %H:%M:%S", "%d-%b-%Y"):
        try:
            return dt.datetime.strptime(s.strip(), f).date()
        except (ValueError, AttributeError):
            pass
    return None


# ---------- prices
_pc = {}


def series(t):
    if t in _pc:
        return _pc[t]
    fn = os.path.join(PR, t.replace("^", "IDX_") + ".json")
    out = None
    if os.path.exists(fn):
        try:
            r = json.load(open(fn))["chart"]["result"][0]
            ts, cl = r["timestamp"], r["indicators"]["quote"][0]["close"]
            d = [dt.datetime.fromtimestamp(x + 19800, dt.timezone.utc).date() for x in ts]   # IST date
            pts = [(a, b) for a, b in zip(d, cl) if b]
            spl = sorted((dt.datetime.fromtimestamp(v["date"] + 19800, dt.timezone.utc).date(), v["numerator"] / v["denominator"])
                         for v in ((r.get("events") or {}).get("splits") or {}).values())
            out = {"d": [p[0] for p in pts], "c": np.array([p[1] for p in pts], float), "splits": spl}
        except (KeyError, IndexError, TypeError, ValueError):
            out = None
    _pc[t] = out
    return out


def idx_on_or_before(s, day):
    import bisect
    i = bisect.bisect_right(s["d"], day) - 1
    return i if i >= 0 else None


def idx_after(s, day):
    import bisect
    i = bisect.bisect_right(s["d"], day)
    return i if i < len(s["d"]) else None


def raw_close(s, qday):
    i = idx_on_or_before(s, qday)
    if i is None or (qday - s["d"][i]).days > 10:
        return None
    f = 1.0
    for sd, r in s["splits"]:
        if sd > qday:
            f *= r
    return s["c"][i] * f


# ---------- SHP panel
def load_shp(fn):
    best = {}
    for r in csv.DictReader(open(fn)):
        q = r["quarter"]
        if q[5:] not in QEND or r["ok"] != "1":
            continue
        b = bdate(r["broadcast"] or "")
        if b is None:
            continue
        k = (r["sym"], q)
        if k not in best or b < best[k]["b"]:        # Amendment 2.2: earliest broadcast
            best[k] = {"b": b, "m": float(r["mf_pct"]), "tot": float(r["total_shares"])}
    return best


def build(shp):
    sector = {r["symbol"]: r["sector"] for r in csv.DictReader(open(os.path.join(LIVE, "industry_map.csv")))}
    rows, miss_price = [], set()
    for (sym, q), v in sorted(shp.items()):
        if not (Q_FIRST <= q <= Q_LAST):
            continue
        p = shp.get((sym, prevq(q)))
        if p is None:
            continue
        s = series(sym + ".NS")
        if s is None:
            miss_price.add(sym)
            continue
        rc = raw_close(s, dt.date.fromisoformat(q))
        if rc is None:
            continue
        mcap = v["tot"] * rc / 1e7
        d = v["m"] - p["m"]
        rows.append({"sym": sym, "q": q, "E": v["b"], "m_prev": p["m"], "d": d, "mcap": mcap,
                     "sector": sector.get(sym, "?"), "inband": BAND[0] <= mcap <= BAND[1]})
    return rows, miss_price


def excess(sym, E, h):
    """Return (excess, mom) or None. Amendment 1 / 2.3 / 2.6."""
    s, ix = series(sym + ".NS"), series("^CRSLDX")
    i0 = idx_after(s, E)
    j0 = idx_after(ix, E)
    if i0 is None or j0 is None or s["d"][i0] != ix["d"][j0]:
        # align on the index calendar
        if j0 is None:
            return None
        i0 = idx_on_or_before(s, ix["d"][j0])
        if i0 is None:
            return None
    if j0 + h >= len(ix["d"]):
        return None                                  # Amendment 1: incomplete window
    end_day = ix["d"][j0 + h]
    i1 = idx_on_or_before(s, end_day)
    delisted = s["d"][-1] < ix["d"][-1] - dt.timedelta(days=10)
    if i1 is None or (s["d"][i1] < end_day - dt.timedelta(days=10) and not delisted):
        return None
    r_s = s["c"][i1] / s["c"][i0] - 1
    r_i = ix["c"][j0 + h] / ix["c"][j0] - 1
    # momentum: own excess over 126 trading days ending at E (before E+1)
    jm = j0 - 1 - H6
    mom = None
    if jm >= 0:
        im0, im1 = idx_on_or_before(s, ix["d"][jm]), idx_on_or_before(s, ix["d"][j0 - 1])
        if im0 is not None and im1 is not None and im1 > im0:
            mom = (s["c"][im1] / s["c"][im0] - 1) - (ix["c"][j0 - 1] / ix["c"][jm] - 1)
    return r_s - r_i, mom


def estimate(ev, ct):
    """Amendment 2.4: event-weighted same-quarter differences. ev/ct: lists of (q, x)."""
    E, C = defaultdict(list), defaultdict(list)
    for q, x in ev:
        E[q].append(x)
    for q, x in ct:
        C[q].append(x)
    num = den = 0.0
    for q in E:
        if C.get(q):
            n = len(E[q]); num += n * (np.mean(E[q]) - np.mean(C[q])); den += n
    return num / den if den else None, int(den)


def boot(ev, ct, rng):
    """ev/ct: lists of (sym, q, x). Company-cluster bootstrap."""
    by = defaultdict(lambda: ([], []))
    for s, q, x in ev:
        by[s][0].append((q, x))
    for s, q, x in ct:
        by[s][1].append((q, x))
    syms = list(by)
    out = []
    for _ in range(NBOOT):
        pick = rng.choice(len(syms), len(syms), replace=True)
        e, c = [], []
        for k in pick:
            e += by[syms[k]][0]; c += by[syms[k]][1]
        v, _n = estimate(e, c)
        if v is not None:
            out.append(v)
    return (float(np.percentile(out, 2.5)), float(np.percentile(out, 97.5))) if out else (None, None)


def arm(rows, sel, h, rng=None, do_boot=False):
    ev, ct = [], []
    for r in rows:
        if not r["inband"] or r["m_prev"] < 3.0:
            continue
        is_ev, is_ct = sel(r), abs(r["d"]) < 0.5
        if not (is_ev or is_ct):
            continue
        x = excess(r["sym"], r["E"], h)
        if x is None:
            continue
        (ev if is_ev else ct).append((r["sym"], r["q"], x[0], x[1]))
    est, n = estimate([(q, x) for _, q, x, _ in ev], [(q, x) for _, q, x, _ in ct])
    res = {"est": est, "n_events": n, "n_ev_rows": len(ev), "n_ct_rows": len(ct),
           "n_companies_ev": len({s for s, *_ in ev})}
    for name, lo, hi in (("half1", "0000", HALF_SPLIT), ("half2", HALF_SPLIT, "9999")):
        res[name] = estimate([(q, x) for _, q, x, _ in ev if lo <= q < hi], [(q, x) for _, q, x, _ in ct if lo <= q < hi])[0]
    if do_boot:
        res["ci"] = boot([(s, q, x) for s, q, x, _ in ev], [(s, q, x) for s, q, x, _ in ct], rng)
    # momentum terciles (Amendment 2.5)
    pool = [m for *_, m in ev + ct if m is not None]
    if len(pool) >= 30 and est is not None:
        cuts = np.percentile(pool, [100 / 3, 200 / 3])
        tw = tn = 0.0; per = []
        for t in range(3):
            def inb(m, t=t):
                return m is not None and (m < cuts[0] if t == 0 else (m >= cuts[1] if t == 2 else cuts[0] <= m < cuts[1]))
            v, n = estimate([(q, x) for _, q, x, m in ev if inb(m)], [(q, x) for _, q, x, m in ct if inb(m)])
            per.append(v)
            if v is not None:
                tw += n * v; tn += n
        within = tw / tn if tn else None
        res["momentum"] = {"tercile_diffs": per, "within": within,
                           "gone": within is None or np.sign(within) != np.sign(est) or abs(within) < 0.5 * abs(est)}
    return res


def main():
    a = sys.argv
    shp_fn = a[a.index("--shp") + 1] if "--shp" in a else os.path.join(D, "shp_run.csv")
    shp = load_shp(shp_fn)
    rows, miss = build(shp)
    inb = [r for r in rows if r["inband"] and r["m_prev"] >= 3.0]
    cnt = {"company_quarters_with_d": len(rows), "companies": len({r["sym"] for r in rows}), "no_price": len(miss),
           "in_band_mprev3": len(inb),
           "sell_events_d<=-2": sum(r["d"] <= -2.0 for r in inb), "buy_events_d>=2": sum(r["d"] >= 2.0 for r in inb),
           "controls_|d|<0.5": sum(abs(r["d"]) < 0.5 for r in inb)}
    print(json.dumps(cnt, indent=1))
    if "--counts-only" in a:
        return
    rng = np.random.default_rng(SEED)
    out = {"counts": cnt, "run": time.strftime("%Y-%m-%d %H:%M"), "shp_file": shp_fn}
    sell = lambda r: r["d"] <= -2.0
    out["primary_sell_12m"] = arm(rows, sell, H12, rng, True)
    out["primary_sell_6m"] = arm(rows, sell, H6, rng, True)
    rep = {}
    rep["buy_12m"] = arm(rows, lambda r: r["d"] >= 2.0, H12)
    rep["buy_6m"] = arm(rows, lambda r: r["d"] >= 2.0, H6)
    rep["sell_-1.5_12m"] = arm(rows, lambda r: r["d"] <= -1.5, H12)
    rep["sell_-3.0_12m"] = arm(rows, lambda r: r["d"] <= -3.0, H12)
    rep["sell_mprev5_12m"] = arm([r for r in rows if r["m_prev"] >= 5.0], sell, H12)
    mc = sorted(r["mcap"] for r in rows if r["inband"])
    c1, c2 = np.percentile(mc, [100 / 3, 200 / 3]) if mc else (0, 0)
    for nm, f in (("small", lambda r: r["mcap"] < c1), ("mid", lambda r: c1 <= r["mcap"] < c2), ("large", lambda r: r["mcap"] >= c2)):
        rep[f"sell_size_{nm}_12m"] = arm([r for r in rows if f(r)], sell, H12)
    for sec in sorted({r["sector"] for r in rows}):
        rep[f"sell_sector_{sec}_12m"] = arm([r for r in rows if r["sector"] == sec], sell, H12)
    out["reported"] = rep
    p12, p6 = out["primary_sell_12m"], out["primary_sell_6m"]

    def verdict():
        e, (lo, hi) = p12["est"], p12.get("ci", (None, None))
        if e is None or lo is None:
            return "NOT ADOPTED (no estimate)"
        mom_gone = p12.get("momentum", {}).get("gone", True)
        if e <= -0.05 and hi < 0 and (p6["est"] or 0) < 0 and (p12["half1"] or 0) < 0 and (p12["half2"] or 0) < 0:
            return "NOT ADOPTED - label 'momentum, not flows'" if mom_gone else "ADOPTED: selling -> further falls (stage-3 caution flag)"
        if e >= 0.05 and lo > 0 and (p6["est"] or 0) > 0 and (p12["half1"] or 0) > 0 and (p12["half2"] or 0) > 0:
            return "NOT ADOPTED - label 'momentum, not flows'" if mom_gone else "ADOPTED: selling -> rebound (stage-3 opportunity flag)"
        return "NOT ADOPTED"
    out["verdict"] = verdict()
    json.dump(out, open(os.path.join(HERE, "results.json"), "w"), indent=1, default=str)
    print(out["verdict"])


if __name__ == "__main__":
    main()
