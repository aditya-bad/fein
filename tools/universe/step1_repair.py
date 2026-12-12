#!/usr/bin/env python3
"""Step 1 helper: fill holes in the PEAD v2 quarterly cache for the quality gate (16 consecutive quarters).

Why: the v2 cache keeps the EARLIEST filing per quarter (point-in-time, right for PEAD). For ~1 in 4 companies one
quarter in the last 16 is empty because that first filing had no 3-month context (half-year or full-year only) or no
profit tag; a later re-filing of the same quarter usually has it. This script re-reads every NSE filing of the missing
(quarter, basis) and keeps the first that parses, then falls back to differences:
    H1/H2 (170-190 day context) - the other quarter of that half,  FY (355-370 days) - Q1..Q3.
Same NSE endpoints and parser as tools/backtests/india_pead/v2_fetch.py (integrated-filing-results for 2025+,
corporates-financial-results for older quarters); pacing NSE API >= 1.5 s, archive >= 0.5 s. Stops after 5 consecutive
empty API answers (possible block) -- no work-arounds.

    python3 tools/universe/step1_repair.py --syms-file FILE [--max-missing 4]
Input cache : research_notes/Universe/data/nse_results/<SYM>.json   (copy of the PEAD v2 cache)
Output      : research_notes/Universe/data/nse_repair/<SYM>.json    {"q": {"YYYY-MM-DD|C": {rev, np, eps, src, url}}, ...}
              (resumable: symbols with an output file are skipped). step1_filter.py overlays these rows.
Research, not SEBI-registered advice. Claude (cloud subagent), 12-Dec-2026.
"""
import argparse, datetime as dt, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
DATA = os.path.join(ROOT, "research_notes", "Universe", "data")
sys.argv_saved = list(sys.argv); sys.argv = [sys.argv[0], "/tmp"]
sys.path.insert(0, os.path.join(ROOT, "tools", "backtests", "india_pead"))
import v2_fetch as F   # noqa: E402
sys.argv = sys.argv_saved
F.GAP.update({"api": 1.5, "arc": 0.5})

EPS_TAGS = F.EPS_TAGS
REV_TAGS = F.REV_TAGS
NP_TAGS = ["ProfitLossForPeriod", "ProfitOrLossAttributableToOwnersOfParent", "ProfitLossForThePeriod",
           "ProfitLossFromContinuingOperations"]


def qkey(d): return d.year * 4 + (d.month - 1) // 3


def qdate(k):
    y, q = divmod(k, 4); m = 3 * q + 3
    return dt.date(y, m, 31 if m in (3, 12) else 30)


def contexts(t):
    ctx = {}
    for m in re.finditer(r"<xbrli:context id=\"([^\"]+)\">(.*?)</xbrli:context>", t, re.S):
        body = m.group(2)
        if "xbrldi:" in body: continue
        sd = re.search(r"<xbrli:startDate>([^<]+)<", body); ed = re.search(r"<xbrli:endDate>([^<]+)<", body)
        if sd and ed:
            try: ctx[m.group(1)] = (dt.date.fromisoformat(sd.group(1).strip()[:10]), dt.date.fromisoformat(ed.group(1).strip()[:10]))
            except Exception: pass
    return ctx


def values_by_span(t, qe):
    """-> {span_days_bucket: {'rev','np','eps'}} for contexts ending at qe; buckets 'q' (80-100), 'h' (170-190), 'y' (355-370)."""
    ctx = contexts(t)
    want = {}
    for c, (s, e) in ctx.items():
        if e != qe: continue
        d = (e - s).days
        b = "q" if 80 <= d <= 100 else "h" if 170 <= d <= 190 else "y" if 355 <= d <= 370 else None
        if b: want[c] = b
    out = {}
    for m in re.finditer(r"<[\w\-]+:(\w+)\s[^>]*contextRef=\"([^\"]+)\"[^>]*>([^<]*)<", t):
        tag, c, v = m.groups()
        if c not in want: continue
        x = F.num(v)
        if x is None: continue
        o = out.setdefault(want[c], {})
        for key, tags in (("rev", REV_TAGS), ("np", NP_TAGS), ("eps", EPS_TAGS)):
            if tag in tags:
                rank = tags.index(tag)
                if key not in o or rank < o[key][1]: o[key] = (x, rank)
    return {b: {k: v[0] for k, v in o.items()} for b, o in out.items()}


def filings(sym):
    """{(qe_key, 'C'|'S'): [xbrl urls, earliest first]} from both NSE lists."""
    out = {}
    integ = F.api("integrated-filing-results", index="equities", symbol=sym, type="Integrated Filing- Financials")
    ok = isinstance(integ, dict)
    for x in (integ or {}).get("data", []) if ok else []:
        b = {"Consolidated": "C", "Standalone": "S"}.get(x.get("consolidated")); qe = F.pdt(x.get("qe_Date"))
        if b and qe and x.get("xbrl"):
            ev = F.pdt(x.get("broadcast_Date")) or F.pdt(x.get("creation_Date")) or dt.datetime(2100, 1, 1)
            out.setdefault((qkey(qe.date()), b), []).append((ev, x["xbrl"]))
    old = F.api("corporates-financial-results", index="equities", symbol=sym, period="Quarterly")
    ok = ok or isinstance(old, list)
    for x in old if isinstance(old, list) else []:
        b = {"Consolidated": "C", "Non-Consolidated": "S"}.get(x.get("consolidated")); qe = F.pdt(x.get("toDate"))
        xb = x.get("xbrl") or ""
        if b and qe and xb.endswith(".xml"):
            ev = F.pdt(x.get("broadCastDate")) or F.pdt(x.get("filingDate")) or dt.datetime(2100, 1, 1)
            out.setdefault((qkey(qe.date()), b), []).append((ev, xb))
    return ({k: [u for _, u in sorted(v)] for k, v in out.items()}, ok)


