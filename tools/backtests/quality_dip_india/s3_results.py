#!/usr/bin/env python3
"""Quality-dip India, step 3: quarterly STANDALONE results (EPS, revenue, net profit, paid-up capital, face value,
filing timestamp) for symbols in sample.txt, walked IN ORDER until 600 usable companies (prereg_v1 section 1).

Reuse: all fetching/parsing helpers come from tools/backtests/india_pead/s3_results.py (NSE results list, XBRL,
detail API, 2025 Integrated Filing; same rate limits: API host >= 1.0 s, archive host >= 0.5 s). PEAD v1's cached
per-symbol files (and PEAD v2's standalone XBRL rows, same parser) (same fetcher, same fields) are reused when their status is 'ok'.
Changes vs PEAD's do_symbol: the market-cap pre-filter is the prereg band Rs 1,000-2,00,000 cr, checked over the
event window 2019-01-01 .. 2025-06-30.

'Usable' company = results status ok AND split-adjusted Yahoo prices present AND point-in-time mcap (latest pre-2025
filing's shares x unadjusted close; refined per event later) touches Rs 1,000-2,00,000 cr in the event window.
Cheap skip (saves NSE calls, cannot drop a usable firm except after a large buyback/reverse split): if current shares
(fein.sqlite pledges.total_shares, Dec-2026 snapshot) x unadjusted close never exceeds Rs 700 cr in the window,
the symbol is marked 'skip_small' without NSE calls (shares rarely shrink, so this over-estimates past mcap).
Usage: python3 s3_results.py WORKDIR PEAD_V1_RESULTS_DIR FEIN_SQLITE [PEAD_V2_RESULTS_DIR]   -> WORKDIR/results/<SYM>.json, WORKDIR/walk.tsv
PEAD v1 'out_of_range' files are NOT trusted (some had lakh/rupee share-count errors, e.g. RCF) and are re-fetched.
Share count sanity: if the filing-implied share count differs from the current count by >= 30x, it is rescaled by
the nearest power of 10 (lakh/rupee unit slips).
If NSE answers with HTML/403 repeatedly the run stops (no work-arounds)."""
import concurrent.futures as cf, datetime as dt, json, os, shutil, sqlite3, sys, time
W, V1, DB = sys.argv[1], sys.argv[2], sys.argv[3]
V2 = sys.argv[4] if len(sys.argv) > 4 else None   # PEAD v2 per-symbol cache: its standalone XBRL rows are reused
sys.argv = [sys.argv[0], W]                       # india_pead/s3_results reads argv[1] as its work dir at import
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "india_pead"))
import s3_results as P3                            # noqa: E402  (get, api, parse_xbrl, parse_detail, pd, xbrl_date, load_prices)

OUT = os.path.join(W, "results"); os.makedirs(OUT, exist_ok=True)
LO, HI = 1000.0, 200000.0
W0, W1 = dt.date(2019, 1, 1), dt.date(2025, 6, 30)
TARGET = 600
cur_sh = dict(sqlite3.connect(DB).execute("select symbol,total_shares from pledges where total_shares>0").fetchall())


def touches(px, sh):
    mc = [c * sh / 1e7 for d, c in px if W0 <= d <= W1]
    return bool(mc) and max(mc) >= LO and min(mc) <= HI, (min(mc) if mc else None), (max(mc) if mc else None)


def unit_fix(sh, sym):
    c = cur_sh.get(sym)
    if sh and c:
        import math
        r = sh / c
        if r >= 30 or r <= 1 / 30: return sh / 10 ** round(math.log10(r))
    return sh


def shares_latest(q):
    for r in sorted(q, key=lambda r: r["qe"], reverse=True):
        if r["qe"] < "2025-01-01" and r.get("pdup") and r.get("face"):
            return r["pdup"] * r.get("unit", 1.0) / r["face"]
    for r in sorted(q, key=lambda r: r["qe"], reverse=True):
        if r.get("pdup") and r.get("face"): return r["pdup"] * r.get("unit", 1.0) / r["face"]
    return None


