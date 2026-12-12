#!/usr/bin/env python3
"""US step 1 (universe -> hard filters), FETCH part. Stage 1-2 of the roadmap; feeds stage-4 deep dives.
Claude (cloud subagent), 12-Dec-2026. Reading list, not advice. Standard library only.

What it does (resumable; every file is cached, re-running skips what exists):
  cands   SEC company_tickers_exchange.json (every SEC filer with a current ticker; one row per CIK, first-listed ticker
          is primary) + Nasdaq screener (api.nasdaq.com, all NYSE/Nasdaq/AMEX listings, market cap) + SEC frames
          dei/EntityPublicFloat CY2025Q3I..CY2026Q3I. PREFILTER (to avoid fetching ~5,000 small companies):
          fetch a CIK if Nasdaq market cap >= $0.7bn on any of its tickers OR latest cover-page public float >= $0.5bn.
          Everything else is coded EX_MCAP_PRE (market cap < $1bn by the prefilter; not fetched). -> WORK/candidates.csv
  sec     per candidate: SEC submissions (recent block: forms, dates, 8-K items) + companyfacts reduced to the tags we
          use (every fact version, with accn/form/filed/fp; periods ending >= 2014). -> WORK/firms/<CIK>.json
  yahoo   per candidate primary ticker: Yahoo v8 daily closes + split events from 2016-01-01 -> WORK/prices/<T>.json
          (re-uses the quality_dip_us price cache when the file there already ends on/after --px-asof).
Pacing: SEC <= ~7 req/s across threads (generic UA from env SEC_UA, no personal data); Yahoo >= 1.1 s per call.
A hard block (3x 403/429 on SEC, 2x 429 on Yahoo) stops the run with exit code 3 - we never work around blocks.

Usage:
  python3 tools/universe/us_step1_fetch.py cands WORK
  nohup python3 tools/universe/us_step1_fetch.py sec WORK --workers 3 > WORK/sec.log 2>&1 &
  nohup python3 tools/universe/us_step1_fetch.py yahoo WORK [--reuse DIR] > WORK/yahoo.log 2>&1 &
"""
import argparse, csv, datetime as dt, gzip, json, os, shutil, sys, threading, time, urllib.error, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor

UA = os.environ.get("SEC_UA", "fein-research admin@example.com")
BROWSER_UA = "Mozilla/5.0 (X11; Linux x86_64)"
PREF_MCAP, PREF_FLOAT = 0.7e9, 0.5e9
FLOAT_FRAMES = ["CY2025Q3I", "CY2025Q4I", "CY2026Q1I", "CY2026Q2I", "CY2026Q3I"]
MIN_END = "2014-01-01"

