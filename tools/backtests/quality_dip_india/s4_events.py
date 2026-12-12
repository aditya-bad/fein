#!/usr/bin/env python3
"""Quality-dip India, step 4: build drawdown events, gates, classes and outcomes (prereg_v1 sections 2-5).

Inputs (WORKDIR): sample.txt, walk.tsv (s3; symbols marked 'usable'), results/<SYM>.json, prices/<SYM>.json, prices/^CRSLDX.json
Output: WORKDIR/events_<thr>.csv (+ funnel_<thr>.json). Usage: python3 s4_events.py WORKDIR [threshold=0.30]

Rules as implemented (all from the prereg unless marked 'impl'):
  Trigger   close_t <= (1-thr) x max(close over the previous 252 trading days); first such day, then a 126-trading-day
            cooldown per stock (cooldown counts raw triggers, before the gates; impl). Needs 252 prior days.
  Period    event date 2019-01-01 .. 2025-06-30.  Entry = next trading day's close (split-adjusted).
  Known     a quarterly result counts only if its filing date is strictly before the event date.
            Latest known quarter must end within 200 days of the event (impl: avoids stale data).
  Size      mcap at event = shares (paid-up capital / face value from the latest known filing, unless it is > 3x off the median of
            the last 3; lakh/rupee unit slips fixed) x UNADJUSTED close on the event date; band Rs 1,000-2,00,000 cr.
  Quality   12 consecutive known quarters: net profit > 0 in >= 10 of 12 and TTM NP > 0; TTM revenue >= 1.3x TTM
            revenue 12 quarters earlier (needs 16 consecutive quarters). Pledge gate NOT applied (no history).
  Classes   ttm_rev_yoy, ttm_eps_yoy (growth vs |prior TTM|), q_rev_yoy (latest quarter vs same quarter a year ago).
            Intact = all three > 0; Falling = ttm_eps_yoy <= -10% or q_rev_yoy < 0; else Middle.
  Cheap     P/E at entry (entry close / TTM EPS, both split-adjusted to today's share basis) < median of the daily
            P/E over the 5 years before the event (days with TTM EPS <= 0 excluded; impl). Needs P/E history going
            back >= 3 years, else cheap = NA.
  Market    Nifty 500 close on event date <= 0.9 x its 252-day high -> market_wide.
  Outcomes  ret6/ret12 = close on the last trading day <= entry + 182/365 days over entry close - 1 (gross, price
            return). bench = same for ^CRSLDX. ctrl12 = equal-weight mean ret12 of usable sample stocks with mcap 0.5-2x
            the event firm on the entry date (>= 5 needed; impl as in PEAD). maxdd_after = min close/entry - 1 over
            the 12 months. next_q_intact = the intact test redone when the next quarter's result is known.
  Cost      1% round trip is deducted in s5 (analysis), not here.
EPS sanity (impl): reported basic EPS is divided by Yahoo split/bonus ratios dated after the filing (Ind AS 33);
if it differs from net profit / shares by > 3x the implied value is used (counted in the funnel)."""
import bisect, collections, csv, datetime as dt, json, math, os, statistics as st, sys

W = sys.argv[1]
THR = float(sys.argv[2]) if len(sys.argv) > 2 else 0.30
E0, E1 = dt.date(2019, 1, 1), dt.date(2025, 6, 30)
LO, HI = 1000.0, 200000.0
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


