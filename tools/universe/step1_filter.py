#!/usr/bin/env python3
"""Step 1 universe filter (roadmap stages 1-2: universe -> hard filters; feeds stage 4 deep dives).

Runs the 1,547-company PEAD live universe through FEIN's already-tested warning-sign rules and the quality gate,
and writes a READING LIST for later study (not buy advice). Every company gets a funnel step and a reason code.

    python3 tools/universe/step1_filter.py [--asof 2026-12-12] [--px-fresh DIR] [--out-dir research_notes/Universe]
    python3 tools/universe/step1_filter.py --selftest

Inputs (all local; no network):
  research_notes/Backtests/india_pead_live/universe.csv        1,547 symbols (PEAD v2 universe; mcap touched Rs 400-60,000 cr 2021-26)
  research_notes/Backtests/india_pead_live/industry_map.csv     NSE/BSE 4-level industry (24-Nov-2026)
  research_notes/Backtests/india_pead_live/eps_history.csv      reported EPS per quarter, C/S basis, filing timestamp (to Q2 FY27)
  research_notes/Backtests/india_pead_live/sue_cutpoints.json   fixed SUE quintile cuts (2022-26 backtest), cross-check only
  --v2 DIR/results/<SYM>.json   PEAD v2 per-symbol NSE quarterly cache: eps, rev, np, pdup, face, unit per (qe|basis)
  $FEIN_DATA/fein.sqlite        pledges (NSE snapshot), solvency (screener weekly), alerts, symbols
  $FEIN_DATA/prices/<SYM>.NS.json   Yahoo daily (2017 -> snapshot); --px-fresh DIR/<SYM>.json (range=1mo) appended on top
  research_notes/Universe/india_dead_companies_2026-11-22.csv   IBBI CIRP public announcements (name-matched)

Funnel (first failing step = reason code; all failing checks are listed in `all_reasons`):
  EX_NO_PRICE     no usable price / share count -> market cap unknown
  EX_MCAP_LT1000  market cap < Rs 1,000 cr (shares from the NSE pledge snapshot x latest close)
  EX_PLEDGE50     promoter pledge > 50% of promoter holding OR of total equity (L6 bases; decision:adopt-disqualifiers-v3, L28)
  EX_GOV_EVENT    detector alert rating_not_cooperating (H3), insolvency_new or default_delay (hard at entry, disqualifiers v2/v3)
  EX_CIRP_RECENT  IBBI CIRP public announcement in the last 3 years (judgment rule, NOT a tested one; admission != death, L25)
  EX_QG_NODATA    fewer than 16 consecutive quarters with revenue and net profit on one basis (C preferred, else S)
  EX_QG_STALE     latest quarter on file ends before 2026-06-30
  EX_QG_PROFIT    net profit > 0 in fewer than 10 of the last 12 quarters        (prereg_v1 s.2 quality gate)
  EX_QG_TTM       TTM net profit <= 0                                              (prereg_v1 s.2)
  EX_QG_REV       TTM revenue < 1.3x TTM revenue 12 quarters earlier               (prereg_v1 s.2)
Flags (kept, marked):
  PLEDGE25   pledge > 25% and <= 50% (either basis) -> card v1.3 starter size only (L39, decision:adopt-disqualifiers-v3)
  ICR<1.5    screener interest cover < 1.5x (solvency S2) -> starter size only (L27, L39)
  S1 / S5    negative net worth / >= 2 of S1,S2,S4 (India S5) -> balance-sheet QUESTION (solvency_flags_india.md verdicts)
  WAIT       a results filing whose entry day is inside the last 63 trading days had SUE in the bottom two quintiles (L19)
  CHEAP_VS_OWN  trailing P/E / own 5-y median P/E <= 0.73 (India v3 bottom-tercile cut): warning, needs a written reason (v3)
  AUDITOR    auditor resignation alert (H2 needs a reading: exit over disagreement is hard, a routine rotation is not)
  CIRP_OLD   IBBI CIRP announcement older than 3 years (history question only)
  LENDER     bank/NBFC/insurer (solvency status financial_alm): quality gate is crude here; use lender rules (L41, L69)
Informational only (never a filter, user decision): std-dev channel z, 2000 daily bars, linear and log (tools/bench/sd_channel.py).

SUE (india_pead live_tracker.sue_for): (EPS_q - EPS_q-4) / sd(<= 8 prior seasonal changes, >= 4), consolidated if its
history suffices else standalone, EPS de-split by Yahoo splits after the filing date. Quintile = within the fiscal quarter
across this universe (backtest definition; the Q2 FY27 season closed 19-Nov); fixed backtest cut points as a cross-check.
Research, not SEBI-registered advice.  Author: Claude (cloud subagent), 12-Dec-2026.
"""
import argparse, bisect, csv, datetime as dt, json, math, os, sqlite3, statistics as st, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
LIVE = os.path.join(ROOT, "research_notes", "Backtests", "india_pead_live")
FEIN = os.environ.get("FEIN_DATA") or os.path.expanduser("~/fein-data")
sys.path.insert(0, os.path.join(ROOT, "tools", "bench"))

MCAP_MIN = 1000.0
PLEDGE_HARD, PLEDGE_FLAG = 50.0, 25.0
ICR_FLAG = 1.5
CHEAP_CUT = 0.73          # India v3 bottom tercile of P/E / own 5-y median (results_v3_stage_india.md, T8 0.02-0.73)
WAIT_DAYS = 63            # L19 avoid window, trading days
CH_LEN = 2000
CIRP_YEARS = 3


# ---------------------------------------------------------------- helpers
def rcsv(fn, **kw):
    return list(csv.DictReader(open(fn, encoding="utf-8", errors="replace"), **kw))


def qkey(d): return d.year * 4 + (d.month - 1) // 3


