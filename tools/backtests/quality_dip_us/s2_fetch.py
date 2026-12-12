#!/usr/bin/env python3
"""Quality-dip US, step 2: walk the shuffled CIK list (s1) until 600 usable companies.
Per CIK: SEC submissions (SIC, current ticker) -> skip SIC 6000-6799 / 4900-4999 and firms with no current ticker ->
companyfacts reduced to the needed tags (facts/<CIK>.json) -> Yahoo v8 daily prices from 2006 (prices/<TICKER>.json).
Usable = >= 8 quarters with revenue, >= 300 price days, and market cap (cover shares x split-adjusted close, s3/s4
method) inside $2bn-$1tn on at least one trading day 2012-01-01..2025-06-30 (impl, mirrors India deviation 3).
Writes walk.tsv (cik, ticker, status) incrementally; resumable. Also fetches ^GSPC.
Stops (exit 3) if SEC or Yahoo blocks/rate-limits hard.  Usage: python3 s2_fetch.py WORKDIR [target=600]"""
import bisect, datetime as dt, json, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import Blocked, sec_get, yahoo
import s3_quarters as Q

W = sys.argv[1]
TARGET = int(sys.argv[2]) if len(sys.argv) > 2 else 600
os.makedirs(os.path.join(W, "facts"), exist_ok=True)


def load_px(path):
    j = json.load(open(path))
    if j.get("missing"): return None
    r = j["chart"]["result"][0]
    cl = r["indicators"]["quote"][0]["close"]
    sp = sorted((dt.date.fromtimestamp(int(k)), v["numerator"] / v["denominator"])
                for k, v in (r.get("events", {}).get("splits") or {}).items())
    d, c = [], []
    for t, x in zip(r.get("timestamp") or [], cl):
        if x is None or x <= 0: continue
        dd = dt.date.fromtimestamp(t)
        if d and dd <= d[-1]: continue
        d.append(dd); c.append(x)
    return {"d": d, "c": c, "sp": sp} if len(d) >= 300 else None


def mcap_series_ok(px, sh):
    """Any trading day 2012-01-01..2025-06-30 with mcap in $2bn-$1tn (shares known strictly before the day)."""
    fd = [x[0] for x in sh]
    for i, day in enumerate(px["d"]):
        if not (dt.date(2012, 1, 1) <= day <= dt.date(2025, 6, 30)): continue
        k = bisect.bisect_left(fd, day) - 1
        if k >= 0 and 2e9 <= px["c"][i] * sh[k][1] <= 1e12: return True
    return False


def shares_for_mcap(red, px):
    """Cover-page shares (today's basis); where missing, weighted diluted shares from the quarterly series."""
    sh = Q.cover_shares(red, px["sp"])
    if sh: return sh
    q = Q.build(red, px["sp"])
    return sorted((v["ev"], v["wsh"]) for v in q.values() if v.get("wsh"))


def main():
    walk_fn = os.path.join(W, "walk.tsv")
    done = {}
    if os.path.exists(walk_fn):
        for l in open(walk_fn).read().splitlines():
            c, t, s = l.split("\t"); done[c] = (t, s)
    yahoo("^GSPC", os.path.join(W, "prices", "^GSPC.json"))
    n_use = sum(1 for t, s in done.values() if s == "usable")
    ciks = open(os.path.join(W, "sample.txt")).read().split()
    out = open(walk_fn, "a"); t0 = time.time(); n_new = 0
    try:
        for cik in ciks:
            if n_use >= TARGET: break
            if cik in done: continue
            sub = sec_get(f"https://data.sec.gov/submissions/CIK{int(cik):010d}.json")
            status, tick = None, ""
            if not sub: status = "no_submissions"
            else:
                try: sic = int(sub.get("sic") or 0)
                except ValueError: sic = 0
                ticks = [t for t in (sub.get("tickers") or []) if t]
                tick = ticks[0].replace(".", "-").replace("/", "-") if ticks else ""
                if 6000 <= sic <= 6799 or 4900 <= sic <= 4999: status = "sic_excluded"
                elif not tick: status = "no_current_ticker"
            if status is None:
                fp = os.path.join(W, "facts", cik + ".json")
                if not os.path.exists(fp):
                    cf = sec_get(f"https://data.sec.gov/api/xbrl/companyfacts/CIK{int(cik):010d}.json")
                    red = Q.reduce_facts(cf); red["_meta"] = {"sic": sic, "ticker": tick, "name": sub.get("name")}
                    json.dump(red, open(fp, "w"))
                red = json.load(open(fp))
                q0 = Q.build(red, [])
                if sum(1 for v in q0.values() if v["rev"] is not None) < 8: status = "no_quarterly_facts"
            if status is None:
                pp = os.path.join(W, "prices", tick + ".json")
                yahoo(tick, pp)
                px = load_px(pp)
                if not px: status = "no_prices"
                else:
                    sh = shares_for_mcap(red, px)
                    if not sh: status = "no_shares"
                    elif not mcap_series_ok(px, sh): status = "mcap_never_in_band"
                    else: status = "usable"; n_use += 1
            out.write(f"{cik}\t{tick}\t{status}\n"); out.flush(); n_new += 1
            if n_new % 25 == 0:
                print(f"{time.strftime('%H:%M:%S')} walked {len(done) + n_new} usable {n_use} "
                      f"({(time.time() - t0) / n_new:.1f}s/firm)", flush=True)
    except Blocked as e:
        print("BLOCKED - stopping, do not work around:", e, flush=True); sys.exit(3)
    print(f"done: walked {len(done) + n_new}, usable {n_use}", flush=True)


if __name__ == "__main__":
    main()
