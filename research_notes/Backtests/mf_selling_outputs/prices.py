#!/usr/bin/env python3
"""MF-selling test (mf_selling_prereg.md) - daily prices for the band and the outcome. Fetch only; computes no returns.

    FEIN_DATA=~/fein-data python3 -I research_notes/Backtests/mf_selling_outputs/prices.py [--limit N]

Yahoo v8 chart API, same call as minority_dissent_outputs/prices.py: quote 'close' is split-adjusted (the prereg's price
basis, price return), and split events give the factors to rebuild the raw close for the band. ^CRSLDX + every universe
symbol as .NS. >= 1.1 s between calls; cached in $FEIN_DATA/prices/ (reuses ~/fein-data/votes/prices files if present).
Writes $FEIN_DATA/mf_price_status.csv (symbol, ticker, ok, n_days, first, last, n_splits)."""
import csv, json, os, shutil, sys, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "minority_dissent_outputs"))
import prices as PD  # noqa: E402  (fetch / ok helpers)

D = os.environ.get("FEIN_DATA", os.path.expanduser("~/fein-data"))
P = os.path.join(D, "prices")
OLD = os.path.join(D, "votes", "prices")
UNIV = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "india_pead_live", "universe.csv")


def get(t):
    name = t.replace("/", "_").replace("^", "IDX_") + ".json"
    fn = os.path.join(P, name)
    if not os.path.exists(fn) and os.path.exists(os.path.join(OLD, name)):
        shutil.copy(os.path.join(OLD, name), fn)
    if os.path.exists(fn):
        return json.load(open(fn))
    t0 = time.time()
    j = PD.fetch(t)
    if j is not None:
        json.dump(j, open(fn, "w"))
    time.sleep(max(0, 1.1 - (time.time() - t0)))
    return j


def main():
    os.makedirs(P, exist_ok=True)
    lim = int(sys.argv[sys.argv.index("--limit") + 1]) if "--limit" in sys.argv else None
    assert PD.ok(get("^CRSLDX")), "no Nifty 500 series"
    syms = [r["sym"] for r in csv.DictReader(open(UNIV))][:lim]
    out = open(os.path.join(D, "mf_price_status.csv"), "w", newline="")
    w = csv.writer(out); w.writerow(["symbol", "ticker", "ok", "n_days", "first", "last", "n_splits"])
    for i, s in enumerate(syms):
        t = s + ".NS"
        j = get(t)
        good = bool(j) and PD.ok(j)
        n = f = l = sp = ""
        if good:
            r = j["chart"]["result"][0]; ts = r["timestamp"]
            n, f, l = len(ts), time.strftime("%Y-%m-%d", time.gmtime(ts[0])), time.strftime("%Y-%m-%d", time.gmtime(ts[-1]))
            sp = len((r.get("events") or {}).get("splits") or {})
        w.writerow([s, t, int(good), n, f, l, sp]); out.flush()
        if (i + 1) % 100 == 0:
            print("%d/%d" % (i + 1, len(syms)), flush=True)
    out.close()


if __name__ == "__main__":
    main()