def load_quarters(sym, px, cur_sh):
    j = json.load(open(os.path.join(W, "results", sym + ".json")))
    qs = []
    for q in j["quarters"]:
        qe = dt.date.fromisoformat(q["qe"]); ev = dt.datetime.strptime(q["event"], "%Y-%m-%d %H:%M:%S").date()
        if qe.month not in (3, 6, 9, 12) or (ev - qe).days > 150: continue   # PEAD D5: late re-filings dropped
        qs.append(dict(q, qe=qe, ev=ev))
    # unit sanity 1: detail rows (lakh) vs xbrl rows (rupee), via implied shares (PEAD s4 method)
    xs = [q["pdup"] / q["face"] for q in qs if q.get("src") == "xbrl" and q.get("pdup") and q.get("face")]
    ds = [q["pdup"] * q["unit"] / q["face"] for q in qs if q.get("src") == "detail" and q.get("pdup") and q.get("face")]
    adj = 1.0
    if xs and ds:
        r = st.median(ds) / st.median(xs)
        if not 0.3 < r < 3: adj = 10 ** -round(math.log10(r)); fun["unit_rescaled_detail"] += 1
    for q in qs:
        u = (q.get("unit") or 1.0) * (adj if q.get("src") == "detail" else 1.0)
        q["rev_rs"] = q["rev"] * u if q.get("rev") is not None else None
        q["np_rs"] = q["np"] * u if q.get("np") is not None else None
        q["sh"] = q["pdup"] * u / q["face"] if q.get("pdup") and q.get("face") else None
    # unit sanity 2: single-quarter revenue/NP off by >= ~300x vs the median of nearby quarters -> rescale (impl)
    for i, q in enumerate(qs):
        nb = [x["rev_rs"] for x in qs[max(0, i - 4):i] + qs[i + 1:i + 5] if x["rev_rs"] and x["rev_rs"] > 0]
        if q["rev_rs"] and q["rev_rs"] > 0 and len(nb) >= 3:
            k = round(math.log10(q["rev_rs"] / st.median(nb)))
            if abs(math.log10(q["rev_rs"] / st.median(nb))) > 2.5:
                q["rev_rs"] /= 10 ** k; q["np_rs"] = q["np_rs"] / 10 ** k if q["np_rs"] is not None else None
                fun["unit_rescaled_quarter"] += 1
    # shares: robust median of last 3 known values; unit slip vs current share count fixed by power of 10
    hist = []
    for q in qs:
        s = q["sh"] if q["sh"] and q["sh"] > 0 else None   # non-positive share count = bad filing -> missing
        if s and cur_sh:
            r = s / (cur_sh * split_factor(px["sp"], q["ev"]) ** -1)   # current count expressed at filing basis
            if r >= 30 or r <= 1 / 30: s = s / 10 ** round(math.log10(r)); fun["unit_rescaled_shares"] += 1
        if s: hist.append(s)
        # latest count, unless it is > 3x away from the median of the last 3 (10x XBRL typos); keeps bonus/split jumps
        q["sh_r"] = (s if s and 1 / 3 < s / st.median(hist[-3:]) < 3 else st.median(hist[-3:])) if hist else None
    for q in qs:
        f = split_factor(px["sp"], q["ev"])
        e = q["eps"] / f if q.get("eps") is not None else None   # today's share basis
        imp = q["np_rs"] / (q["sh_r"] * f) if q["np_rs"] is not None and q["sh_r"] else None
        if e is not None and imp is not None and abs(imp) > 1e-9 and (e == 0 or not 1 / 3 < e / imp < 3):
            e = imp; fun["eps_replaced_by_np_over_shares"] += 1
        elif e is None and imp is not None:
            e = imp; fun["eps_missing_used_np_over_shares"] += 1
        q["eps_a"] = e
    return {qkey(q["qe"]): q for q in qs}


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
usable = [l.split("\t")[1] for l in open(os.path.join(W, "walk.tsv")).read().splitlines() if l.endswith("\tusable")]
import sqlite3
cur = dict(sqlite3.connect(os.path.expanduser("~/fein-data/fein.sqlite"))
           .execute("select symbol,total_shares from pledges where total_shares>0").fetchall())
bm = load_px("^CRSLDX")
data = {}
for s in usable:
    px = load_px(s)
    if not px: fun["drop_no_prices"] += 1; continue
    qd = load_quarters(s, px, cur.get(s))
    filings = sorted((q["ev"], q["sh_r"]) for q in qd.values() if q["sh_r"])
    # daily TTM EPS known on each trading day (filings strictly before the day)
    evs = sorted((q["ev"], k) for k, q in qd.items()); ttm, p, L = [], 0, None
    for day in px["d"]:
        while p < len(evs) and evs[p][0] < day:
            L = evs[p][1] if L is None else max(L, evs[p][1]); p += 1
        e = [(qd.get(L - i) or {}).get("eps_a") for i in range(4)] if L is not None else [None]
        ttm.append(sum(e) if all(x is not None for x in e) else None)
    data[s] = {"px": px, "qd": qd, "fd": [f[0] for f in filings], "fs": [f[1] for f in filings], "ttm": ttm}
fun["usable_companies"] = len(usable); fun["loaded"] = len(data)


def mcap(s, i):
    v = data[s]; d = v["px"]["d"][i]
    k = bisect.bisect_left(v["fd"], d) - 1        # filings strictly before d
    if k < 0: return None
    return v["px"]["c"][i] * split_factor(v["px"]["sp"], d) * v["fs"][k] / 1e7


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
        if dt.date(2018, 12, 1) <= d <= dt.date(2025, 8, 1):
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
        rows.append(dict(symbol=s, event_date=ed, entry_date=d[te], entry_price=round(entry, 4),
                         drawdown=round(c[t] / hi - 1, 4), **{"class": cls}, cheap=cheap, market_wide=mw,
                         mcap_cr=round(m, 1), ttm_rev_yoy=round(f["ttm_rev_yoy"], 4), ttm_eps_yoy=round(f["ttm_eps_yoy"], 4),
                         q_rev_yoy=round(f["q_rev_yoy"], 4), pe=None if pe is None else round(pe, 2),
                         pe_median5y=None if pe_med is None else round(pe_med, 2),
                         ret6=r6, ret12=r12, bench6=b6, bench12=b12, ctrl12=ctl, n_ctrl=nctl,
                         maxdd_after=mdd, next_q_intact=nq))
cols = ["symbol", "event_date", "entry_date", "entry_price", "drawdown", "class", "cheap", "market_wide", "mcap_cr",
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
json.dump(fun, open(os.path.join(W, f"funnel_{int(round(THR * 100))}.json"), "w"), indent=1)
print(fn, dict(fun))