def qdate(k):
    y, q = divmod(k, 4)
    m = 3 * q + 3
    return dt.date(y, m, 31 if m in (3, 12) else 30)


def load_px(sym, base_dir, fresh_dir):
    """Split-adjusted daily closes: base file (2017 -> snapshot) + fresh 1-month file on top. Returns (dates, closes, splits)."""
    def parse(fn):
        try:
            r = json.load(open(fn))["chart"]["result"][0]
            off = r["meta"].get("gmtoffset", 19800)
            sp = [(dt.datetime.fromtimestamp(int(k) + off, dt.timezone.utc).date(), v["numerator"] / v["denominator"])
                  for k, v in (r.get("events", {}).get("splits") or {}).items()]
            out = {}
            for t, c in zip(r["timestamp"], r["indicators"]["quote"][0]["close"]):
                if c and c > 0: out[dt.datetime.fromtimestamp(t + off, dt.timezone.utc).date()] = c
            return out, sp
        except Exception:
            return None, []
    b, sp = parse(os.path.join(base_dir, sym + ".NS.json"))
    f, sp2 = parse(os.path.join(fresh_dir, sym + ".json")) if fresh_dir else (None, [])
    if not b and not f: return None
    b = b or {}
    if f:
        common = sorted(set(b) & set(f))
        if common:   # re-base old history if a split/bonus happened after the base snapshot
            r = st.median(f[d] / b[d] for d in common[-5:])
            if abs(r - 1) > 0.02: b = {d: c * r for d, c in b.items()}
        b.update(f)
    spd = {}
    for d, x in sp + sp2: spd[d] = x
    d = sorted(b)
    return d, [b[x] for x in d], sorted(spd.items())


def split_factor(sp, after):
    f = 1.0
    for sd, ratio in sp:
        if sd > after: f *= ratio
    return f


def screener_mcap(sym):
    """Market cap (Rs cr) from the cached screener page of the weekly solvency screen; used only to break ties."""
    fn = os.path.join(FEIN, "solvency", "cache", sym, "page.html")
    if not os.path.exists(fn): return None
    import re
    m = re.search(r'<span class="name">\s*Market Cap\s*</span>.*?<span class="number">([^<]*)</span>', open(fn, errors="replace").read(), re.S)
    try: return float(m.group(1).replace(",", "")) if m else None
    except ValueError: return None


def filing_shares(v2dir, sym):
    """(shares, filing date) from the latest quarter with paid-up capital and face value in the v2 cache."""
    fn = os.path.join(v2dir, "results", sym + ".json")
    if not os.path.exists(fn): return None
    q = json.load(open(fn)).get("q") or {}
    for k in sorted(q, reverse=True):
        r = q[k]
        if r.get("pdup") and r.get("face") and r.get("event"):
            return r["pdup"] * (r.get("unit") or 1.0) / r["face"], dt.date.fromisoformat(r["event"][:10])
    return None


# ---------------------------------------------------------------- quality gate
def quarters(v2dir, sym):
    fn = os.path.join(v2dir, "results", sym + ".json")
    if not os.path.exists(fn): return None
    j = json.load(open(fn))
    out = {"C": {}, "S": {}}
    for k, r in (j.get("q") or {}).items():
        qe, b = k.split("|")
        if b not in out: continue
        u = r.get("unit") or 1.0
        rev = r["rev"] * u if r.get("rev") is not None else None
        np_ = r["np"] * u if r.get("np") is not None else None
        out[b][qkey(dt.date.fromisoformat(qe))] = {"rev": rev, "np": np_, "eps": r.get("eps"), "src": r.get("src")}
    rfn = os.path.join(os.path.dirname(v2dir.rstrip("/")) if v2dir.rstrip("/").endswith("results") else v2dir,
                       "nse_repair", sym + ".json")
    if os.path.exists(rfn):          # holes filled by step1_repair.py (later re-filing of the same quarter, or FY-9M / H-Q)
        for k, r in (json.load(open(rfn)).get("q") or {}).items():
            qe, b = k.split("|")
            kk = qkey(dt.date.fromisoformat(qe))
            if b in out and (kk not in out[b] or out[b][kk]["rev"] is None or out[b][kk]["np"] is None):
                out[b][kk] = {"rev": r["rev"], "np": r["np"], "eps": r.get("eps"), "src": "repair:" + r["src"]}
    return out


def fix_units(series):
    """Lakh/rupee unit slips: rescale a quarter whose revenue is >= 30x off the series median by the nearest power of 10."""
    revs = [abs(v["rev"]) for v in series.values() if v["rev"]]
    if not revs: return series
    med = st.median(revs)
    for k, v in series.items():
        if v["rev"] and med > 0:
            r = abs(v["rev"]) / med
            if r >= 30 or r <= 1 / 30:
                f = 10 ** round(math.log10(r))
                v["rev"] /= f
                if v["np"] is not None: v["np"] /= f
                v["fixed"] = f
    return series