# tags: quality gate (as tools/backtests/quality_dip_us/s3_quarters.py) + solvency (as tools/backtests/solvency_us/s2_fetch.py)
TAGS = {
    "us-gaap": [
        # revenue / profit / EPS / shares (s3_quarters)
        "Revenues", "RevenueFromContractWithCustomerExcludingAssessedTax", "RevenueFromContractWithCustomerIncludingAssessedTax",
        "SalesRevenueNet", "SalesRevenueGoodsNet", "SalesRevenueServicesNet", "RevenuesNetOfInterestExpense", "RevenueNet",
        "NetIncomeLoss", "ProfitLoss", "NetIncomeLossAvailableToCommonStockholdersBasic",
        "EarningsPerShareDiluted", "EarningsPerShareBasicAndDiluted", "EarningsPerShareBasic",
        "WeightedAverageNumberOfDilutedSharesOutstanding",
        # solvency (s3_flags)
        "StockholdersEquity", "StockholdersEquityIncludingPortionAttributableToNoncontrollingInterest",
        "OperatingIncomeLoss", "IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest",
        "IncomeLossFromContinuingOperationsBeforeIncomeTaxesMinorityInterestAndIncomeLossFromEquityMethodInvestments",
        "IncomeLossFromContinuingOperationsBeforeIncomeTaxesDomestic", "InterestExpense", "InterestExpenseDebt",
        "InterestAndDebtExpense", "InterestPaidNet", "InterestPaid", "DebtCurrent", "LongTermDebtCurrent",
        "LongTermDebtAndCapitalLeaseObligationsCurrent", "ShortTermBorrowings", "CommercialPaper", "LinesOfCreditCurrent",
        "ShortTermBankLoansAndNotesPayable", "LongTermDebtNoncurrent", "LongTermDebtAndCapitalLeaseObligations", "LongTermDebt",
        "CashAndCashEquivalentsAtCarryingValue", "CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalents", "Cash",
        "NetCashProvidedByUsedInOperatingActivities", "NetCashProvidedByUsedInOperatingActivitiesContinuingOperations",
        "PaymentsToAcquirePropertyPlantAndEquipment", "PaymentsToAcquireProductiveAssets", "PaymentsOfDividends",
        "PaymentsOfDividendsCommonStock", "PaymentsForRepurchaseOfCommonStock", "PaymentsForRepurchaseOfEquity",
        "TreasuryStockValue", "Assets", "Liabilities"],
    "dei": ["EntityPublicFloat", "EntityCommonStockSharesOutstanding"],
}
KEEP_FORMS = ("10-K", "10-K/A", "10-KT", "10-Q", "10-Q/A", "20-F", "20-F/A", "40-F", "40-F/A", "8-K", "8-K/A", "6-K")


class Blocked(Exception):
    pass


_lock = threading.Lock()
_last = {"sec": 0.0, "yh": 0.0}


def _slot(k, gap):
    with _lock:
        s = max(time.time(), _last[k] + gap); _last[k] = s
    w = s - time.time()
    if w > 0: time.sleep(w)


def sec_get(url, tries=5):
    n_block = 0
    for i in range(tries):
        _slot("sec", 0.14)
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Encoding": "gzip"})
            with urllib.request.urlopen(req, timeout=120) as r:
                data = r.read()
                if r.headers.get("Content-Encoding") == "gzip": data = gzip.decompress(data)
            return json.loads(data)
        except urllib.error.HTTPError as e:
            if e.code == 404: return None
            if e.code in (403, 429):
                n_block += 1
                if n_block >= 3: raise Blocked(f"SEC {e.code} on {url}")
            if i < tries - 1: time.sleep(2 ** i * 2); continue
            raise
        except Exception:
            if i < tries - 1: time.sleep(2 ** i); continue
            raise


def nz(x):
    try: return float(str(x).replace("$", "").replace(",", "") or 0)
    except ValueError: return 0.0


def norm(t): return t.upper().replace(".", "-").replace("/", "-")


