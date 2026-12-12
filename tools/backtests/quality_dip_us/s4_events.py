#!/usr/bin/env python3
"""Quality-dip US, step 4: build drawdown events, gates, classes and outcomes (prereg_v1 sections 2-5).
Mirrors quality_dip_india/s4_events.py; only the data plumbing differs.

Inputs (WORKDIR): walk.tsv (s2; rows marked 'usable'), facts/<CIK>.json (s2), prices/<TICKER>.json, prices/^GSPC.json
Output: WORKDIR/events_<thr>.csv (+ funnel_<thr>.json). Usage: python3 s4_events.py WORKDIR [threshold=0.30]

Rules as implemented (all from the prereg unless marked 'impl'):
  Trigger   close_t <= (1-thr) x max(close over the previous 252 trading days); first such day, then a 126-trading-day
            cooldown per stock (cooldown counts raw triggers, before the gates; impl). Needs 252 prior days.
  Period    event date 2012-01-01 .. 2025-06-30.  Entry = next trading day's close (split-adjusted).
  Known     a quarterly figure counts only if its SEC 'filed' date is strictly before the event date (s3: first-filed
            version of each period; derived quarters known when the later of their inputs was filed).
            Latest known quarter must end within 200 days of the event (impl: avoids stale data).
  Size      mcap = split-adjusted close x cover-page shares (dei EntityCommonStockSharesOutstanding, latest filed before
            the day, expressed on today's split basis) - so mcap is split-robust. If cover shares are missing or are
            outside 0.6-3x the latest weighted diluted shares (multi-class firms tag one class only; unit slips), the
            weighted diluted count is used (impl). Band $2bn-$1tn.
  Quality   12 consecutive known quarters: net income > 0 in >= 10 of 12 and TTM NI > 0; TTM revenue >= 1.3x TTM
            revenue 12 quarters earlier (needs 16 consecutive quarters).
  Classes   ttm_rev_yoy, ttm_eps_yoy (growth vs |prior TTM|), q_rev_yoy (latest quarter vs same quarter a year ago).
            Intact = all three > 0; Falling = ttm_eps_yoy <= -10% or q_rev_yoy < 0; else Middle.
  Cheap     P/E at entry (entry close / TTM diluted EPS, both on today's split basis) < median of the daily P/E over
            the 5 years before the event (days with TTM EPS <= 0 excluded; impl). Needs P/E history going back >= 3
            years, else cheap = NA.
  Market    S&P 500 (^GSPC) close on event date <= 0.9 x its 252-day high -> market_wide.
  Outcomes  ret6/ret12 = close on the last trading day <= entry + 182/365 days over entry close - 1 (gross, price
            return). bench = same for ^GSPC. ctrl12 = equal-weight mean ret12 of usable sample stocks with mcap 0.5-2x
            the event firm on the entry date (>= 5 needed). maxdd_after = min close/entry - 1 over the 12 months.
            next_q_intact = the intact test redone when the next quarter's result is known.
  Cost      1% round trip is deducted in s5 (analysis), not here."""
import bisect, collections, csv, datetime as dt, json, math, os, statistics as st, sys

W = sys.argv[1]
THR = float(sys.argv[2]) if len(sys.argv) > 2 else 0.30
E0, E1 = dt.date(2012, 1, 1), dt.date(2025, 6, 30)
LO, HI = 2.0, 1000.0   # $bn
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import s3_quarters as Q
fun = collections.Counter()


def load_px(sym):
    fn = os.path.join(W, "prices", sym + ".json")
    if not os.path.exists(fn): return None
    try:
        r = json.load(open(fn))["chart"]["result"][0]
        cl = r["indicators"]["quote"][0]["close"]
        sp = sorted((dt.date.fromtimestamp(int(k)), v["numerator"] / v["denominator"])
                    for k, v in (r.get("events", {}).get("splits") or {}).items())
    except Exception:
        return None
    d, c = [], []
    for t, x in zip(r["timestamp"], cl):
        if x is None or x <= 0: continue
        dd = dt.date.fromtimestamp(t)
        if d and dd <= d[-1]: continue
        d.append(dd); c.append(x)
    return {"d": d, "c": c, "sp": sp} if len(d) >= 300 else None


def split_factor(sp, after):
    f = 1.0
    for sd, ratio in sp:
        if sd > after: f *= ratio
    return f


def qkey(d): return d.year * 4 + (d.month - 1) // 3


def at_or_before(px, day):
    i = bisect.bisect_right(px["d"], day) - 1
    return i if i >= 0 else None


def load_quarters(cik, px):
    red = json.load(open(os.path.join(W, "facts", cik + ".json")))
    qd = Q.build(red, px["sp"])
    for q in qd.values(): q["rev_rs"], q["np_rs"] = q["rev"], q["np"]
    return qd, Q.cover_shares(red, px["sp"])


