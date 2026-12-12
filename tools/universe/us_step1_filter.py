#!/usr/bin/env python3
"""US step 1 universe filter (roadmap stages 1-2: universe -> hard filters; feeds stage 4 deep dives).
Claude (cloud subagent), 12-Dec-2026. Mirrors tools/universe/step1_filter.py (India). Writes a READING LIST, not advice.

    python3 tools/universe/us_step1_filter.py WORK [--asof 2026-12-12] [--out-dir research_notes/Universe] [--tag 2026-12]
    (add --compact-out research_notes/Universe/data_us to write the compact audit copy: quarters.csv.gz, prices.jsonl.gz)
    python3 tools/universe/us_step1_filter.py --selftest

Inputs (from tools/universe/us_step1_fetch.py): WORK/candidates.csv, WORK/firms/<CIK>.json, WORK/prices/<TICKER>.json.
Re-uses the tested code paths: tools/backtests/quality_dip_us/s3_quarters.py (quarterly series from SEC companyfacts,
first-filed values, derived Q4, unit fixes, split-adjusted EPS) and tools/backtests/solvency_us/s3_flags.py (S1-S5).

Funnel (first failing step = reason code; every failing check is listed in `all_reasons`):
  EX_MCAP_PRE     not fetched: Nasdaq screener mcap < $0.7bn on every ticker AND latest cover-page float < $0.5bn (or none)
  EX_NO_PRICE     no usable Yahoo price or no share count -> market cap unknown
  EX_MCAP_LT1BN   market cap < $1bn (last close x cover-page shares, split-adjusted; s4_events share rule + Nasdaq tie-break)
  EX_QG_NODATA    fewer than 16 consecutive quarters with revenue and net income (sub-reason in `nodata_why`)
  EX_QG_STALE     latest quarter on file ends before 2026-06-01
  EX_QG_PROFIT    net income > 0 in fewer than 10 of the last 12 quarters        (Quality dip prereg_v1 s.2)
  EX_QG_TTM       TTM net income <= 0                                             (prereg_v1 s.2)
  EX_QG_REV       TTM revenue < 1.3x TTM revenue 12 quarters earlier              (prereg_v1 s.2)
  No other exclusion: no US-tested rule qualified as a hard exclusion (solvency_flags_us.md: no flag is HARD).
Flags (kept, marked):
  S1         negative equity not explained by buybacks (US-tested: GRADED RED, lift 2.31; solvency_flags_us.md)
  S5         >= 2 of S1-S4 (US-tested: GRADED RED, lift 2.37)
  ICR<1.5    EBIT / interest < 1.5x = S2 (US-tested: QUESTION, lift 1.98, cuts 27% of winners; L24, L54 blow-up model)
  CHEAP_VS_OWN  trailing P/E / own 5-y median P/E <= 0.574 (US bottom-tercile cut, results_v3): warning, needs a reason
  RESTATE    8-K item 4.02 (non-reliance on prior financials) in the last 5 years (H2b, graded; hard_filters_test.md Part A
             case set only - not a systematic US test)
  LENDER / FIN / UTIL  SIC 6000-6199 / 6200-6799 / 4900-4999: the US solvency test excluded these; quality gate is crude
  FPI        files 20-F/40-F (no US quarterly XBRL) - informational, explains NODATA
  WAIT is NOT used: FEIN has no tested US earnings-miss (PEAD) rule (L34: 'US uncalibrated').
Informational only (never a filter, user decision): std-dev channel z, 2000 daily bars, linear and log (tools/bench/sd_channel.py)."""
import argparse, bisect, csv, datetime as dt, gzip, io, json, math, os, statistics as st, sys
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "tools", "backtests", "quality_dip_us"))
sys.path.insert(0, os.path.join(ROOT, "tools", "backtests", "solvency_us"))
sys.path.insert(0, os.path.join(ROOT, "tools", "bench"))
import s3_quarters as Q          # noqa: E402
import s3_flags as SF           # noqa: E402

MCAP_MIN = 1e9
CHEAP_CUT = 0.574021            # results_v3 US: bottom tercile max of pe_rel (v3_traits_us.csv, 97th of 290)
MIN_LAST_QE = dt.date(2026, 6, 1)
CH_LEN = 2000
D = dt.date.fromisoformat


def fnum(x):
    try: return float(x)
    except (TypeError, ValueError): return None


def fmt(x, f="{:.1f}"):
    return "" if x is None else f.format(x)


# ---------------------------------------------------------------- quarter derivation (impl deviation from s3_quarters)
def to_quarters_wide(per, deriv=True, fy_as_q4=False):
    """s3_quarters.to_quarters with (a) wider period windows, so 12/16-week retail quarters (Costco, Kroger, AutoZone:
    84 and 112 days; 24-week H1 = 168 days; 36/40-week 9M) are read, and (b) a general gap fill: a quarter still missing
    = a year-to-date period (same fiscal start) minus the other quarters it covers, when exactly one is missing (e.g. Q2 =
    9M - Q1 - Q3 when no H1 was tagged), and (c) quarter key = calendar quarter of (period end - 10 days) instead of - 45
    days, so 12/16-week schedules do not put two quarters in one key (Costco Feb-15 and May-10 both map to Q1 with -45).
    Replaces Q.to_quarters inside this process only; the backtests are unchanged."""
    q, ytd = {}, {}
    qk = lambda e: Q.qkey(e + dt.timedelta(days=35))
    for (s_, e), (v, fd) in per.items():
        n = (e - s_).days + 1
        if 80 <= n <= 120:
            k = qk(e)
            if k not in q or fd < q[k][1]: q[k] = (v, fd, e)
        elif 160 <= n <= 205: ytd[("h1", s_, qk(e))] = (v, fd, e)
        elif 240 <= n <= 295: ytd[("m9", s_, qk(e))] = (v, fd, e)
        elif 350 <= n <= 380: ytd[("fy", s_, qk(e))] = (v, fd, e)
    if not deriv: return q
    if fy_as_q4:
        for (kind, s_, k), x in ytd.items():
            if kind == "fy" and k not in q: q[k] = x; Q.STATS["wsh_q4_from_fy"] += 1
        return q
    nq = {"h1": 2, "m9": 3, "fy": 4}
    for _ in range(3):
        changed = False
        for (kind, s_, k), (v, fd, e) in sorted(ytd.items(), key=lambda x: nq[x[0][0]]):
            ks = list(range(k - nq[kind] + 1, k + 1))
            miss = [x for x in ks if x not in q]
            if len(miss) != 1: continue
            other = [q[x] for x in ks if x != miss[0]]
            q[miss[0]] = (v - sum(o[0] for o in other), max([fd] + [o[1] for o in other]), e if miss[0] == k else
                          min((o[2] for o in other), key=lambda d: abs(qk(d) - miss[0] - 1)) - dt.timedelta(days=91))
            Q.STATS["derived_gapfill_" + kind] += 1; changed = True
        if not changed: break
    return q


