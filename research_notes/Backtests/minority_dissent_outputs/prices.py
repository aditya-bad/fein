#!/usr/bin/env python3
"""Minority-dissent test - public daily prices for the secondary event study.

    python3 -I research_notes/Backtests/minority_dissent_outputs/prices.py

Yahoo v8 chart API (same call as tools/backtests/india_pead/s2_prices.py, plus dividend events so adjclose is a
total-return series): ^CRSLDX (Nifty 500) and every frame company as NSE symbol .NS, else BSE code .BO.
>= 1.1 s between calls; cached in ~/fein-data/votes/prices/. Delisted names without Yahoo data fall back (in
analyse.py) to the panel's own Screener price series (chart.json in the solvency build cache, env BT_SOLV_IN).
Writes price_map.csv (which ticker was used per company)."""
import csv, json, os, sys, time, urllib.error, urllib.parse, urllib.request

OUT = os.path.dirname(os.path.abspath(__file__))
P = os.path.expanduser("~/fein-data/votes/prices")
SOLV = os.environ.get("BT_SOLV_IN", "/tmp/claude-0/-home-user-fein/5b06430f-c120-564f-b9b0-6102d4d6d193/scratchpad/bt_solv_in")
UA = {"User-Agent": "Mozilla/5.0"}


def fetch(t):
    u = ("https://query1.finance.yahoo.com/v8/finance/chart/" + urllib.parse.quote(t) +
         "?period1=1483228800&period2=1796000000&interval=1d&events=div%2Csplit&includeAdjustedClose=true")
    for i in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=30) as r:
                return json.loads(r.read())
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return {"missing": True}
            time.sleep(5 * 2 ** i)
        except Exception:
            time.sleep(5 * 2 ** i)
    return None


def get(t):
    fn = os.path.join(P, t.replace("/", "_").replace("^", "IDX_") + ".json")
    if os.path.exists(fn):
        return json.load(open(fn))
    t0 = time.time()
    j = fetch(t)
    if j is not None:
        json.dump(j, open(fn, "w"))
    time.sleep(max(0, 1.1 - (time.time() - t0)))
    return j


def ok(j):
    try:
        r = j["chart"]["result"][0]
        return len(r.get("timestamp") or []) > 200
    except (KeyError, TypeError, IndexError):
        return False


def main():
    os.makedirs(P, exist_ok=True)
    meta = {r["key"]: r for r in csv.DictReader(open(os.path.join(SOLV, "frame.csv")))}
    seen, rows = set(), []
    assert ok(get("^CRSLDX")), "no Nifty 500 series"
    for r in csv.DictReader(open(os.path.join(OUT, "frame.csv"))):
        if r["key"] in seen:
            continue
        seen.add(r["key"])
        m = meta.get(r["key"], {})
        used = ""
        for t in ([m["nse_symbol"] + ".NS"] if m.get("nse_symbol") else []) + \
                 ([(m.get("bse_code") or r["scrip"]) + ".BO"] if (m.get("bse_code") or r["scrip"]) else []):
            if ok(get(t)):
                used = t
                break
        rows.append({"key": r["key"], "name": r["name"], "slug": r["slug"], "yahoo": used})
        print(r["name"], used or "-", flush=True)
    with open(os.path.join(OUT, "price_map.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    print(sum(bool(r["yahoo"]) for r in rows), "/", len(rows), "with Yahoo data")


if __name__ == "__main__":
    main()