def fundamentals(qd, L):
    """Metrics with latest quarter index L (needs 8 consecutive quarters; quality needs 16)."""
    g = lambda k, f: (qd.get(k) or {}).get(f)
    out = {}
    rev = [g(L - i, "rev_rs") for i in range(16)]
    np_ = [g(L - i, "np_rs") for i in range(16)]
    eps = [g(L - i, "eps_a") for i in range(8)]
    if all(x is not None for x in rev[:8]) and sum(rev[4:8]) > 0:
        out["ttm_rev_yoy"] = sum(rev[:4]) / sum(rev[4:8]) - 1
    if all(x is not None for x in eps):
        p = sum(eps[4:8]); out["ttm_eps"] = sum(eps[:4])
        if p != 0: out["ttm_eps_yoy"] = (sum(eps[:4]) - p) / abs(p)
    if rev[0] is not None and rev[4] and rev[4] > 0:
        out["q_rev_yoy"] = rev[0] / rev[4] - 1
    if all(x is not None for x in np_[:12]) and all(x is not None for x in rev):
        out["quality"] = (sum(1 for x in np_[:12] if x > 0) >= 10 and sum(np_[:4]) > 0
                          and sum(rev[12:16]) > 0 and sum(rev[:4]) >= 1.3 * sum(rev[12:16]))
    return out


def classify(f):
    a, b, c = f.get("ttm_rev_yoy"), f.get("ttm_eps_yoy"), f.get("q_rev_yoy")
    if a is None or b is None or c is None: return None
    if a > 0 and b > 0 and c > 0: return "intact"
    if b <= -0.10 or c < 0: return "falling"
    return "middle"


def known_L(qd, day):
    ks = [k for k, q in qd.items() if q["ev"] < day]
    return max(ks) if ks else None


def ttm_eps_at(qd, day):
    L = known_L(qd, day)
    if L is None: return None
    e = [(qd.get(L - i) or {}).get("eps_a") for i in range(4)]
    return sum(e) if all(x is not None for x in e) else None


# ---------------- load universe
usable = [l.split("\t")[:2] for l in open(os.path.join(W, "walk.tsv")).read().splitlines() if l.endswith("\tusable")]
bm = load_px("^GSPC")
data, tick = {}, {}
for cik, tk in usable:
    px = load_px(tk)
    if not px: fun["drop_no_prices"] += 1; continue
    s = cik; tick[s] = tk
    qd, cov = load_quarters(cik, px)
    wsh = sorted((q["ev"], q["wsh"]) for q in qd.values() if q.get("wsh"))
    # daily TTM EPS known on each trading day (filings strictly before the day)
    evs = sorted((q["ev"], k) for k, q in qd.items()); ttm, p, L = [], 0, None
    for day in px["d"]:
        while p < len(evs) and evs[p][0] < day:
            L = evs[p][1] if L is None else max(L, evs[p][1]); p += 1
        e = [(qd.get(L - i) or {}).get("eps_a") for i in range(4)] if L is not None else [None]
        ttm.append(sum(e) if all(x is not None for x in e) else None)
    data[s] = {"px": px, "qd": qd, "cd": [x[0] for x in cov], "cs": [x[1] for x in cov],
               "wd": [x[0] for x in wsh], "ws": [x[1] for x in wsh], "ttm": ttm}
fun["usable_companies"] = len(usable); fun["loaded"] = len(data)


def shares_at(s, d):
    v = data[s]
    k = bisect.bisect_left(v["cd"], d) - 1; c = v["cs"][k] if k >= 0 else None      # known strictly before d
    j = bisect.bisect_left(v["wd"], d) - 1; w = v["ws"][j] if j >= 0 else None
    if c and (not w or 0.6 <= c / w <= 3): return c, "cover"
    if w: return w, "wsh"
    return None, None


def mcap(s, i):
    v = data[s]; d = v["px"]["d"][i]
    sh, _ = shares_at(s, d)
    return v["px"]["c"][i] * sh / 1e9 if sh else None


def ret(px, i0, days):
    j = at_or_before(px, px["d"][i0] + dt.timedelta(days=days))
    return px["c"][j] / px["c"][i0] - 1 if j is not None and j > i0 else None


def bench_ret(d0, days):
    i0 = at_or_before(bm, d0); j = at_or_before(bm, d0 + dt.timedelta(days=days))
    return bm["c"][j] / bm["c"][i0] - 1


# control universe: mcap on every date, by date
mc_by = {s: {} for s in data}
for s, v in data.items():
    for i, d in enumerate(v["px"]["d"]):
        if dt.date(2011, 12, 1) <= d <= dt.date(2025, 8, 1):
            m = mcap(s, i)
            if m: mc_by[s][d] = (m, i)


