#!/usr/bin/env python3
"""US step 1 spot check: compare shortlisted / excluded rows with a second source (Nasdaq.com company financials,
api.nasdaq.com/api/company/<T>/financials, quarterly = last 4 quarters, annual = last 4 fiscal years; browser UA, 2 s apart).
Claude (cloud subagent), 12-Dec-2026. Seeded draw: 5 shortlisted + 5 excluded by the quality gate (size exclusions are
mechanical and left out), seed 20261212. Usage:
  python3 tools/universe/us_step1_spotcheck.py research_notes/Universe [--tag 2026-12] [--cache DIR] [--extra T1 T2]"""
import argparse, csv, json, os, random, time, urllib.request

UA = "Mozilla/5.0 (X11; Linux x86_64)"


def money(s):
    s = (s or "").replace("$", "").replace(",", "").strip()
    if s in ("", "--"): return None
    neg = s.startswith("(") or s.startswith("-")
    v = float(s.strip("()-"))
    return -v if neg else v


def fetch(t, freq, cache):
    fp = os.path.join(cache, f"{t}_{freq}.json")
    if os.path.exists(fp): return json.load(open(fp))
    time.sleep(2)
    req = urllib.request.Request(f"https://api.nasdaq.com/api/company/{t}/financials?frequency={freq}", headers={"User-Agent": UA})
    j = json.load(urllib.request.urlopen(req, timeout=40))
    json.dump(j, open(fp, "w"))
    return j


def table(j):
    t = ((j or {}).get("data") or {}).get("incomeStatementTable") or {}
    hd = t.get("headers") or {}
    cols = [k for k in sorted(hd) if k != "value1"]
    out = {"periods": [hd[k] for k in cols]}
    for r in t.get("rows") or []:
        out[r["value1"]] = [money(r.get(k)) for k in cols]
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("dir"); ap.add_argument("--tag", default="2026-12"); ap.add_argument("--cache", default="")
    ap.add_argument("--extra", nargs="*", default=[])
    a = ap.parse_args()
    cache = a.cache or os.path.join(a.dir, "data_us", "spotcheck_nasdaq"); os.makedirs(cache, exist_ok=True)
    sl = list(csv.DictReader(open(os.path.join(a.dir, f"us_step1_shortlist_{a.tag}.csv"))))
    ex = [r for r in csv.DictReader(open(os.path.join(a.dir, f"us_step1_excluded_{a.tag}.csv"))) if r["reason"].startswith("EX_QG")]
    rnd = random.Random(20261212)
    pick = [("shortlist", r) for r in rnd.sample(sl, 5)] + [("excluded", r) for r in rnd.sample(ex, 5)]
    allr = {r["ticker"]: r for r in sl + ex}
    pick += [("extra", allr[t]) for t in a.extra if t in allr]
    out = []
    for grp, r in pick:
        t = r["ticker"]
        try:
            q = table(fetch(t, 2, cache)); y = table(fetch(t, 1, cache))
        except Exception as e:
            out.append({"group": grp, "ticker": t, "error": str(e)[:80]}); continue
        rev = q.get("Total Revenue") or []; ni = q.get("Net Income") or []
        n_ok = lambda xs: len([x for x in xs if x is not None]) == 4
        ttm_rev = sum(rev) / 1e3 if n_ok(rev) else None          # Nasdaq values are in $ thousands
        ttm_ni = sum(ni) / 1e3 if n_ok(ni) else None
        yrev = y.get("Total Revenue") or []
        g3 = (yrev[0] / yrev[3]) if len(yrev) == 4 and yrev[0] and yrev[3] else None
        ours_rev, ours_ni = (float(r[k]) if r[k] else None for k in ("ttm_revenue_usd_m", "ttm_net_income_usd_m"))
        d = lambda o, s: None if (o is None or s is None or s == 0) else (o / s - 1) * 100
        out.append({"group": grp, "ticker": t, "name": r["name"][:30], "reason": r["reason"], "flags": r["flags"],
                    "ours_last_qe": r["last_qe"], "nasdaq_last_q": (q.get("periods") or [""])[0],
                    "ours_ttm_rev_m": ours_rev, "nasdaq_ttm_rev_m": ttm_rev, "rev_diff_pct": d(ours_rev, ttm_rev),
                    "ours_ttm_ni_m": ours_ni, "nasdaq_ttm_ni_m": ttm_ni, "ni_diff_pct": d(ours_ni, ttm_ni),
                    "nasdaq_profit_q_of_4": sum(1 for x in ni if x is not None and x > 0) if ni else None,
                    "ours_rev_x3y_ttm": r["rev_growth_3y_x"], "nasdaq_rev_x3y_fy": None if g3 is None else round(g3, 2),
                    "nasdaq_fy": " -> ".join(y.get("periods", [])[3:4] + y.get("periods", [])[0:1]),
                    "ours_mcap_bn": r["mcap_usd_bn"], "nasdaq_mcap_bn": r["nasdaq_mcap_usd_bn"],
                    "ours_close": r["close"], "nasdaq_last": r.get("nasdaq_last", "")})
    fn = os.path.join(a.dir, f"us_step1_spotcheck_{a.tag}.json")
    json.dump(out, open(fn, "w"), indent=1)
    for o in out: print(json.dumps(o))


if __name__ == "__main__":
    main()