def quality_gate(q, min_last=qkey(dt.date(2026, 6, 30))):
    """-> dict(status, basis, last_qe, pos_q, ttm_np, rev_ratio). status ok|nodata|stale|profit|ttm|rev (first failure)."""
    if q is None: return {"status": "nodata"}
    best = None
    full = {b: {k: v for k, v in q[b].items() if v["rev"] is not None and v["np"] is not None} for b in ("C", "S")}
    newest = max((max(s) for s in full.values() if s), default=None)
    for b in ("C", "S"):          # consolidated first, but only if it is as current as the newest basis
        s = full[b]
        if not s or max(s) < newest: continue
        last = max(s)
        ks = list(range(last - 15, last + 1))
        if all(k in s for k in ks):
            best = (b, fix_units({k: dict(s[k]) for k in ks}), last); break
    if best is None:              # otherwise any complete basis (may then fail as stale)
        for b in ("C", "S"):
            s = full[b]
            if not s: continue
            last = max(s); ks = list(range(last - 15, last + 1))
            if all(k in s for k in ks):
                best = (b, fix_units({k: dict(s[k]) for k in ks}), last); break
    if best is None:
        return {"status": "nodata"}
    b, s, last = best
    res = {"basis": b, "last_qe": str(qdate(last))}
    l12 = [s[k]["np"] for k in range(last - 11, last + 1)]
    pos = sum(x > 0 for x in l12)
    ttm_np = sum(l12[-4:])
    ttm_rev = sum(s[k]["rev"] for k in range(last - 3, last + 1))
    old_rev = sum(s[k]["rev"] for k in range(last - 15, last - 11))
    ratio = ttm_rev / old_rev if old_rev > 0 else None
    res.update(pos_q=pos, ttm_np_cr=ttm_np / 1e7, ttm_rev_cr=ttm_rev / 1e7, rev_ratio=ratio,
               unit_fixes=sum(1 for v in s.values() if v.get("fixed")),
               repaired=sum(1 for v in s.values() if str(v.get("src", "")).startswith("repair")))
    fails = []
    if last < min_last: fails.append("stale")
    if pos < 10: fails.append("profit")
    if ttm_np <= 0: fails.append("ttm")
    if ratio is None or ratio < 1.3: fails.append("rev")
    res["fails"] = fails
    res["status"] = fails[0] if fails else "ok"
    return res


# ---------------------------------------------------------------- EPS: SUE and P/E
def eps_series(hist, sp):
    """basis -> {qkey: (eps_adj, event_date)} with EPS de-split for splits after the filing date."""
    out = {"C": {}, "S": {}}
    for r in hist:
        if r["eps_raw"] in ("", None) or r["basis"] not in out: continue
        ev = dt.datetime.fromisoformat(r["event_ts"]).date()
        out[r["basis"]][qkey(dt.date.fromisoformat(r["qe"]))] = (float(r["eps_raw"]) / split_factor(sp, ev), ev)
    return out


def sue_at(q, k):
    chg = lambda kk: (q[kk][0] - q[kk - 4][0]) if kk in q and kk - 4 in q else None
    d0 = chg(k)
    if d0 is None: return None, 0
    prev = [x for x in (chg(k - i) for i in range(1, 9)) if x is not None]
    if len(prev) < 4: return None, len(prev)
    sd = st.stdev(prev)
    if sd <= 0: return None, len(prev)
    return d0 / sd, len(prev)


def sue_for(es, k):
    """live_tracker.sue_for: consolidated first if its history suffices, never mixing bases."""
    for b in ("C", "S"):
        if k not in es[b]: continue
        s, n = sue_at(es[b], k)
        if s is not None: return s, n, b
    return None, 0, None


def pe_series(es, basis, d, c, asof):
    """Daily trailing P/E (close / TTM EPS known that day) on `basis`; returns (pe_now, median_5y, years_of_history)."""
    q = es[basis]
    if not q: return None, None, 0
    evs = sorted((v[1], k) for k, v in q.items())
    ttm_by_k = {}
    for k in q:
        if all(kk in q for kk in range(k - 3, k + 1)): ttm_by_k[k] = sum(q[kk][0] for kk in range(k - 3, k + 1))
    known_k, j = None, 0
    pes = []
    start = asof - dt.timedelta(days=5 * 365)
    for day, close in zip(d, c):
        while j < len(evs) and evs[j][0] < day:
            if known_k is None or evs[j][1] > known_k: known_k = evs[j][1]
            j += 1
        if day < start or known_k is None: continue
        t = ttm_by_k.get(known_k)
        if t and t > 0: pes.append((day, close / t))
    if not pes: return None, None, 0
    yrs = (pes[-1][0] - pes[0][0]).days / 365.25
    t_now = ttm_by_k.get(known_k)
    pe_now = c[-1] / t_now if t_now and t_now > 0 else None
    return pe_now, st.median(p for _, p in pes), yrs