def cmd_cands(W):
    raw = os.path.join(W, "raw"); os.makedirs(raw, exist_ok=True)
    fn = os.path.join(raw, "company_tickers_exchange.json")
    if not os.path.exists(fn): json.dump(sec_get("https://www.sec.gov/files/company_tickers_exchange.json"), open(fn, "w"))
    nf = os.path.join(raw, "nasdaq_screener.json")
    if not os.path.exists(nf):
        req = urllib.request.Request("https://api.nasdaq.com/api/screener/stocks?tableonly=true&limit=10000&download=true",
                                     headers={"User-Agent": BROWSER_UA})
        open(nf, "wb").write(urllib.request.urlopen(req, timeout=120).read())
    fl = {}
    for fr in FLOAT_FRAMES:
        p = os.path.join(raw, f"float_{fr}.json")
        if not os.path.exists(p): json.dump(sec_get(f"https://data.sec.gov/api/xbrl/frames/dei/EntityPublicFloat/USD/{fr}.json"), open(p, "w"))
        for r in (json.load(open(p)) or {}).get("data", []):
            if r["cik"] not in fl or r["end"] >= fl[r["cik"]][1]: fl[r["cik"]] = (r["val"], r["end"])
    t = json.load(open(fn))
    nas = {norm(r["symbol"]): r for r in json.load(open(nf))["data"]["rows"]}
    by = {}
    for cik, name, tk, ex in t["data"]:
        by.setdefault(cik, {"name": name, "t": []})["t"].append((tk, ex or ""))
    rows = []
    for cik, v in by.items():
        tks = [norm(x[0]) for x in v["t"]]
        nm = [(nz(nas[x]["marketCap"]), x) for x in tks if x in nas]
        nmax = max(nm)[0] if nm else None
        nrow = nas.get(tks[0]) or (nas[max(nm)[1]] if nm else None)
        f = fl.get(cik)
        fetch = (nmax is not None and nmax >= PREF_MCAP) or (f is not None and f[0] >= PREF_FLOAT)
        rows.append({"cik": cik, "name": v["name"], "ticker": tks[0], "all_tickers": " ".join(tks),
                     "exchange": v["t"][0][1], "nasdaq_mcap": "" if nmax is None else round(nmax),
                     "nasdaq_last": "" if not nrow else nz(nrow["lastsale"]), "nasdaq_sector": (nrow or {}).get("sector", ""),
                     "nasdaq_industry": (nrow or {}).get("industry", ""), "nasdaq_country": (nrow or {}).get("country", ""),
                     "float_latest": "" if not f else f[0], "float_end": "" if not f else f[1], "fetch": int(fetch)})
    rows.sort(key=lambda r: -(nz(r["nasdaq_mcap"]) or nz(r["float_latest"])))
    with open(os.path.join(W, "candidates.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    print(len(rows), "CIKs with a current ticker;", sum(r["fetch"] for r in rows), "pass the prefilter (to fetch)")


def reduce_facts(cf):
    out = {}
    facts = (cf or {}).get("facts", {})
    for tax, tags in TAGS.items():
        f = facts.get(tax, {})
        for tg in tags:
            if tg not in f: continue
            for unit, rows in f[tg]["units"].items():
                if unit not in ("USD", "shares", "USD/shares"): continue
                out[tg] = [[r.get("start"), r["end"], r["val"], r.get("accn"), r.get("form"), r.get("filed"), r.get("fp")]
                           for r in rows if r.get("filed") and r["end"] >= MIN_END]
    return out


def one_sec(W, cik):
    fp = os.path.join(W, "firms", f"{cik}.json")
    if os.path.exists(fp): return "cached"
    d = sec_get(f"https://data.sec.gov/submissions/CIK{int(cik):010d}.json")
    if not d:
        json.dump({"cik": cik, "missing": True}, open(fp, "w")); return "no_submissions"
    r = d["filings"]["recent"]
    keys = ["form", "filingDate", "reportDate", "items", "accessionNumber", "primaryDocument"]
    fl = [[r[k][i] if k in r else "" for k in keys] for i in range(len(r["form"]))]
    fl = [x for x in fl if x[0] in KEEP_FORMS and x[1] >= "2019-01-01"]
    cf = sec_get(f"https://data.sec.gov/api/xbrl/companyfacts/CIK{int(cik):010d}.json")
    res = {"cik": cik, "name": d.get("name"), "sic": d.get("sic"), "sicDescription": d.get("sicDescription"),
           "tickers": d.get("tickers"), "exchanges": d.get("exchanges"), "category": d.get("category"),
           "stateOfIncorporation": d.get("stateOfIncorporation"), "fiscalYearEnd": d.get("fiscalYearEnd"),
           "entityType": d.get("entityType"), "filings": fl, "facts": reduce_facts(cf), "has_companyfacts": cf is not None,
           "fetched": dt.datetime.utcnow().strftime("%Y-%m-%dT%H:%MZ")}
    tmp = fp + ".tmp"; json.dump(res, open(tmp, "w"), separators=(",", ":")); os.replace(tmp, fp)
    return "ok"


def cands_to_fetch(W):
    return [r for r in csv.DictReader(open(os.path.join(W, "candidates.csv"))) if r["fetch"] == "1"]


def cmd_sec(W, workers):
    os.makedirs(os.path.join(W, "firms"), exist_ok=True)
    todo = [int(r["cik"]) for r in cands_to_fetch(W)]
    t0 = time.time(); n = [0]; stop = threading.Event()

    def job(c):
        if stop.is_set(): return
        try:
            s = one_sec(W, c)
        except Blocked as e:
            stop.set(); print("BLOCKED - stopping, do not work around:", e, flush=True); return
        except Exception as e:
            print("ERR", c, str(e)[:120], flush=True); return
        with _lock:
            n[0] += 1
            if n[0] % 50 == 0:
                print(f"{time.strftime('%H:%M:%S')} sec {n[0]}/{len(todo)} ({(time.time() - t0) / n[0]:.2f}s/firm) last {c} {s}", flush=True)
    with ThreadPoolExecutor(workers) as ex:
        list(ex.map(job, todo))
    print("sec done", n[0], "of", len(todo), "blocked" if stop.is_set() else "", flush=True)
    sys.exit(3 if stop.is_set() else 0)


P1 = int(dt.datetime(2016, 1, 1, tzinfo=dt.timezone.utc).timestamp())


def yahoo(sym, path):
    url = ("https://query1.finance.yahoo.com/v8/finance/chart/" + urllib.parse.quote(sym) +
           f"?period1={P1}&period2={int(time.time())}&interval=1d&events=split")
    res = {"missing": True, "why": "fail"}
    for i in range(4):
        _slot("yh", 1.1)
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=40) as r:
                j = json.load(r)
            res = j if (j.get("chart", {}).get("result") or [{}])[0].get("timestamp") else {"missing": True, "why": "no data"}
            break
        except urllib.error.HTTPError as e:
            if e.code == 404: res = {"missing": True, "why": "404"}; break
            if e.code == 429:
                if i >= 1: raise Blocked(f"Yahoo 429 on {sym}")
                time.sleep(60); continue
            res = {"missing": True, "why": f"http {e.code}"}; time.sleep(3)
        except Exception as e:
            res = {"missing": True, "why": str(e)[:80]}; time.sleep(3)
    json.dump(res, open(path, "w"), separators=(",", ":"))
    return res


def last_day(path):
    try:
        j = json.load(open(path))
        return dt.datetime.utcfromtimestamp(j["chart"]["result"][0]["timestamp"][-1]).date().isoformat()
    except Exception:
        return ""


def cmd_yahoo(W, reuse, asof):
    pd_ = os.path.join(W, "prices"); os.makedirs(pd_, exist_ok=True)
    todo = [r["ticker"] for r in cands_to_fetch(W)] + ["^GSPC"]
    t0 = time.time(); n = r_ = 0
    try:
        for sym in todo:
            fp = os.path.join(pd_, sym + ".json")
            if os.path.exists(fp): continue
            if reuse and os.path.exists(os.path.join(reuse, sym + ".json")) and last_day(os.path.join(reuse, sym + ".json")) >= asof:
                shutil.copy(os.path.join(reuse, sym + ".json"), fp); r_ += 1; continue
            yahoo(sym, fp); n += 1
            if n % 50 == 0:
                print(f"{time.strftime('%H:%M:%S')} yahoo {n} fetched, {r_} reused ({(time.time() - t0) / n:.2f}s/call)", flush=True)
    except Blocked as e:
        print("BLOCKED - stopping, do not work around:", e, flush=True); sys.exit(3)
    print("yahoo done", n, "fetched", r_, "reused", flush=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["cands", "sec", "yahoo"]); ap.add_argument("work")
    ap.add_argument("--workers", type=int, default=3); ap.add_argument("--reuse", default="")
    ap.add_argument("--px-asof", default="2026-12-11")
    a = ap.parse_args()
    os.makedirs(a.work, exist_ok=True)
    if a.cmd == "cands": cmd_cands(a.work)
    elif a.cmd == "sec": cmd_sec(a.work, a.workers)
    else: cmd_yahoo(a.work, a.reuse, a.px_asof)