def fetch_symbol(sym, ex_api, ex_arc):
    """PEAD do_symbol without its market-cap pre-filter (prefilter applied by the caller)."""
    lst = P3.api("corporates-financial-results", index="equities", symbol=sym, period="Quarterly")
    if not isinstance(lst, list): return {"symbol": sym, "status": "no_list"}
    best = {}
    for x in lst:
        if x.get("consolidated") != "Non-Consolidated" or x.get("period") != "Quarterly": continue
        qe = P3.pd(x.get("toDate"))
        if not qe or qe.date() < dt.date(2015, 3, 31): continue
        cands = [d for d in (P3.pd(x.get("broadCastDate")), P3.pd(x.get("filingDate")), P3.xbrl_date(x.get("xbrl"))) if d]
        if not cands: continue
        ev = min(cands)
        if ev.date() < qe.date(): continue
        k = qe.date()
        if k not in best or ev < best[k][0]: best[k] = (ev, x)
    integ = P3.api("integrated-filing-results", index="equities", symbol=sym, type="Integrated Filing- Financials")
    ib = {}
    for x in (integ or {}).get("data", []) if isinstance(integ, dict) else []:
        if x.get("consolidated") != "Standalone" or not x.get("xbrl"): continue
        qe = P3.pd(x.get("qe_Date"))
        if not qe or qe.date() < dt.date(2025, 1, 1) or qe.date() > dt.date(2025, 12, 31): continue
        ev = P3.pd(x.get("broadcast_Date")) or P3.pd(x.get("creation_Date")) or P3.xbrl_date(x["xbrl"])
        if not ev: continue
        k = qe.date()
        if k not in ib or ev < ib[k][0]: ib[k] = (ev, x)
    if not best and not ib: return {"symbol": sym, "status": "no_quarters"}

    v2 = {}
    if V2 and os.path.exists(os.path.join(V2, sym + ".json")):
        v2 = json.load(open(os.path.join(V2, sym + ".json"))).get("q") or {}

    def one(k, ev, x, kind):
        r2 = v2.get(f"{k}|S")
        if r2 and r2.get("src") == "xbrl" and (r2.get("eps") is not None or kind == "integ"):
            return {f: r2.get(f) for f in ("eps", "rev", "np", "pdup", "face", "unit", "nq")} | {"src": "xbrl", "reuse": "v2"}
        if kind == "integ" or (x.get("xbrl") or "").endswith(".xml"):
            b = P3.get(x["xbrl"], "arc", binary=True)
            if b:
                r = P3.parse_xbrl(b, k); r["src"] = "xbrl"
                if r["eps"] is not None or kind == "integ": return r
        if kind == "integ": return {"src": "none"}
        d = P3.api("corporates-financial-results-data", index="equities", params=x["params"], seq_id=x["seqNumber"],
                   industry=x.get("industry") or "-", frOldNewFlag=x.get("oldNewFlag") or "", ind=x.get("reInd") or "",
                   format=x.get("format") or "")
        r = P3.parse_detail(d); r["src"] = "detail"; return r
    futs = {}
    for k, (ev, x) in best.items():
        futs[k] = (ex_arc if (x.get("xbrl") or "").endswith(".xml") else ex_api).submit(one, k, ev, x, "old")
    for k, (ev, x) in ib.items():
        if k not in best: futs[k] = ex_arc.submit(one, k, ev, x, "integ")
    rows = {}
    for k, f in futs.items():
        try: rows[k] = f.result()
        except Exception as e: rows[k] = {"src": "error", "err": str(e)[:100]}
    q = [dict(rows[k], qe=str(k), event=(best.get(k) or ib.get(k))[0].strftime("%Y-%m-%d %H:%M:%S")) for k in sorted(rows)]
    return {"symbol": sym, "status": "ok", "quarters": q}


if __name__ == "__main__":
    syms = open(os.path.join(W, "sample.txt")).read().split()
    ex_api, ex_arc = cf.ThreadPoolExecutor(1), cf.ThreadPoolExecutor(1)
    walk = open(os.path.join(W, "walk.tsv"), "w")
    usable, fails = 0, 0
    for i, s in enumerate(syms):
        if usable >= TARGET: break
        t0 = time.time(); fn = os.path.join(OUT, s + ".json")
        while not os.path.exists(os.path.join(W, "prices", s + ".json")) and \
                "done" not in open(os.path.join(W, "s2.log")).read():
            time.sleep(2)                          # step 2 still downloading this symbol's prices
        px = P3.load_prices(s)
        if not px or len(px) < 250:
            st = "no_prices"
        else:
            if not os.path.exists(fn):
                v1 = os.path.join(V1, s + ".json")
                if os.path.exists(v1) and json.load(open(v1)).get("status") == "ok":
                    shutil.copy(v1, fn)
                elif s in cur_sh and (touches(px, cur_sh[s])[2] or 0) < 700:
                    json.dump({"symbol": s, "status": "skip_small"}, open(fn, "w"))
                else:
                    j = fetch_symbol(s, ex_api, ex_arc)
                    if j["status"] == "no_list": fails += 1
                    else: fails = 0
                    json.dump(j, open(fn, "w"))
                    if fails >= 5:
                        print("STOP: 5 consecutive empty NSE answers (possible block)", flush=True); break
            j = json.load(open(fn))
            st = j["status"]
            if st == "ok":
                sh = unit_fix(shares_latest(j["quarters"]), s)
                if not sh: st = "no_shares"
                else:
                    ok, mn, mx = touches(px, sh)
                    st = "usable" if ok else "out_of_range"
        if st == "usable": usable += 1
        walk.write(f"{i}\t{s}\t{st}\n"); walk.flush()
        print(i, s, st, usable, f"{time.time() - t0:.0f}s", flush=True)
    print("done; usable", usable, flush=True)