# ---------------------------------------------------------------- main
def run(a):
    asof = dt.date.fromisoformat(a.asof)
    uni = [r["sym"] for r in rcsv(os.path.join(LIVE, "universe.csv"))]
    ind = {r["symbol"]: r for r in rcsv(os.path.join(LIVE, "industry_map.csv"))}
    hist_all = {}
    for r in rcsv(os.path.join(LIVE, "eps_history.csv")): hist_all.setdefault(r["sym"], []).append(r)
    cuts = json.load(open(os.path.join(LIVE, "sue_cutpoints.json")))["cuts"]
    db = sqlite3.connect(os.path.join(FEIN, "fein.sqlite"))
    snap = db.execute("select max(snapshot_date) from pledges").fetchone()[0]
    pled = {r[0]: r[1:] for r in db.execute(
        "select symbol, pledged_pct_of_promoter, pledged_pct_of_equity, total_shares, shp_date, promoter_holding_pct "
        "from pledges where snapshot_date=?", (snap,))}
    solv_snap = db.execute("select max(snapshot_date) from solvency").fetchone()[0]
    solv = {}
    for r in db.execute("select symbol, status, icr, s1, s2, s5, fy0, snapshot_date, name from solvency order by snapshot_date"):
        solv[r[0]] = r[1:]
    names = dict(db.execute("select symbol, name from symbols"))
    alerts = {}
    for sym, rule, date in db.execute("select symbol, rule, date from alerts"):
        alerts.setdefault(sym, []).append((rule, date))
    al_rng = db.execute("select min(date), max(date) from alerts").fetchone()
    cirp = {}
    dead_fn = os.path.join(ROOT, "research_notes", "Universe", "india_dead_companies_2026-11-22.csv")
    for r in rcsv(dead_fn):
        if r["source"] in ("ibbi_cirp", "ibbi_liq", "ibbi_nclt") and r["nse_symbol"]:
            cirp.setdefault(r["nse_symbol"], []).append(r["event_date"] or "")
    uni_sh = {r["sym"]: float(r["shares"]) for r in rcsv(os.path.join(LIVE, "universe.csv")) if r.get("shares")}

    # pass 1: per-company data
    rows, px_last = {}, []
    for sym in uni:
        R = {"symbol": sym, "name": names.get(sym) or (solv.get(sym) or [None] * 8)[7] or "",
             "macro": ind.get(sym, {}).get("macro", ""), "sector": ind.get(sym, {}).get("sector", ""),
             "industry": ind.get(sym, {}).get("industry", ""), "basic_industry": ind.get(sym, {}).get("basic_industry", "")}
        px = load_px(sym, os.path.join(FEIN, "prices"), a.px_fresh)
        R["_px"] = px
        if px and px[0]:
            R["close"], R["close_date"] = px[1][-1], str(px[0][-1]); px_last.append(px[0][-1])
        p = pled.get(sym)
        # share count: candidates from the NSE pledge snapshot (SHP date), the latest results filing (paid-up / face value)
        # and universe.csv; each is adjusted for Yahoo splits/bonuses after its own date (e.g. a 10:1 split in Oct-2026
        # left the Sep-2026 SHP count 10x low); the median of the candidates is used (guards lakh/rupee slips).
        sp_ = px[2] if px else []
        cands = []
        if p and p[2]:
            cands.append(("nse_pledge_snapshot", p[2] * split_factor(sp_, dt.date.fromisoformat(p[3]) if p[3] else dt.date(2026, 9, 30))))
        fsh = filing_shares(a.v2, sym)
        if fsh: cands.append(("latest_filing", fsh[0] * split_factor(sp_, fsh[1])))
        if uni_sh.get(sym): cands.append(("universe_csv", uni_sh[sym] * split_factor(sp_, dt.date(2026, 9, 30))))
        sh = None
        if cands:
            vals = sorted(c[1] for c in cands)
            sh = vals[len(vals) // 2] if len(vals) != 2 else (cands[0][1])
            R["shares_src"] = "+".join(c[0] for c in cands)
            R["shares_spread"] = vals[-1] / vals[0] if vals[0] > 0 else None
            if R["shares_spread"] and R["shares_spread"] > 1.3 and R.get("close"):
                # candidates disagree: tie-break with screener's market cap (cached page) -> candidate closest in log terms
                smc = screener_mcap(sym)
                if smc:
                    best = min(cands, key=lambda c: abs(math.log(max(c[1], 1) * R["close"] / 1e7 / smc)))
                    sh = best[1]; R["shares_src"] += " (tie-break: screener mcap -> " + best[0] + ")"
        else:
            R["shares_src"] = ""
        R["mcap_cr"] = sh * R["close"] / 1e7 if sh and R.get("close") else None
        R["pledge_of_promoter"] = p[0] if p else None
        R["pledge_of_equity"] = p[1] if p else None
        R["shp_date"] = p[3] if p else ""
        R["promoter_pct"] = p[4] if p else None
        s = solv.get(sym)
        R["solv_status"] = s[0] if s else "missing"
        R["icr"], R["s1"], R["s2"], R["s5"], R["fy0"] = (s[1], s[2], s[3], s[4], s[5]) if s else (None,) * 5
        R["qg"] = quality_gate(quarters(a.v2, sym))
        R["_hist"] = hist_all.get(sym, [])
        rows[sym] = R

    # trading calendar for the 63-day window: union of index/stock dates up to as-of
    cal = sorted({d for R in rows.values() if R["_px"] for d in R["_px"][0][-120:] if d <= asof})
    win_start = cal[-WAIT_DAYS] if len(cal) >= WAIT_DAYS else cal[0]

    # SUE per (sym, quarter) for quarters filed in the window, then within-quarter quintiles
    sue_rows = []
    for sym, R in rows.items():
        sp = R["_px"][2] if R["_px"] else []
        es = eps_series(R["_hist"], sp)
        R["_es"] = es
        evs = {}
        for b in ("C", "S"):
            for k, (_, ev) in es[b].items():
                evs[k] = min(ev, evs.get(k, ev))
        R["_sue"] = []
        for k, ev in sorted(evs.items()):
            if ev < asof - dt.timedelta(days=200): continue
            i = bisect.bisect_right(cal, ev)            # entry = first trading day strictly after the filing date
            entry = cal[i] if i < len(cal) else None
            s, n, b = sue_for(es, k)
            if s is None: continue
            rec = {"sym": sym, "qe": str(qdate(k)), "event": str(ev), "entry": str(entry) if entry else "", "sue": s,
                   "basis": b, "in_window": bool(entry and entry >= win_start) or entry is None, "q_fixed": 1 + sum(s > c for c in cuts)}
            R["_sue"].append(rec); sue_rows.append(rec)
    byq = {}
    for r in sue_rows: byq.setdefault(r["qe"], []).append(r)
    for qe, rs in byq.items():
        srt = sorted(rs, key=lambda r: r["sue"]); n = len(srt)
        for i, r in enumerate(srt): r["q_inq"] = 1 + min(4, i * 5 // n)

    # pass 2: P/E vs own history, channel z (only for companies that reach the flag stage, to save time)
    try:
        import numpy as np
        from sd_channel import channel_z
    except Exception:
        np = channel_z = None

    funnel = []
    def step(name, survivors, code):
        funnel.append((name, len(survivors), code))
    alive = list(uni)
    step("Universe (PEAD v2 live list)", alive, "")
    out_ex = []
    def cut(code, pred, label):
        nonlocal alive
        keep = []
        for s in alive:
            if pred(rows[s]):
                rows[s]["reason"] = code; out_ex.append(s)
            else: keep.append(s)
        alive = keep; step(label, alive, code)
    cut("EX_NO_PRICE", lambda R: R["mcap_cr"] is None, "Price and share count available")
    cut("EX_MCAP_LT1000", lambda R: R["mcap_cr"] < MCAP_MIN, "Market cap >= Rs 1,000 cr")
    cut("EX_PLEDGE50", lambda R: max(R["pledge_of_promoter"] or 0, R["pledge_of_equity"] or 0) > PLEDGE_HARD,
        "Promoter pledge <= 50% (both bases)")
    gov_rules = ("rating_not_cooperating", "insolvency_new", "default_delay")
    cut("EX_GOV_EVENT", lambda R: any(r in gov_rules for r, _ in alerts.get(R["symbol"], [])),
        "No hard governance event alert (H3 / insolvency / default)")
    cirp_cut = str(asof.replace(year=asof.year - CIRP_YEARS))
    cut("EX_CIRP_RECENT", lambda R: any(d >= cirp_cut for d in cirp.get(R["symbol"], [])), "No CIRP announcement in 3 years")
    qmap = {"nodata": "EX_QG_NODATA", "stale": "EX_QG_STALE", "profit": "EX_QG_PROFIT", "ttm": "EX_QG_TTM", "rev": "EX_QG_REV"}
    for st_, lab in (("nodata", "Quality gate: 16 quarters of data"), ("stale", "Quality gate: latest quarter >= Jun-2026"),
                     ("profit", "Quality gate: profit in >= 10 of 12 quarters"), ("ttm", "Quality gate: TTM profit > 0"),
                     ("rev", "Quality gate: TTM revenue >= 1.3x 3 years earlier")):
        cut(qmap[st_], lambda R, s_=st_: R["qg"]["status"] == s_, lab)

    # flags + informational columns for everyone with prices (shortlist gets them all)
    for sym, R in rows.items():
        fl = []
        pmax = max(R["pledge_of_promoter"] or 0, R["pledge_of_equity"] or 0)
        if PLEDGE_FLAG < pmax <= PLEDGE_HARD: fl.append("PLEDGE25")
        if R["solv_status"] == "ok" and R["icr"] is not None and R["s2"]: fl.append("ICR<1.5")
        if R["s1"]: fl.append("S1")
        if R["s5"]: fl.append("S5")
        if R["solv_status"] == "financial_alm": fl.append("LENDER")
        if any(r == "auditor_resignation" for r, _ in alerts.get(sym, [])): fl.append("AUDITOR")
        if cirp.get(sym) and not any(d >= cirp_cut for d in cirp[sym]): fl.append("CIRP_OLD")
        win = [r for r in R["_sue"] if r["in_window"]]
        R["sue_last"] = R["_sue"][-1] if R["_sue"] else None
        R["wait_events"] = [r for r in win if r["q_inq"] <= 2]
        if R["wait_events"]: fl.append("WAIT")
        R["pe_now"] = R["pe_med5"] = R["pe_rel"] = R["pe_years"] = None
        if R["_px"] and (R.get("reason") is None or a.all_metrics):
            b = R["qg"].get("basis") or ("C" if R["_es"]["C"] else "S")
            if not R["_es"].get(b): b = "S" if b == "C" else "C"
            pe_now, med, yrs = pe_series(R["_es"], b, R["_px"][0], R["_px"][1], asof)
            R["pe_now"], R["pe_med5"], R["pe_years"] = pe_now, med, yrs
            if pe_now and med and yrs >= 3:
                R["pe_rel"] = pe_now / med
                if R["pe_rel"] <= CHEAP_CUT: fl.append("CHEAP_VS_OWN")
            if np is not None:
                y = np.array(R["_px"][1], float)
                for mode in ("linear", "log"):
                    z, _, _ = channel_z(y if mode == "linear" else np.log(y), CH_LEN)
                    R["z_" + mode] = float(z[-1]) if len(z) and np.isfinite(z[-1]) else None
        R["flags"] = fl
        R["all_reasons"] = []
        if R["mcap_cr"] is None: R["all_reasons"].append("EX_NO_PRICE")
        elif R["mcap_cr"] < MCAP_MIN: R["all_reasons"].append("EX_MCAP_LT1000")
        if pmax > PLEDGE_HARD: R["all_reasons"].append("EX_PLEDGE50")
        if any(r in gov_rules for r, _ in alerts.get(sym, [])): R["all_reasons"].append("EX_GOV_EVENT")
        if any(d >= cirp_cut for d in cirp.get(sym, [])): R["all_reasons"].append("EX_CIRP_RECENT")
        for f_ in (R["qg"].get("fails") or ([R["qg"]["status"]] if R["qg"]["status"] != "ok" else [])):
            R["all_reasons"].append(qmap[f_])

    meta = {"asof": str(asof), "pledge_snapshot": snap,
            "pledge_shp_dates": dict(db.execute("select shp_date, count(*) from pledges where snapshot_date=? group by 1 "
                                                "order by 2 desc limit 3", (snap,)).fetchall()),
            "solvency_snapshot": solv_snap, "alerts_range": al_rng, "price_last_date": str(max(px_last)) if px_last else None,
            "price_dates": dict(sorted({str(x): px_last.count(x) for x in set(px_last)}.items())[-3:]),
            "wait_window_start": str(win_start), "sue_quarters": {k: len(v) for k, v in sorted(byq.items())},
            "eps_last_qe": {}, "cuts_fixed": cuts}
    return rows, alive, funnel, meta


# ---------------------------------------------------------------- output
def fmt(x, f="{:.1f}"):
    return "" if x is None else f.format(x)


def write(rows, alive, funnel, meta, out_dir, tag):
    os.makedirs(out_dir, exist_ok=True)
    cols = ["symbol", "name", "macro", "sector", "industry", "basic_industry", "mcap_cr", "close", "close_date", "shares_src", "shares_spread",
            "qg_basis", "last_qe", "quarters_repaired", "rev_growth_3y_x", "rev_cagr_3y_pct", "profit_quarters_of_12", "ttm_np_cr", "ttm_rev_cr",
            "pledge_of_promoter", "pledge_of_equity", "shp_date", "icr", "solv_fy0", "flags",
            "sue_last_qe", "sue_last", "sue_quintile_inq", "sue_quintile_fixed", "sue_entry",
            "pe_ttm", "pe_med_5y", "pe_vs_own_median", "z_linear_2000d", "z_log_2000d", "reason", "all_reasons"]
    def line(R):
        q = R["qg"]; s = R["sue_last"]
        rr = q.get("rev_ratio")
        return {"symbol": R["symbol"], "name": R["name"], "macro": R["macro"], "sector": R["sector"], "industry": R["industry"],
                "basic_industry": R["basic_industry"], "mcap_cr": fmt(R["mcap_cr"], "{:.0f}"), "close": fmt(R.get("close"), "{:.2f}"),
                "close_date": R.get("close_date", ""), "shares_src": R.get("shares_src", ""),
                "shares_spread": fmt(R.get("shares_spread"), "{:.2f}"), "qg_basis": q.get("basis", ""), "last_qe": q.get("last_qe", ""), "quarters_repaired": q.get("repaired", ""),
                "rev_growth_3y_x": fmt(rr, "{:.2f}"), "rev_cagr_3y_pct": fmt((rr ** (1 / 3) - 1) * 100 if rr and rr > 0 else None),
                "profit_quarters_of_12": q.get("pos_q", ""), "ttm_np_cr": fmt(q.get("ttm_np_cr"), "{:.0f}"),
                "ttm_rev_cr": fmt(q.get("ttm_rev_cr"), "{:.0f}"),
                "pledge_of_promoter": fmt(R["pledge_of_promoter"], "{:.2f}"), "pledge_of_equity": fmt(R["pledge_of_equity"], "{:.2f}"),
                "shp_date": R["shp_date"], "icr": fmt(R["icr"], "{:.2f}"), "solv_fy0": R["fy0"] or "",
                "flags": ";".join(R["flags"]),
                "sue_last_qe": s["qe"] if s else "", "sue_last": fmt(s["sue"] if s else None, "{:.2f}"),
                "sue_quintile_inq": s["q_inq"] if s else "", "sue_quintile_fixed": s["q_fixed"] if s else "",
                "sue_entry": s["entry"] if s else "",
                "pe_ttm": fmt(R["pe_now"]), "pe_med_5y": fmt(R["pe_med5"]), "pe_vs_own_median": fmt(R["pe_rel"], "{:.2f}"),
                "z_linear_2000d": fmt(R.get("z_linear"), "{:+.2f}"), "z_log_2000d": fmt(R.get("z_log"), "{:+.2f}"),
                "reason": R.get("reason") or "SHORTLIST", "all_reasons": ";".join(R["all_reasons"])}
    sl = sorted(alive, key=lambda s: -(rows[s]["mcap_cr"] or 0))
    ex = sorted((s for s in rows if s not in set(alive)), key=lambda s: (rows[s]["reason"], s))
    for fn, syms in ((f"step1_shortlist_{tag}.csv", sl), (f"step1_excluded_{tag}.csv", ex)):
        with open(os.path.join(out_dir, fn), "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=cols); w.writeheader()
            for s in syms: w.writerow(line(rows[s]))
    json.dump({"funnel": funnel, "meta": meta}, open(os.path.join(out_dir, f"step1_funnel_{tag}.json"), "w"), indent=1, default=str)
    return sl, ex


RULES_MD = """| Step | Rule | Kind | Source (tested where?) |
|---|---|---|---|
| Size | Market cap >= Rs 1,000 cr (split-adjusted share count x 11-Dec close; no upper cap) | exclude | task band; L36 base rates use Rs 1,000-20,000 cr; no lesson argues for a different floor |
| Pledge | Promoter pledge > 50% of promoter holding **or** of total equity | exclude | decision:adopt-disqualifiers-v3 (lift 2.43, 5.19x for liquidation); L28; bases per L6 |
| Governance | Detector alert `rating_not_cooperating` (H3), `insolvency_new`, `default_delay` | exclude | disqualifiers v2/v3 hard-at-entry list (judgment rules; not mechanically tested) |
| Insolvency | IBBI CIRP public announcement in the last 3 years | exclude | judgment rule, **not tested**; L25 says admission != death, so older CIRPs are only flagged |
| Quality gate | 16 consecutive quarters on one basis (consolidated preferred if current) | exclude if missing | prereg_v1 s.2 needs 12 + 4 quarters |
| Quality gate | Net profit > 0 in >= 10 of the last 12 quarters, and TTM net profit > 0 | exclude | Quality dip prereg_v1 s.2 |
| Quality gate | TTM revenue >= 1.3x TTM revenue 3 years earlier (~9% CAGR) | exclude | Quality dip prereg_v1 s.2 |
| PLEDGE25 | Pledge > 25% and <= 50% (either basis) | flag: starter size only | adopt-disqualifiers-v3 (lift 2.13); L39 card v1.3 |
| ICR<1.5 | Interest cover < 1.5x (screener, latest FY) | flag: starter size only | L27 (India lift 1.69; 2.87 for liquidation), L39 |
| S1 / S5 | Negative net worth / >= 2 of S1, S2, S4 | flag: balance-sheet question | solvency_flags_india.md: both QUESTION, not graded red; L39 says alone ~1.0-1.2x |
| WAIT | A results filing whose entry day is in the last 63 trading days had SUE in the bottom two quintiles | flag: wait, no new money | L17, L19 (bottom quintile -2.73% vs controls at 63d, replicated); L35 |
| CHEAP_VS_OWN | Trailing P/E / own 5-year median P/E <= 0.73 | flag: warning, needs a written reason | Quality dip v3 (India bottom tercile held 19% vs 49% top) |
| AUDITOR | Auditor resignation alert | flag: read why (H2 is hard only if over disagreement) | disqualifiers v2/v3; L20 (exit trigger, not entry screen) |
| LENDER | Bank / NBFC / insurer (solvency screen status financial_alm) | flag: use lender rules | L41, L69 (thin capital is the only lender sign that held) |
| Channel z | Std-dev channel z, 2,000 daily bars, linear and log | **information only, never a filter** | user decision; tools/bench/sd_channel.py |

Not used as filters (tested and rejected, or untested): CFO/PAT and negative FCF (L20: hit winners as often as traps), S3 short-term
funding gap (decision:india-solvency-s3-excluded), S4 alone (no signal), P/E > 50 (belongs in valuation, L20), any mechanical
"any-flag" gate (would cut 47% of later multibaggers, disqualifiers v3), promise credibility (L71), minority dissent (L74)."""


def write_md(rows, alive, funnel, meta, out_dir, tag):
    from collections import Counter
    sl = sorted(alive, key=lambda s: -(rows[s]["mcap_cr"] or 0))
    ex = [s for s in rows if s not in set(alive)]
    L = [f"# Step 1 shortlist ({tag}): Indian universe through FEIN's tested warning signs + the quality gate", "",
         f"*Run {meta['asof']} by Claude (cloud subagent). Roadmap stages 1-2 (universe -> hard filters); feeds stage 4 (deep dives).*",
         "*This is a READING LIST for later study, not buy advice and not SEBI-registered advice. Passing these filters says the",
         "company is not obviously broken by our tested rules; it says nothing about price or edge (L1, L73).*", "",
         f"Code: `tools/universe/step1_filter.py` (+ `step1_repair.py` for cache holes). Files: `step1_shortlist_{tag}.csv`,",
         f"`step1_excluded_{tag}.csv` (reason code per company), `step1_funnel_{tag}.json`.", "",
         "## 1. Data and how fresh it is", "",
         "| Source | As of | Notes |", "|---|---|---|",
         f"| Universe | PEAD v2 live list, 1,547 symbols | current NSE EQ/BE listed by end-2023 whose market cap touched Rs 400-60,000 cr in 2021-26; companies that stayed above Rs 60,000 cr throughout (most mega-caps) are NOT in it |",
         f"| Quarterly results (revenue, net profit, EPS) | latest quarter Sep-2026 (Q2 FY27), fetched 21-Nov-2026 | NSE XBRL, consolidated + standalone; holes re-read from NSE 12-Dec-2026 |",
         f"| Promoter pledge + share count | NSE snapshot {meta['pledge_snapshot']} | shareholding dates: {meta['pledge_shp_dates']} |",
         f"| Solvency (interest cover, S1, S5) | screener weekly run {meta['solvency_snapshot']} | latest fiscal year mostly FY26 (Mar-2026) |",
         f"| Detector alerts (governance events) | {meta['alerts_range'][0]} to {meta['alerts_range'][1]} only | this cloud copy of fein.sqlite holds 3 days; the Pi's copy is longer (gap) |",
         f"| Prices | last close {meta['price_last_date']} ({meta['price_dates']}) | Yahoo daily, split-adjusted; history from 2017 |",
         f"| IBBI insolvency list | 22-Nov-2026 snapshot | name-matched to NSE symbols |",
         f"| SUE window | entry days on/after {meta['wait_window_start']} (63 trading days to {meta['price_last_date']}) | quarters with a SUE in the run: {meta['sue_quarters']} |",
         "", "## 2. Rules used (only rules FEIN has already tested, unless marked)", "", RULES_MD, "",
         "## 3. Funnel", "", "| Step | Companies left | Removed | Reason code |", "|---|---|---|---|"]
    prev = None
    for name, n, code in funnel:
        L.append(f"| {name} | {n} | {'' if prev is None else prev - n} | {code} |"); prev = n
    L += ["", f"**Shortlist: {len(sl)} companies.**", ""]
    bands = [(0, 500), (500, 1000), (1000, 5000), (5000, 20000), (20000, 100000), (100000, 1e12)]
    def band(m):
        for lo, hi in bands:
            if m is not None and lo <= m < hi: return f"Rs {lo:,}-{hi:,.0f} cr" if hi < 1e12 else f"Rs {lo:,}+ cr"
        return "unknown"
    cu = Counter(band(rows[s]["mcap_cr"]) for s in rows); cs = Counter(band(rows[s]["mcap_cr"]) for s in sl)
    L += ["### Market-cap bands", "", "| Band | Universe | Shortlist |", "|---|---|---|"]
    for lo, hi in bands:
        k = f"Rs {lo:,}-{hi:,.0f} cr" if hi < 1e12 else f"Rs {lo:,}+ cr"
        L.append(f"| {k} | {cu.get(k, 0)} | {cs.get(k, 0)} |")
    L += ["", "### Every check each excluded company fails (a company can fail several; the funnel counts the first)", "",
          "| Check | Companies failing |", "|---|---|"]
    ca = Counter(r for s in rows for r in rows[s]["all_reasons"])
    for k, v in sorted(ca.items(), key=lambda x: -x[1]): L.append(f"| {k} | {v} |")
    L += ["", "## 4. Shortlist by sector", "", "| Macro sector | Sector | Companies |", "|---|---|---|"]
    sc = Counter((rows[s]["macro"] or "unclassified", rows[s]["sector"] or "unclassified") for s in sl)
    for (m, s_), v in sorted(sc.items(), key=lambda x: (-x[1], x[0])): L.append(f"| {m} | {s_} | {v} |")
    fc = Counter(f for s in sl for f in rows[s]["flags"])
    nflag = sum(1 for s in sl if rows[s]["flags"])
    L += ["", "## 5. Flags on the shortlist", "", f"{nflag} of {len(sl)} shortlisted companies carry at least one flag; "
          f"{len(sl) - nflag} carry none.", "", "| Flag | Companies | What it means |", "|---|---|---|"]
    mean = {"WAIT": "big earnings miss in the last 63 trading days: wait (L19)", "CHEAP_VS_OWN": "P/E <= 0.73x own 5-y median: say why the market is wrong (v3)",
            "PLEDGE25": "pledge 25-50%: starter size only (L39)", "ICR<1.5": "interest cover < 1.5x: starter size only (L39)",
            "S1": "negative net worth: balance-sheet question", "S5": ">= 2 solvency flags: balance-sheet question",
            "LENDER": "lender: quality gate is crude, use lender rules (L41/L69)", "AUDITOR": "auditor resignation: read the reason",
            "CIRP_OLD": "old insolvency admission: history question"}
    for k, v in fc.most_common(): L.append(f"| {k} | {v} | {mean.get(k, '')} |")
    pe_known = sum(1 for s in sl if rows[s]["pe_rel"] is not None)
    L += ["", f"P/E vs own 5-year median is known for {pe_known} of {len(sl)} (needs >= 3 years of positive-TTM history).", "",
          "## 6. Shortlist (sorted by market cap)", "",
          "Rev x3y = TTM revenue / TTM revenue 3 years earlier. Profit q = quarters with net profit > 0 of the last 12. Pledge = max of the",
          "two bases, % (blank = not in the NSE pledge snapshot). P/E rel = trailing P/E / own 5-y median. z lin / z log = std-dev channel",
          "(2,000 days), information only.", "",
          "| # | Symbol | Name | Industry | Mcap Rs cr | Rev x3y | Profit q | Pledge % | Flags | P/E | P/E rel | z lin | z log |",
          "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for i, s in enumerate(sl, 1):
        R = rows[s]; q = R["qg"]
        pm = max(R["pledge_of_promoter"] or 0, R["pledge_of_equity"] or 0) if R["pledge_of_promoter"] is not None else None
        L.append(f"| {i} | {s} | {(R['name'] or '')[:34]} | {R['industry'] or R['sector']} | {fmt(R['mcap_cr'], '{:,.0f}')} | "
                 f"{fmt(q.get('rev_ratio'), '{:.2f}')} | {q.get('pos_q', '')} | {fmt(pm, '{:.1f}')} | {' '.join(R['flags'])} | "
                 f"{fmt(R['pe_now'], '{:.1f}')} | {fmt(R['pe_rel'], '{:.2f}')} | {fmt(R.get('z_linear'), '{:+.1f}')} | {fmt(R.get('z_log'), '{:+.1f}')} |")
    L += ["", "## 7. Spot checks", "", "SPOTCHECK_PLACEHOLDER", "", "## 8. Limits and data gaps", "", "LIMITS_PLACEHOLDER", ""]
    fn = os.path.join(out_dir, f"step1_shortlist_{tag}.md")
    old = open(fn).read() if os.path.exists(fn) else ""
    txt = "\n".join(L)
    for ph in ("SPOTCHECK_PLACEHOLDER", "LIMITS_PLACEHOLDER"):   # keep hand-written sections on re-runs
        key = {"SPOTCHECK_PLACEHOLDER": "## 7. Spot checks", "LIMITS_PLACEHOLDER": "## 8. Limits and data gaps"}[ph]
        if key in old and ph not in old.split(key, 1)[1][:200]:
            body = old.split(key, 1)[1].split("\n## ", 1)[0].strip("\n")
            txt = txt.replace(ph, body)
    open(fn, "w").write(txt)


def selftest():
    # quality gate on a synthetic series: 16 quarters, 1 loss quarter, revenue +40% over 3 years
    q = {"C": {}, "S": {}}
    base = qkey(dt.date(2026, 9, 30))
    for i, k in enumerate(range(base - 15, base + 1)):
        q["C"][k] = {"rev": 100e7 * (1 + 0.4 * i / 12), "np": (-1 if i == 8 else 10) * 1e7, "eps": 1.0}
    g = quality_gate(q)
    assert g["status"] == "ok" and g["pos_q"] == 11 and g["basis"] == "C", g
    q["C"][base - 5]["rev"] *= 1e5     # lakh/rupee slip gets fixed
    g = quality_gate(q); assert g["status"] == "ok" and g["unit_fixes"] == 1, g
    for k in range(base - 11, base - 8): q["C"][k]["np"] = -1e7
    assert quality_gate(q)["status"] == "profit"
    del q["C"][base - 7]
    assert quality_gate(q)["status"] == "nodata"
    # SUE: steady +1 seasonal change then a -5 miss
    es = {"C": {}, "S": {}}
    for i, k in enumerate(range(base - 15, base + 1)):
        es["C"][k] = (i * 0.25 + (0.1 if i % 3 else 0) - (6 if k == base else 0), dt.date(2020, 1, 1))
    s, n, b = sue_for(es, base); assert s < -3 and n == 8 and b == "C", (s, n, b)
    print("selftest OK")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--asof", default=str(dt.date.today()))
    ap.add_argument("--v2", required="--selftest" not in sys.argv, help="PEAD v2 work dir with results/<SYM>.json")
    ap.add_argument("--px-fresh", default=None)
    ap.add_argument("--out-dir", default=os.path.join(ROOT, "research_notes", "Universe"))
    ap.add_argument("--tag", default="2026-12")
    ap.add_argument("--all-metrics", action="store_true", help="P/E and channel z for excluded names too")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest: selftest(); sys.exit()
    rows, alive, funnel, meta = run(a)
    sl, ex = write(rows, alive, funnel, meta, a.out_dir, a.tag)
    write_md(rows, alive, funnel, meta, a.out_dir, a.tag)
    for name, n, code in funnel: print(f"{n:5d}  {name}  {code}")
    print(json.dumps(meta, default=str, indent=1))