def load_cache(sym):
    j = json.load(open(os.path.join(DATA, "nse_results", sym + ".json")))
    q = {"C": {}, "S": {}}
    for k, r in (j.get("q") or {}).items():
        qe, b = k.split("|")
        if b in q:
            u = r.get("unit") or 1.0
            q[b][qkey(dt.date.fromisoformat(qe))] = {
                "rev": r["rev"] * u if r.get("rev") is not None else None,
                "np": r["np"] * u if r.get("np") is not None else None, "eps": r.get("eps")}
    return q


def missing(q, b, last):
    return [k for k in range(last - 15, last + 1)
            if k not in q[b] or q[b][k]["rev"] is None or q[b][k]["np"] is None]


def repair(sym, max_missing):
    q = load_cache(sym)
    lasts = [max(q[b]) for b in "CS" if q[b]]
    if not lasts: return {"symbol": sym, "status": "no_cache", "q": {}}
    last = max(lasts)
    targets = {b: missing(q, b, last) for b in "CS" if q[b]}
    targets = {b: m for b, m in targets.items() if 0 < len(m) <= max_missing}
    if not targets: return {"symbol": sym, "status": "nothing_to_do", "q": {}}
    fl, ok = filings(sym)
    if not ok: return {"symbol": sym, "status": "no_list", "q": {}}
    got, spans = {}, {}
    for b, ks in targets.items():
        for k in ks:
            for url in fl.get((k, b), [])[:4]:
                raw = F.get(url, "arc", binary=True)
                if not raw: continue
                v = values_by_span(raw.decode("utf-8", "replace"), qdate(k))
                spans.setdefault((b, k), []).append((v, url))
                qv = v.get("q", {})
                if qv.get("rev") is not None and qv.get("np") is not None:
                    got[(b, k)] = {"rev": qv["rev"], "np": qv["np"], "eps": qv.get("eps"), "src": "refiling", "url": url}
                    break
    # difference fallbacks (only from filings of the same quarter and basis)
    def known(b, k):
        r = got.get((b, k)) or q[b].get(k)
        return r if r and r.get("rev") is not None and r.get("np") is not None else None
    def plausible(b, k, rev):
        nb = [r["rev"] for r in (known(b, k + d) for d in (-4, -2, -1, 1, 2, 4)) if r]
        if rev is None or rev <= 0: return False
        if not nb: return True
        nb.sort(); med = nb[len(nb) // 2]
        return 0.25 * med <= rev <= 4 * med
    for (b, k), lst in spans.items():
        if (b, k) in got: continue
        m = qdate(k).month
        cands = []
        for v, url in lst:     # March: FY - 9M first (robust to mislabeled start dates), then half - other quarter
            if m == 3 and "y" in v and v["y"].get("rev") is not None and v["y"].get("np") is not None:
                prev = [known(b, k - i) for i in (1, 2, 3)]
                if all(prev):
                    cands.append({"rev": v["y"]["rev"] - sum(p["rev"] for p in prev),
                                  "np": v["y"]["np"] - sum(p["np"] for p in prev), "eps": None, "src": "fy_minus_9m", "url": url})
        for v, url in lst:
            if m in (9, 3) and "h" in v and v["h"].get("rev") is not None and v["h"].get("np") is not None:
                other = known(b, k - 1)
                if other:
                    cands.append({"rev": v["h"]["rev"] - other["rev"], "np": v["h"]["np"] - other["np"], "eps": None,
                                  "src": "half_minus_prev_q", "url": url})
        for c in cands:
            if plausible(b, k, c["rev"]):
                got[(b, k)] = c; break
    return {"symbol": sym, "status": "ok", "targets": {b: [str(qdate(k)) for k in ks] for b, ks in targets.items()},
            "q": {f"{qdate(k)}|{b}": r for (b, k), r in got.items()}, "fetched": str(dt.date.today())}


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--syms-file", required=True)
    ap.add_argument("--max-missing", type=int, default=4)
    a = ap.parse_args()
    od = os.path.join(DATA, "nse_repair"); os.makedirs(od, exist_ok=True)
    syms = open(a.syms_file).read().split()
    fails = 0
    for i, s in enumerate(syms):
        fn = os.path.join(od, s + ".json")
        if os.path.exists(fn): continue
        r = repair(s, a.max_missing)
        if r["status"] == "no_list":
            fails += 1
            print(i, s, "no_list", flush=True)
            if fails >= 5: print("STOP: 5 consecutive empty NSE answers (possible block)", flush=True); break
            continue
        fails = 0
        json.dump(r, open(fn, "w"), separators=(",", ":"))
        print(i, s, r["status"], len(r["q"]), "/", sum(len(v) for v in (r.get("targets") or {}).values()), flush=True)
    print("done", flush=True)
