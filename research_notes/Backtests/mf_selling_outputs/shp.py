"""MF-selling test (backlog #22): fetch + parse NSE shareholding-pattern XBRL -> MF stake per company-quarter.
Usage: python3 shp.py pilot [--n 20] [--seed 20261207]      (step 0 of mf_selling_prereg.md)
       python3 shp.py run [--symbols A,B] [--limit N]         (bulk; resumable via cache)
Cache: $FEIN_DATA/shp/<SYM>/list.json + <file>.xml. Output CSV: $FEIN_DATA/shp_<mode>.csv (outside the repo, so git operations cannot replace it mid-run; copy it here when done).
Only tools/nse_fetch.py (repo's own NSE access, plain UA) and plain curl to nsearchives; no workaround of any block."""
import argparse, csv, json, os, random, re, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import nse_fetch as N  # noqa: E402
CACHE = os.path.join(os.environ.get("FEIN_DATA", os.path.expanduser("~/fein-data")), "shp")
UNIV = os.path.join(ROOT, "research_notes", "Backtests", "india_pead_live", "universe.csv")
GAP = 1.5


def _list(sym):
    p = os.path.join(CACHE, sym, "list.json")
    if os.path.exists(p):
        return json.load(open(p))
    r = N.api("corporate-share-holdings-master", index="equities", symbol=sym)
    r = r if isinstance(r, list) else (r or {}).get("data", [])
    os.makedirs(os.path.dirname(p), exist_ok=True)
    json.dump(r, open(p, "w")); time.sleep(GAP)
    return r


def _xml(sym, url):
    p = os.path.join(CACHE, sym, os.path.basename(url))
    if not (os.path.exists(p) and os.path.getsize(p) > 1000):
        for t in range(3):
            rc = subprocess.run(["curl", "-s", "-m", "60", "-A", "Mozilla/5.0", "-o", p, "-w", "%{http_code}", url],
                                capture_output=True, text=True).stdout
            time.sleep(GAP)
            if rc == "200" and os.path.getsize(p) > 1000:
                break
            time.sleep(5 * (t + 1))
        else:
            return None
    return open(p, encoding="utf-8", errors="replace").read()


def _val(x, ctx, tag):
    m = re.search(r"<[\w-]+:%s contextRef=\"%s\"[^>]*>([^<]+)<" % (tag, ctx), x)
    return float(m.group(1)) if m else None


def parse(x):
    """-> (mf_shares, total_shares, mf_pct_reported) or Nones. Two NSE schemas: '<Cat>_ContextI' (2025+) and '<Cat>I' (older,
    MF spelled 'MutualFundsOrUti')."""
    def first(ctxs, tags):
        for c in ctxs:
            for t in tags:
                v = _val(x, c, t)
                if v is not None:
                    return v
        return None
    TOT = ("ShareholdingPattern_ContextI", "ShareholdingPatternI")
    MF = ("MutualFundsOrUTI_ContextI", "MutualFundsOrUtiI", "MutualFundsOrUTII")
    tot = first(TOT, ("NumberOfShares", "NumberOfFullyPaidUpEquityShares"))
    mf = first(MF, ("NumberOfShares", "NumberOfFullyPaidUpEquityShares"))
    pct = first(MF, ("ShareholdingAsAPercentageOfTotalNumberOfShares",))
    if mf is None and tot is not None and not re.search(r'context id="MutualFundsOrUt[iI]', x):
        mf = 0.0   # MF category absent = no MF holder (only if the schema parsed at all)
    return mf, tot, pct


def company(sym, start="2018-03-31"):   # NSE XBRL starts Mar-2018 (prereg)
    rows = []
    for r in _list(sym):
        try:
            q = time.strftime("%Y-%m-%d", time.strptime(r["date"], "%d-%b-%Y"))
        except (KeyError, ValueError):
            continue
        if q < start or not r.get("xbrl"):
            continue
        x = _xml(sym, r["xbrl"])
        mf, tot, pct = parse(x) if x else (None, None, None)
        rows.append({"sym": sym, "quarter": q, "broadcast": r.get("broadcastDate"), "revised": r.get("revisedData"),
                     "mf_shares": mf, "total_shares": tot, "mf_pct": (mf / tot * 100) if (mf is not None and tot) else None,
                     "mf_pct_reported": pct, "xbrl": r["xbrl"], "ok": int(mf is not None and bool(tot))})
    return rows


def main():
    a = argparse.ArgumentParser()
    a.add_argument("mode", choices=["pilot", "run"]); a.add_argument("--n", type=int, default=20)
    a.add_argument("--seed", type=int, default=20261207); a.add_argument("--symbols"); a.add_argument("--limit", type=int)
    o = a.parse_args()
    syms = [r["sym"] for r in csv.DictReader(open(UNIV))]
    if o.symbols:
        syms = o.symbols.split(",")
    elif o.mode == "pilot":
        syms = random.Random(o.seed).sample(sorted(syms), o.n)
    if o.limit:
        syms = syms[:o.limit]
    out = os.path.join(os.path.dirname(CACHE), "shp_%s.csv" % o.mode)
    done = set()
    if o.mode == "run" and os.path.exists(out):
        done = {r["sym"] for r in csv.DictReader(open(out))}
    f = open(out, "a" if done else "w", newline="")
    w = csv.DictWriter(f, fieldnames=["sym", "quarter", "broadcast", "revised", "mf_shares", "total_shares", "mf_pct",
                                      "mf_pct_reported", "xbrl", "ok"])
    if not done:
        w.writeheader()
    for i, s in enumerate(syms):
        if s in done:
            continue
        try:
            for r in company(s):
                w.writerow(r)
        except Exception as e:  # noqa: BLE001  log and move on
            print("ERR", s, repr(e)[:200], flush=True)
        f.flush()
        print("%d/%d %s" % (i + 1, len(syms), s), flush=True)
    f.close()


if __name__ == "__main__":
    main()