Q.to_quarters = to_quarters_wide


def first_filed_robust(rows):
    """s3_quarters.first_filed, but when the first and later versions of a period differ by >= ~30x, keep whichever is
    closer in scale to the median of that tag's other periods (impl). s3 always took the later version, which breaks when a
    later filing restates the figure in the wrong scale (ANET/SCHW FY2025 net income re-tagged in thousands, Apr-2026)."""
    vers = {}
    for s_, e, v, form, fd in rows:
        if not s_ or v is None: continue
        vers.setdefault((D(s_), D(e)), []).append((fd, v))
    firsts = sorted(abs(sorted(vs)[0][1]) for vs in vers.values() if sorted(vs)[0][1])
    ref = firsts[len(firsts) // 2] if firsts else None
    out = {}
    for k, vs in vers.items():
        vs.sort(key=lambda x: x[0])
        fd0, v0 = vs[0]
        later = [v for fd, v in vs[1:] if fd > fd0]
        if later and v0:
            lm = sorted(later)[len(later) // 2]
            if lm and (lm / v0 > 0) and abs(math.log10(abs(lm / v0))) >= 1.5:
                if ref and abs(math.log10(abs(lm) / ref)) < abs(math.log10(abs(v0) / ref)):
                    v0 = lm; Q.STATS["unit_fix_from_later_filing"] += 1
                else:
                    Q.STATS["later_filing_scale_slip_ignored"] += 1
        out[k] = (v0, fd0)
    return out


Q.first_filed = first_filed_robust


# ---------------------------------------------------------------- prices
def load_px(fn):
    if not os.path.exists(fn): return None
    try:
        j = json.load(open(fn))
        if j.get("missing"): return None
        r = j["chart"]["result"][0]
        cl = r["indicators"]["quote"][0]["close"]
        sp = sorted((dt.date.fromtimestamp(int(k)), v["numerator"] / v["denominator"])
                    for k, v in (r.get("events", {}).get("splits") or {}).items())
        off = r["meta"].get("gmtoffset", 0)
    except Exception:
        return None
    d, c = [], []
    for t, x in zip(r["timestamp"], cl):
        if x is None or x <= 0: continue
        dd = dt.datetime.fromtimestamp(t + off, dt.timezone.utc).date()
        if d and dd <= d[-1]: continue
        d.append(dd); c.append(x)
    return {"d": d, "c": c, "sp": sp} if d else None


# ---------------------------------------------------------------- quarterly data
def red_for_q(facts):
    """solvency-format rows [st,en,v,accn,form,filed,fp] -> s3_quarters format [st,en,v,form,filed]."""
    return {t: [[r[0], r[1], r[2], r[4], r[5]] for r in rows] for t, rows in facts.items()}


def quality_gate(qd):
    """qd = s3_quarters.build output. -> dict(status, last_qe, pos_q, ttm_np, ttm_rev, rev_ratio, fails, nodata_why)."""
    full = {k: v for k, v in qd.items() if v["rev"] is not None and v["np"] is not None}
    if not full: return {"status": "nodata", "nodata_why": "no quarterly revenue+net income in XBRL"}
    last = max(full)
    if full[last]["qe"] < MIN_LAST_QE and any(v["np"] is not None and v["qe"] >= MIN_LAST_QE for v in qd.values()):
        return {"status": "nodata", "last_qe": str(full[last]["qe"]),     # recent results exist, revenue tag stopped
                "nodata_why": f"only 0 recent quarters with a revenue tag (net income filed to {max(v['qe'] for v in qd.values() if v['np'] is not None)})"}
    ks = list(range(last - 15, last + 1))
    miss = [k for k in ks if k not in full]
    if miss:
        n_run = 0
        for k in range(last, last - 40, -1):
            if k in full: n_run += 1
            else: break
        return {"status": "nodata", "last_qe": str(full[last]["qe"]),
                "nodata_why": f"only {n_run} consecutive quarters (need 16); {len(miss)} missing in last 16"}
    s = {k: full[k] for k in ks}
    l12 = [s[k]["np"] for k in range(last - 11, last + 1)]
    pos = sum(x > 0 for x in l12)
    ttm_np = sum(l12[-4:])
    ttm_rev = sum(s[k]["rev"] for k in range(last - 3, last + 1))
    old_rev = sum(s[k]["rev"] for k in range(last - 15, last - 11))
    ratio = ttm_rev / old_rev if old_rev > 0 else None
    res = {"last_qe": str(s[last]["qe"]), "pos_q": pos, "ttm_np": ttm_np, "ttm_rev": ttm_rev, "old_rev": old_rev,
           "rev_ratio": ratio, "last_k": last}
    if ttm_np > 0 and ttm_np > ttm_rev:   # revenue tag covers only part of revenue (bank fee income, REIT non-lease income)
        res.update(status="nodata", fails=["nodata"], nodata_why="revenue tag incomplete: TTM net income > TTM revenue "
                   "(bank/REIT partial revenue tag)")
        return res
    fails = []
    if s[last]["qe"] < MIN_LAST_QE: fails.append("stale")
    if pos < 10: fails.append("profit")
    if ttm_np <= 0: fails.append("ttm")
    if ratio is None or ratio < 1.3: fails.append("rev")
    res["fails"] = fails
    res["status"] = fails[0] if fails else "ok"
    return res


# ---------------------------------------------------------------- shares / market cap
def shares_now(red_q, qd, sp, asof):
    """s4_events rule: latest cover-page shares (today's split basis) if 0.6-3x the latest weighted diluted shares,
    else weighted diluted. Returns (cover, wsh)."""
    cov = [x for x in Q.cover_shares(red_q, sp) if x[0] <= asof]
    wsh = sorted((v["ev"], v["wsh"]) for v in qd.values() if v.get("wsh") and v["ev"] <= asof)
    return (cov[-1][1] if cov else None), (wsh[-1][1] if wsh else None), (str(cov[-1][0]) if cov else "")


def pick_mcap(close, cover, wsh, nasdaq):
    """-> (mcap, source, spread). Primary: s4 rule. If cover and wsh disagree by > 1.3x and Nasdaq has a market cap,
    use the candidate closest to Nasdaq's (India step1 tie-break, impl)."""
    cands = {k: close * v for k, v in (("cover", cover), ("wsh", wsh)) if v}
    if not cands: return None, "", None
    spread = (max(cands.values()) / min(cands.values())) if len(cands) == 2 else None
    if cover and (not wsh or 0.6 <= cover / wsh <= 3): src = "cover"
    else: src = "wsh" if wsh else "cover"
    if spread and spread > 1.3 and nasdaq:
        src = min(cands, key=lambda k: abs(math.log(cands[k] / nasdaq))) + "+nasdaq_tiebreak"
        return cands[src.split("+")[0]], src, spread
    return cands[src], src, spread


# ---------------------------------------------------------------- P/E vs own history
def pe_rel(qd, px, asof):
    """Daily trailing P/E (close / TTM diluted EPS known strictly before the day; s4_events method) over the 5 years to
    as-of; days with TTM EPS <= 0 dropped. -> (pe_now, median_5y, years). Needs >= 3 years (checked by caller)."""
    evs = sorted((q["ev"], k) for k, q in qd.items())
    start = asof - dt.timedelta(days=5 * 365 + 2)
    p, L, pes, t_now = 0, None, [], None
    for day, close in zip(px["d"], px["c"]):
        while p < len(evs) and evs[p][0] < day:
            L = evs[p][1] if L is None else max(L, evs[p][1]); p += 1
        if day < start or L is None: continue
        e = [(qd.get(L - i) or {}).get("eps_a") for i in range(4)]
        t = sum(e) if all(x is not None for x in e) else None
        t_now = t
        if t and t > 0: pes.append((day, close / t))
    if not pes: return None, None, 0
    yrs = (pes[-1][0] - pes[0][0]).days / 365.25
    pe_now = px["c"][-1] / t_now if t_now and t_now > 0 else None
    return pe_now, st.median(x for _, x in pes), yrs


# ---------------------------------------------------------------- solvency (latest 10-K, s3_flags definitions)
def solvency(firm, asof):
    """S1-S5 on the latest 10-K filed within 15 months before as-of; same code paths as the US test (no float band)."""
    d = {"facts": firm["facts"], "filings": firm["filings"], "cik": firm["cik"], "name": firm.get("name"), "sic": firm.get("sic")}
    ks = [x for x in d["filings"] if x[0] in SF.KFORMS and x[1] and asof - dt.timedelta(days=457) <= D(x[1]) <= asof]
    if not ks: return {"why": "no 10-K in 15 months"}
    form, filed, rep, items, accn, doc = max(ks, key=lambda x: x[1])
    F = SF.Firm(d, asof)
    if rep: fy0 = D(rep)
    else:
        ends = [D(r[1]) for rows in d["facts"].values() for r in rows if r[3] == accn and not r[0]]
        if not ends: return {"why": "10-K has no XBRL facts"}
        fy0 = max(ends)
    fy1, fy2 = fy0 - dt.timedelta(days=365), fy0 - dt.timedelta(days=730)
    v = {c: F.get(c, fy0, accn)[0] for c in SF.CH}
    A = v["A"]
    if A is None or A <= 0: return {"why": "no total assets", "fy0": str(fy0)}
    std0, td0, _ = SF.debt(F, fy0, accn); std1, td1, _ = SF.debt(F, fy1, accn)
    div1 = F.get("DIV", fy1, accn)[0]; bb1 = F.get("BB", fy1, accn)[0]
    div2 = F.get("DIV", fy2, accn)[0]; bb2 = F.get("BB", fy2, accn)[0]
    E, OI, PTI, I, C, CFO = v["E"], v["OI"], v["PTI"], v["I"], v["C"], v["CFO"]
    CAPEX = v["CAPEX"] or 0; DIV = v["DIV"] or 0; BB = v["BB"] or 0; TS = v["TS"] or 0
    EBIT = OI if OI is not None else (PTI + (I or 0) if PTI is not None else None)
    FCF = CFO - CAPEX if CFO is not None else None
    big = lambda x: x is not None and abs(x) > 5 * A
    bad = {k for k, x in (("E", E), ("STD", std0), ("TD", td0), ("C", C), ("CFO", CFO), ("PAY", DIV + BB), ("I", I), ("EBIT", EBIT)) if big(x)}
    if E is None or "E" in bad: s1 = None
    else:
        pay3 = sum(x or 0 for x in (DIV, BB, div1, bb1, div2, bb2))
        s1 = int(E < 0 and not (FCF is not None and FCF > 0 and (TS + pay3) >= abs(E)))
    if EBIT is None or "EBIT" in bad or "I" in bad: s2 = None
    elif I is not None and I > 0: s2 = int(EBIT / I < 1.5)
    else: s2 = 0 if td0 < 0.05 * A else None
    if "STD" in bad: s3 = None
    elif std0 <= 0: s3 = 0
    elif C is None or CFO is None or "C" in bad or "CFO" in bad: s3 = None
    else: s3 = int(std0 > C + 0.5 * CFO)
    s4 = None if (FCF is None or "CFO" in bad or "TD" in bad or "PAY" in bad) else int((DIV + BB) > 0 and (DIV + BB) > FCF and td0 > td1)
    known = [x for x in (s1, s2, s3, s4) if x is not None]
    s5 = int(sum(known) >= 2) if len(known) >= 2 else None
    icr = EBIT / I if (EBIT is not None and I and I > 0) else None
    return {"fy0": str(fy0), "form": form, "filed": filed, "E": E, "EBIT": EBIT, "I": I, "icr": icr, "TD": td0,
            "S1": s1, "S2": s2, "S3": s3, "S4": s4, "S5": s5, "why": "ok"}


def restatements(firm, asof):
    """8-K item 4.02 filed in the 5 years to as-of (submissions 'recent' block; coverage start returned)."""
    fl = firm.get("filings") or []
    cut = str(asof.replace(year=asof.year - 5))
    hits = [x[1] for x in fl if x[0].startswith("8-K") and "4.02" in (x[3] or "") and x[1] >= cut]
    cov = min((x[1] for x in fl), default="")
    return sorted(hits), cov


def sector_tag(sic):
    if sic is None: return ""
    if 6000 <= sic <= 6199: return "LENDER"
    if 6200 <= sic <= 6799: return "FIN"
    if 4900 <= sic <= 4999: return "UTIL"
    return ""


# ---------------------------------------------------------------- main
def run(a):
    asof = D(a.asof)
    cands = list(csv.DictReader(open(os.path.join(a.work, "candidates.csv"))))
    try:
        import numpy as np
        from sd_channel import channel_z
    except Exception:
        np = channel_z = None
    rows, px_last, compact_q, compact_px = {}, [], [], []
    for c in cands:
        cik = int(c["cik"])
        R = {"cik": cik, "ticker": c["ticker"], "all_tickers": c["all_tickers"], "name": c["name"], "exchange": c["exchange"],
             "nasdaq_mcap": fnum(c["nasdaq_mcap"]), "nasdaq_sector": c["nasdaq_sector"], "nasdaq_industry": c["nasdaq_industry"],
             "country": c["nasdaq_country"], "nasdaq_last": fnum(c["nasdaq_last"]), "float_latest": fnum(c["float_latest"]), "fetched": c["fetch"] == "1",
             "flags": [], "all_reasons": [], "qg": {"status": "nodata"}, "mcap": None, "reason": None}
        rows[cik] = R
        if not R["fetched"]:
            R["reason"] = "EX_MCAP_PRE"; R["all_reasons"] = ["EX_MCAP_PRE"]; continue
        fp = os.path.join(a.work, "firms", f"{cik}.json")
        firm = json.load(open(fp)) if os.path.exists(fp) else {"missing": True}
        if firm.get("missing"): R["sec_missing"] = True; firm = {"facts": {}, "filings": [], "cik": cik}
        try: sic = int(firm.get("sic") or 0) or None
        except ValueError: sic = None
        R["sic"], R["sic_desc"] = sic, firm.get("sicDescription") or ""
        forms = Counter(x[0] for x in firm.get("filings") or [])
        R["fpi"] = bool((forms["20-F"] or forms["40-F"]) and not forms["10-Q"])
        R["state"] = firm.get("stateOfIncorporation") or ""
        px = load_px(os.path.join(a.work, "prices", c["ticker"] + ".json"))
        if px: px = {"d": [x for x in px["d"] if x <= asof], "c": px["c"][:len([x for x in px["d"] if x <= asof])], "sp": px["sp"]}
        R["_px"] = px if px and px["d"] else None
        sp = R["_px"]["sp"] if R["_px"] else []
        red_q = red_for_q(firm["facts"])
        qd = Q.build(red_q, sp)
        qd = {k: v for k, v in qd.items() if v["ev"] <= asof}
        R["_qd"] = qd
        R["qg"] = quality_gate(qd)
        if R["fpi"] and R["qg"]["status"] == "nodata": R["qg"]["nodata_why"] = "20-F/40-F filer (no quarterly SEC XBRL)"
        # periodic reports filed (submissions) whose period has no revenue+net income in companyfacts: an SEC API gap
        # an API gap = no fact of ANY fetched tag ends within 7 days of the filed period (a missing revenue tag is not a gap)
        have = {D(r[1]) for rows_ in firm["facts"].values() for r in rows_ if r[1] >= "2022-11-01"}
        gap = sorted({x[2] for x in firm.get("filings") or [] if x[0] in ("10-Q", "10-K") and x[2] and "2022-12-01" <= x[2] <= str(asof)
                      and not any(abs((D(x[2]) - h).days) <= 7 for h in have)})
        R["cf_gap"] = gap
        if gap and R["qg"]["status"] in ("nodata", "stale"):
            R["qg"]["nodata_why"] = (f"SEC companyfacts lacks {len(gap)} filed 10-Q/10-K period(s) ({gap[-1]} latest)"
                                     if R["qg"]["status"] == "nodata" or gap[-1] > R["qg"].get("last_qe", "") else R["qg"].get("nodata_why", ""))
        if R["_px"]:
            R["close"], R["close_date"] = R["_px"]["c"][-1], str(R["_px"]["d"][-1]); px_last.append(R["close_date"])
            cover, wsh, cov_date = shares_now(red_q, qd, sp, asof)
            R["cover_shares"], R["wsh"], R["cover_date"] = cover, wsh, cov_date
            R["mcap"], R["shares_src"], R["shares_spread"] = pick_mcap(R["close"], cover, wsh, R["nasdaq_mcap"])
            if R["fpi"] and R["nasdaq_mcap"]:   # ADR ratio unknown to us: cover shares are ordinary shares (impl)
                R["mcap"], R["shares_src"] = R["nasdaq_mcap"], "nasdaq (20-F/40-F filer, ADR ratio unknown)"
            elif R["mcap"] is None and R["nasdaq_mcap"]:   # no non-dimensional SEC share count (multi-class: V, BRK) (impl)
                R["mcap"], R["shares_src"] = R["nasdaq_mcap"], "nasdaq (no SEC share count)"
            if R["close_date"] < str(asof - dt.timedelta(days=10)): R["mcap"] = None; R["shares_src"] = "stale price"
        R["solv"] = solvency(firm, asof) if firm.get("filings") else {"why": "no filings"}
        R["restate"], R["filings_from"] = restatements(firm, asof)
        R["sector_tag"] = sector_tag(sic)
        # compact quarterly data for the repo (offline re-run + audit)
        for k in sorted(qd):
            if qd[k]["qe"] >= dt.date(2016, 1, 1):
                v = qd[k]
                compact_q.append([cik, str(v["qe"]), str(v["ev"]), v["rev"], v["np"], v["eps_a"], v["wsh"]])

    funnel = []
    alive = [k for k in rows]
    funnel.append(("Universe: SEC filers with a current ticker (one row per CIK)", len(alive), ""))

    def cut(code, pred, label):
        nonlocal alive
        keep = []
        for k in alive:
            if pred(rows[k]): rows[k]["reason"] = rows[k]["reason"] or code
            else: keep.append(k)
        alive = keep; funnel.append((label, len(alive), code))
    cut("EX_MCAP_PRE", lambda R: not R["fetched"], "Prefilter: Nasdaq mcap >= $0.7bn or float >= $0.5bn (else not fetched)")
    cut("EX_NO_PRICE", lambda R: R["mcap"] is None, "Price and share count available")
    cut("EX_MCAP_LT1BN", lambda R: R["mcap"] < MCAP_MIN, "Market cap >= $1bn")
    qmap = {"nodata": "EX_QG_NODATA", "stale": "EX_QG_STALE", "profit": "EX_QG_PROFIT", "ttm": "EX_QG_TTM", "rev": "EX_QG_REV"}
    for s_, lab in (("nodata", "Quality gate: 16 quarters of data"), ("stale", "Quality gate: latest quarter ends >= Jun-2026"),
                    ("profit", "Quality gate: profit in >= 10 of 12 quarters"), ("ttm", "Quality gate: TTM profit > 0"),
                    ("rev", "Quality gate: TTM revenue >= 1.3x 3 years earlier")):
        cut(qmap[s_], lambda R, s_=s_: R["qg"]["status"] == s_, lab)

    for k, R in rows.items():
        if not R["fetched"]: continue
        fl = []
        sv = R["solv"]; tested = R["sector_tag"] == ""
        if tested and sv.get("S1"): fl.append("S1")
        if tested and sv.get("S5"): fl.append("S5")
        if tested and sv.get("S2"): fl.append("ICR<1.5")
        if R["restate"]: fl.append("RESTATE")
        if R["sector_tag"]: fl.append(R["sector_tag"])
        if R["fpi"]: fl.append("FPI")
        R["pe_now"] = R["pe_med5"] = R["pe_rel"] = None; R["pe_years"] = 0
        if R["_px"] and (R["reason"] is None or a.all_metrics or R["reason"] in ("EX_QG_REV", "EX_QG_PROFIT", "EX_QG_TTM", "EX_QG_STALE")):
            pe_now, med, yrs = pe_rel(R["_qd"], R["_px"], asof)
            R["pe_now"], R["pe_med5"], R["pe_years"] = pe_now, med, yrs
            if pe_now and med and yrs >= 3:
                R["pe_rel"] = pe_now / med
                if R["pe_rel"] <= CHEAP_CUT: fl.append("CHEAP_VS_OWN")
        if R["_px"] and np is not None and R["reason"] is None:
            y = np.array(R["_px"]["c"], float)
            for mode in ("linear", "log"):
                z, _, _ = channel_z(y if mode == "linear" else np.log(y), CH_LEN)
                R["z_" + mode] = float(z[-1]) if len(z) and np.isfinite(z[-1]) else None
        R["flags"] = fl
        ar = []
        if R["mcap"] is None: ar.append("EX_NO_PRICE")
        elif R["mcap"] < MCAP_MIN: ar.append("EX_MCAP_LT1BN")
        q = R["qg"]
        ar += [qmap[f] for f in (q.get("fails") or ([q["status"]] if q["status"] != "ok" else []))]
        R["all_reasons"] = ar
        if R["_px"]:
            d0 = max(0, len(R["_px"]["d"]) - 2150)
            compact_px.append([R["ticker"], str(R["_px"]["d"][d0]), [str(x) for x in R["_px"]["d"][d0:]],
                               [float(f"{x:.6g}") for x in R["_px"]["c"][d0:]], [[str(a_), b] for a_, b in R["_px"]["sp"]]])
    meta = {"asof": str(asof), "price_dates": dict(Counter(px_last).most_common(4)),
            "last_qe_counts": dict(Counter(rows[k]["qg"].get("last_qe", "")[:7] for k in alive).most_common(6)),
            "s3_stats": dict(Q.STATS), "cheap_cut": CHEAP_CUT, "min_last_qe": str(MIN_LAST_QE)}
    return rows, alive, funnel, meta, compact_q, compact_px


BANDS = [(0, 1e9, "< $1bn"), (1e9, 5e9, "$1-5bn"), (5e9, 20e9, "$5-20bn"), (20e9, 100e9, "$20-100bn"), (100e9, 1e15, "$100bn+")]


def band(m):
    if m is None: return "unknown"
    for lo, hi, lab in BANDS:
        if lo <= m < hi: return lab


COLS = ["ticker", "cik", "name", "all_tickers", "exchange", "sic", "sic_desc", "nasdaq_sector", "nasdaq_industry", "country",
        "mcap_usd_bn", "mcap_band", "close", "close_date", "shares_src", "shares_spread", "cover_date", "nasdaq_mcap_usd_bn", "nasdaq_last",
        "last_qe", "rev_growth_3y_x", "rev_cagr_3y_pct", "profit_quarters_of_12", "ttm_net_income_usd_m", "ttm_revenue_usd_m",
        "solv_fy0", "icr", "S1", "S2", "S3", "S4", "S5", "restate_402_dates", "filings_from", "flags",
        "pe_ttm", "pe_med_5y", "pe_years", "pe_vs_own_median", "z_linear_2000d", "z_log_2000d", "reason", "all_reasons", "nodata_why", "companyfacts_missing_periods"]


def line(R):
    q, sv = R["qg"], R.get("solv") or {}
    rr = q.get("rev_ratio")
    b = lambda x: "" if x is None else int(x)
    return {"ticker": R["ticker"], "cik": R["cik"], "name": R["name"], "all_tickers": R["all_tickers"], "exchange": R["exchange"],
            "sic": R.get("sic") or "", "sic_desc": R.get("sic_desc", ""), "nasdaq_sector": R["nasdaq_sector"],
            "nasdaq_industry": R["nasdaq_industry"], "country": R["country"],
            "mcap_usd_bn": fmt(R["mcap"] / 1e9 if R["mcap"] else None, "{:.3f}"), "mcap_band": band(R["mcap"]) if R["fetched"] else "",
            "close": fmt(R.get("close"), "{:.2f}"), "close_date": R.get("close_date", ""), "shares_src": R.get("shares_src", ""),
            "shares_spread": fmt(R.get("shares_spread"), "{:.2f}"), "cover_date": R.get("cover_date", ""),
            "nasdaq_mcap_usd_bn": fmt(R["nasdaq_mcap"] / 1e9 if R["nasdaq_mcap"] else None, "{:.3f}"),
            "nasdaq_last": fmt(R.get("nasdaq_last"), "{:.2f}"), "last_qe": q.get("last_qe", ""), "rev_growth_3y_x": fmt(rr, "{:.2f}"),
            "rev_cagr_3y_pct": fmt((rr ** (1 / 3) - 1) * 100 if rr and rr > 0 else None),
            "profit_quarters_of_12": q.get("pos_q", ""), "ttm_net_income_usd_m": fmt(q["ttm_np"] / 1e6 if "ttm_np" in q else None, "{:.0f}"),
            "ttm_revenue_usd_m": fmt(q["ttm_rev"] / 1e6 if "ttm_rev" in q else None, "{:.0f}"),
            "solv_fy0": sv.get("fy0", ""), "icr": fmt(sv.get("icr"), "{:.2f}"), "S1": b(sv.get("S1")), "S2": b(sv.get("S2")),
            "S3": b(sv.get("S3")), "S4": b(sv.get("S4")), "S5": b(sv.get("S5")), "restate_402_dates": ";".join(R.get("restate") or []),
            "filings_from": R.get("filings_from", ""), "flags": ";".join(R["flags"]),
            "pe_ttm": fmt(R.get("pe_now")), "pe_med_5y": fmt(R.get("pe_med5")), "pe_years": fmt(R.get("pe_years")),
            "pe_vs_own_median": fmt(R.get("pe_rel"), "{:.2f}"), "z_linear_2000d": fmt(R.get("z_linear"), "{:+.2f}"),
            "z_log_2000d": fmt(R.get("z_log"), "{:+.2f}"), "reason": R["reason"] or "SHORTLIST",
            "all_reasons": ";".join(R["all_reasons"]), "nodata_why": q.get("nodata_why", ""),
            "companyfacts_missing_periods": ";".join(R.get("cf_gap") or [])}


def nodata_bucket(R):
    w = R["qg"].get("nodata_why") or ""
    if w.startswith("20-F"): return "20-F/40-F filer (no quarterly SEC XBRL)"
    if w.startswith("revenue tag incomplete"): return "revenue tag incomplete: TTM net income > TTM revenue (banks, REITs)"
    if w.startswith("SEC companyfacts"): return "SEC companyfacts lacks filed 10-Q/10-K periods (API gap)"
    if w.startswith("no quarterly"): return "no quarterly revenue + net income tags (banks, trusts, custom tags)"
    if R.get("sector_tag") == "LENDER": return "lender: revenue tags not usable"
    if w.startswith("only 0") or w.startswith("only 1 ") or w.startswith("only 2 "):
        return "revenue tag missing in recent quarters (pre-revenue biotech, banks, custom revenue tags)"
    return "fewer than 16 consecutive quarters (recent listing, spin-off, fiscal-year change, tag holes)"


def write(rows, alive, funnel, meta, a):
    os.makedirs(a.out_dir, exist_ok=True)
    al = set(alive)
    sl = sorted(alive, key=lambda k: -(rows[k]["mcap"] or 0))
    ex = sorted((k for k in rows if k not in al), key=lambda k: (rows[k]["reason"], -(rows[k]["mcap"] or rows[k]["nasdaq_mcap"] or 0)))
    for fn, ks in ((f"us_step1_shortlist_{a.tag}.csv", sl), (f"us_step1_excluded_{a.tag}.csv", ex)):
        with open(os.path.join(a.out_dir, fn), "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=COLS); w.writeheader()
            for k in ks: w.writerow(line(rows[k]))
    fetched = [k for k in rows if rows[k]["fetched"]]
    bands = {lab: {"universe_priced": sum(1 for k in fetched if band(rows[k]["mcap"]) == lab),
                   "shortlist": sum(1 for k in sl if band(rows[k]["mcap"]) == lab)} for _, _, lab in BANDS}
    summ = {"funnel": funnel, "meta": meta, "bands": bands,
            "all_reasons": dict(Counter(r for k in rows for r in rows[k]["all_reasons"]).most_common()),
            "flags_shortlist": dict(Counter(f for k in sl for f in rows[k]["flags"]).most_common()),
            "sector_shortlist": dict(Counter(rows[k]["nasdaq_sector"] or "unclassified" for k in sl).most_common()),
            "nodata_why": dict(Counter(nodata_bucket(rows[k]) for k in rows if rows[k]["reason"] == "EX_QG_NODATA").most_common()),
            "stale_why": dict(Counter("SEC companyfacts lacks recent filed 10-Q/10-K" if (rows[k]["qg"].get("nodata_why") or "").startswith("SEC")
                                      else "no recent periodic report in XBRL" for k in rows if rows[k]["reason"] == "EX_QG_STALE").most_common())}
    json.dump(summ, open(os.path.join(a.out_dir, f"us_step1_funnel_{a.tag}.json"), "w"), indent=1, default=str)
    return sl, ex, summ


RULES_MD = """| Step | Rule | Kind | Source (tested where?) |
|---|---|---|---|
| Universe | Every SEC filer in company_tickers_exchange.json (current ticker), one row per CIK, primary = first-listed ticker | universe | task definition |
| Prefilter | Fetched only if Nasdaq screener mcap >= $0.7bn on any ticker or latest cover-page public float >= $0.5bn | exclude (EX_MCAP_PRE) | impl, to avoid fetching ~5,000 small filers; a margin below the $1bn floor |
| Size | Market cap >= $1bn: Yahoo close 11-Dec-2026 x latest cover-page shares (split-adjusted to today); weighted diluted shares if cover is missing or outside 0.6-3x of them (quality_dip_us s4 rule); if the two disagree > 1.3x, the one closest to Nasdaq's market cap; 20-F/40-F filers use Nasdaq's market cap (ADR ratios) | exclude | task band; same share method as the US quality-dip backtest |
| Quality gate | 16 consecutive quarters with revenue and net income in SEC XBRL (first-filed values, derived Q4, unit fixes: quality_dip_us/s3_quarters.py) | exclude if missing (EX_QG_NODATA) | prereg_v1 s.2 needs 12 + 4 quarters |
| Quality gate | Latest quarter ends on/after 1-Jun-2026 | exclude | task ("latest quarter >= Jun-2026") |
| Quality gate | Net income > 0 in >= 10 of the last 12 quarters, and TTM net income > 0 | exclude | Quality dip prereg_v1 s.2 (tested in the US backtest) |
| Quality gate | TTM revenue >= 1.3x TTM revenue 3 years earlier (~9% CAGR) | exclude | Quality dip prereg_v1 s.2 |
| S1 | Negative equity, unless buyback-driven (FCF > 0 and treasury stock + 3 years of payouts >= the deficit); latest 10-K | flag: GRADED RED (look harder, size smaller) | solvency_flags_us.md: lift 2.31 [1.63, 3.11], 3.7% of winners; L24 |
| S5 | >= 2 of S1-S4 on the latest 10-K | flag: GRADED RED | solvency_flags_us.md: lift 2.37 [1.90, 2.86], 8.0% of winners; L24 |
| ICR<1.5 | EBIT / interest expense < 1.5x (S2) on the latest 10-K | flag: QUESTION / starter size | solvency_flags_us.md: lift 1.98 but cuts 27% of winners; L54: in the US blow-up model ICR<1.5 ranks risk (32-39% vs 9-12%) |
| CHEAP_VS_OWN | Trailing P/E / own 5-year median daily P/E <= 0.574 (needs >= 3 years of positive-TTM history) | flag: warning, needs a written reason | results_v3_predictable_earnings.md: US bottom tercile (cut 0.574) held earnings 30% vs 46% top |
| RESTATE | 8-K item 4.02 (non-reliance on earlier financials) in the last 5 years | flag: read why | H2b, hard_filters_test.md: graded on the Part A case set only (judgment-coded, not a systematic US test) |
| LENDER / FIN / UTIL | SIC 6000-6199 / 6200-6799 / 4900-4999 | flag: quality gate is crude; solvency flags not computed (the US solvency test excluded these sectors) | prereg_v1 and solvency_flags_us.md both excluded them; L41, L69 for lenders (India-tested) |
| FPI | Files 20-F / 40-F, no 10-Q | info (explains EX_QG_NODATA) | data availability |
| Channel z | Std-dev channel z, 2,000 daily bars, linear and log | **information only, never a filter** | user decision; tools/bench/sd_channel.py |

**Exclusions tested on US data: none qualified.** No US solvency flag met the HARD bar (lift >= 4) in solvency_flags_us.md, so all
of them are flags here, not exclusions. Insider-buying clusters (L14), 10-K text change / Lazy Prices (L29, L30) failed as signals and
are not used. **WAIT is omitted:** FEIN has no tested US earnings-miss (PEAD) rule (L34: the US avoid rule is uncalibrated); the India
WAIT rule is not transferred (L25: US and India rules do not transfer as-is). S3 (short-term funding gap, QUESTION) and S4 (no
signal) are computed in the CSV but not flagged."""


def write_md(rows, sl, ex, summ, a):
    L = ["# US step 1 shortlist (2026-12): US-listed SEC filers through FEIN's tested checks + the quality gate", "",
         "*Run 2026-12-12 by Claude (cloud subagent). Roadmap stages 1-2 (universe -> hard filters); feeds stage 4 (deep dives).*",
         "*This is a READING LIST for later study, not buy advice and not SEBI- or SEC-registered advice. Passing these filters says the",
         "company is not obviously broken by our tested rules; it says nothing about price or edge (L1, L73).*", "",
         "Code: `tools/universe/us_step1_fetch.py` (data), `tools/universe/us_step1_filter.py` (rules), `tools/universe/us_step1_spotcheck.py`.",
         f"Files: `us_step1_shortlist_{a.tag}.csv`, `us_step1_excluded_{a.tag}.csv` (reason + every failed check), `us_step1_funnel_{a.tag}.json`,",
         "`data_us/` (compact quarterly data + prices for audit/re-use). Mirrors the India step 1 (`step1_shortlist_2026-12.md`).", "",
         "## 1. Data and how fresh it is", "", "DATA_PLACEHOLDER", "",
         "## 2. Rules used (only rules FEIN has already tested, unless marked)", "", RULES_MD, "",
         "## 3. Funnel", "", "| Step | Companies left | Removed | Reason code |", "|---|---|---|---|"]
    prev = None
    for name, n, code in summ["funnel"]:
        L.append(f"| {name} | {n:,} | {'' if prev is None else f'{prev - n:,}'} | {code} |"); prev = n
    L += ["", f"**Shortlist: {len(sl)} companies.**", "", "### Market-cap bands (fetched and priced companies)", "",
          "| Band | Priced universe | Shortlist |", "|---|---|---|"]
    for _, _, lab in BANDS:
        b = summ["bands"][lab]; L.append(f"| {lab} | {b['universe_priced']:,} | {b['shortlist']} |")
    L += ["", "### Every check each excluded company fails (a company can fail several; the funnel counts the first)", "",
          "| Check | Companies failing |", "|---|---|"]
    for k, v in summ["all_reasons"].items(): L.append(f"| {k} | {v:,} |")
    L += ["", "### Why data was missing (EX_QG_NODATA, not a failure)", "", "| Sub-reason | Companies |", "|---|---|"]
    for k, v in summ["nodata_why"].items(): L.append(f"| {k} | {v} |")
    L += ["", "## 4. Shortlist by sector (Nasdaq screener sector) and cap band", "",
          "| Sector | Companies | $1-5bn | $5-20bn | $20-100bn | $100bn+ |", "|---|---|---|---|---|---|"]
    sec = Counter(rows[k]["nasdaq_sector"] or "unclassified" for k in sl)
    for s_, v in sec.most_common():
        bc = Counter(band(rows[k]["mcap"]) for k in sl if (rows[k]["nasdaq_sector"] or "unclassified") == s_)
        L.append(f"| {s_} | {v} | " + " | ".join(str(bc.get(l_, 0)) for l_ in ("$1-5bn", "$5-20bn", "$20-100bn", "$100bn+")) + " |")
    fc = Counter(f for k in sl for f in rows[k]["flags"])
    nflag = sum(1 for k in sl if rows[k]["flags"])
    L += ["", "## 5. Flags on the shortlist", "", f"{nflag} of {len(sl)} shortlisted companies carry at least one flag; "
          f"{len(sl) - nflag} carry none.", "", "| Flag | Companies | What it means |", "|---|---|---|"]
    mean = {"S1": "negative equity not explained by buybacks: graded red, look harder, size smaller",
            "S5": ">= 2 solvency flags: graded red", "ICR<1.5": "interest cover < 1.5x: question, starter size only",
            "CHEAP_VS_OWN": "P/E <= 0.574x own 5-y median: say why the market is wrong (v3 US)",
            "RESTATE": "8-K 4.02 restatement in 5 years: read why", "LENDER": "bank/lender: use lender rules, gate is crude",
            "FIN": "other financial (insurer, broker, REIT, asset manager): gate is crude, solvency flags not computed",
            "UTIL": "utility: solvency flags not computed (untested sector)", "FPI": "foreign private issuer"}
    for k, v in fc.most_common(): L.append(f"| {k} | {v} | {mean.get(k, '')} |")
    pk = sum(1 for k in sl if rows[k]["pe_rel"] is not None)
    L += ["", f"P/E vs own 5-year median is known for {pk} of {len(sl)} (needs >= 3 years of positive-TTM history).", "",
          "## 6. Shortlist (sorted by market cap)", "",
          "Rev x3y = TTM revenue / TTM revenue 3 years earlier. Profit q = quarters with net income > 0 of the last 12. ICR = EBIT / interest",
          "(latest 10-K; blank = no interest expense or not computed). P/E rel = trailing P/E / own 5-y median. z lin / z log = std-dev",
          "channel (2,000 days), information only.", "",
          "| # | Ticker | Name | Sector | Mcap $bn | Rev x3y | Profit q | ICR | Flags | P/E | P/E rel | z lin | z log |",
          "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for i, k in enumerate(sl, 1):
        R = rows[k]; q = R["qg"]
        L.append(f"| {i} | {R['ticker']} | {(R['name'] or '')[:32]} | {R['nasdaq_sector'] or (R.get('sic_desc') or '')[:24]} | "
                 f"{fmt(R['mcap'] / 1e9, '{:,.1f}')} | {fmt(q.get('rev_ratio'), '{:.2f}')} | {q.get('pos_q', '')} | "
                 f"{fmt((R.get('solv') or {}).get('icr'), '{:.1f}')} | {' '.join(R['flags'])} | {fmt(R['pe_now'], '{:.1f}')} | "
                 f"{fmt(R['pe_rel'], '{:.2f}')} | {fmt(R.get('z_linear'), '{:+.1f}')} | {fmt(R.get('z_log'), '{:+.1f}')} |")
    L += ["", "## 7. Spot checks", "", "SPOTCHECK_PLACEHOLDER", "", "## 8. Limits and data gaps", "", "LIMITS_PLACEHOLDER", ""]
    fn = os.path.join(a.out_dir, f"us_step1_shortlist_{a.tag}.md")
    old = open(fn).read() if os.path.exists(fn) else ""
    txt = "\n".join(L)
    for ph, key in (("DATA_PLACEHOLDER", "## 1. Data and how fresh it is"), ("SPOTCHECK_PLACEHOLDER", "## 7. Spot checks"),
                    ("LIMITS_PLACEHOLDER", "## 8. Limits and data gaps")):   # keep hand-written sections on re-runs
        if key in old and ph not in old.split(key, 1)[1][:200]:
            txt = txt.replace(ph, old.split(key, 1)[1].split("\n## ", 1)[0].strip("\n"))
    open(fn, "w").write(txt)


def write_compact(out, compact_q, compact_px, cands_src):
    os.makedirs(out, exist_ok=True)
    gz = lambda fn: io.TextIOWrapper(gzip.GzipFile(os.path.join(out, fn), "wb", mtime=0), newline="")  # stable bytes on re-runs
    with gz("quarters.csv.gz") as f:
        w = csv.writer(f); w.writerow(["cik", "qe", "known", "revenue", "net_income", "eps_diluted_adj", "wsh_diluted_adj"]); w.writerows(compact_q)
    with gz("prices.jsonl.gz") as f:
        for r in compact_px: f.write(json.dumps({"t": r[0], "d": r[2], "c": r[3], "sp": r[4]}, separators=(",", ":")) + "\n")


def selftest():
    # quality gate on a synthetic 16-quarter series
    qd = {k: {"qe": dt.date(2022, 9, 30) + dt.timedelta(days=91 * (k - 100)), "ev": dt.date(2020, 1, 1), "rev": 100 + 5 * (k - 100),
              "np": 10 if k != 110 else -1, "eps_a": 1.0, "wsh": 10} for k in range(100, 116)}
    g = quality_gate(qd)
    assert g["pos_q"] == 11 and g["status"] == "ok" and abs(g["rev_ratio"] - (sum(100 + 5 * i for i in range(12, 16)) / sum(100 + 5 * i for i in range(4)))) < 1e-9, g
    qd[105]["rev"] = None
    assert quality_gate(qd)["status"] == "nodata"
    m, src, spr = pick_mcap(10.0, 1e8, 1e8 * 1.1, None); assert src == "cover" and m == 1e9
    m, src, spr = pick_mcap(10.0, 1e7, 1e8, 1.0e9); assert src.startswith("wsh"), src
    print("selftest ok")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("work", nargs="?"); ap.add_argument("--asof", default="2026-12-12")
    ap.add_argument("--out-dir", default=os.path.join(ROOT, "research_notes", "Universe")); ap.add_argument("--tag", default="2026-12")
    ap.add_argument("--all-metrics", action="store_true"); ap.add_argument("--compact-out", default="")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest: selftest(); sys.exit()
    rows, alive, funnel, meta, cq, cpx = run(a)
    sl, ex, summ = write(rows, alive, funnel, meta, a)
    write_md(rows, sl, ex, summ, a)
    if a.compact_out: write_compact(a.compact_out, cq, cpx, None)
    for n, c, code in funnel: print(f"{c:6d}  {n}  {code}")
    print(json.dumps({k: summ[k] for k in ("bands", "flags_shortlist", "sector_shortlist", "nodata_why", "meta")}, indent=1, default=str))