def control(sym, d, m):
    rs = []
    for s, by in mc_by.items():
        if s == sym or d not in by: continue
        mm, i = by[d]
        if 0.5 * m <= mm <= 2 * m:
            r = ret(data[s]["px"], i, 365)
            if r is not None: rs.append(r)
    return (sum(rs) / len(rs), len(rs)) if len(rs) >= 5 else (None, len(rs))


rows = []
for s, v in data.items():
    px, qd = v["px"], v["qd"]; c = px["c"]; d = px["d"]
    last_ev = -10 ** 9
    for t in range(252, len(c) - 1):
        hi = max(c[t - 252:t])
        if c[t] > (1 - THR) * hi: continue
        if t - last_ev < 126: continue
        last_ev = t
        ed = d[t]
        if not (E0 <= ed <= E1): continue
        fun["raw_events"] += 1
        m = mcap(s, t)
        if m is None or not (LO <= m <= HI): fun["drop_mcap_band"] += 1; continue
        L = known_L(qd, ed)
        if L is None or (ed - qd[L]["qe"]).days > 200: fun["drop_no_recent_result"] += 1; continue
        f = fundamentals(qd, L)
        if "quality" not in f: fun["drop_insufficient_history"] += 1; continue
        if not f["quality"]: fun["drop_quality_gate"] += 1; continue
        cls = classify(f)
        if cls is None: fun["drop_no_class"] += 1; continue
        fun["events"] += 1
        fun["mcap_shares_" + shares_at(s, ed)[1]] += 1
        te = t + 1; entry = c[te]
        # P/E at entry and 5-year median
        pe = entry / f["ttm_eps"] if f.get("ttm_eps") and f["ttm_eps"] > 0 else None
        pes, first = [], None
        for k in range(max(0, t - 1260), t):
            if d[k] < ed - dt.timedelta(days=5 * 365 + 2): continue
            e = v["ttm"][k]
            if e and e > 0:
                pes.append(c[k] / e); first = first or d[k]
        pe_med = st.median(pes) if pes and first and first <= ed - dt.timedelta(days=3 * 365) else None
        cheap = None if pe_med is None else (pe is not None and pe < pe_med)
        bi = at_or_before(bm, ed); bhi = max(bm["c"][max(0, bi - 252):bi])
        mw = bm["c"][bi] <= 0.9 * bhi
        r6, r12 = ret(px, te, 182), ret(px, te, 365)
        b6, b12 = bench_ret(d[te], 182), bench_ret(d[te], 365)
        ctl, nctl = control(s, d[te], mcap(s, te) or m)
        j12 = at_or_before(px, d[te] + dt.timedelta(days=365))
        mdd = min(c[te + 1:j12 + 1]) / entry - 1 if j12 and j12 > te else None
        nq = None
        if (L + 1) in qd and qd[L + 1]["ev"] <= d[te] + dt.timedelta(days=200):
            nc = classify(fundamentals(qd, L + 1)); nq = None if nc is None else (nc == "intact")
        rows.append(dict(symbol=tick[s], cik=s, event_date=ed, entry_date=d[te], entry_price=round(entry, 4),
                         drawdown=round(c[t] / hi - 1, 4), **{"class": cls}, cheap=cheap, market_wide=mw,
                         mcap_bn=round(m, 2), ttm_rev_yoy=round(f["ttm_rev_yoy"], 4), ttm_eps_yoy=round(f["ttm_eps_yoy"], 4),
                         q_rev_yoy=round(f["q_rev_yoy"], 4), pe=None if pe is None else round(pe, 2),
                         pe_median5y=None if pe_med is None else round(pe_med, 2),
                         ret6=r6, ret12=r12, bench6=b6, bench12=b12, ctrl12=ctl, n_ctrl=nctl,
                         maxdd_after=mdd, next_q_intact=nq))
cols = ["symbol", "cik", "event_date", "entry_date", "entry_price", "drawdown", "class", "cheap", "market_wide", "mcap_bn",
        "ttm_rev_yoy", "ttm_eps_yoy", "q_rev_yoy", "pe", "pe_median5y", "ret6", "ret12", "bench6", "bench12", "ctrl12",
        "n_ctrl", "maxdd_after", "next_q_intact"]
fn = os.path.join(W, f"events_{int(round(THR * 100))}.csv")
with open(fn, "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=cols); w.writeheader()
    for r in sorted(rows, key=lambda r: (r["event_date"], r["symbol"])):
        w.writerow({k: (round(x, 4) if isinstance(x, float) else ("" if x is None else x)) for k, x in r.items()})
fun["class_" + "x"] = 0
for r in rows: fun["class_" + r["class"]] += 1; fun["intact_cheap"] += (r["class"] == "intact" and r["cheap"] is True)
del fun["class_x"]
fun.update({"s3_" + k: v for k, v in Q.STATS.items()})
json.dump(fun, open(os.path.join(W, f"funnel_{int(round(THR * 100))}.json"), "w"), indent=1)
print(fn, dict(fun))
