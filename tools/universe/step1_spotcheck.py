#!/usr/bin/env python3
"""Step 1 spot check: compare the step-1 rows of a few companies with a second source, screener.in's public company page
(cached by the weekly solvency screen in $FEIN_DATA/solvency/cache/<SYM>/page.html, or fetched with --fetch, >= 2 s apart).

    python3 tools/universe/step1_spotcheck.py --short N --excl N --seed S [--fetch] [--out FILE.md]

Checks per company: TTM revenue (sum of the last 4 quarters), quarters with net profit > 0 among the last 12, the 3-year
revenue ratio where screener shows 16 quarters (usually it shows 13, so the ratio is compared with screener's annual
3-year sales CAGR instead, a looser check), market cap and P/E from screener's top ratios (screener's date vs ours).
Screener figures are single-source too; agreement means "two independent parsers of the same filings agree".
Research, not SEBI-registered advice. Claude (cloud subagent), 12-Dec-2026.
"""
import argparse, csv, html, os, random, re, subprocess, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools", "promise_tracker", "pipeline"))
from financials import parse_screener   # noqa: E402
FEIN = os.environ.get("FEIN_DATA") or os.path.expanduser("~/fein-data")


def page(sym, fetch):
    fn = os.path.join(FEIN, "solvency", "cache", sym, "page.html")
    if os.path.exists(fn) and not fetch:
        return open(fn, errors="replace").read(), "cache " + time.strftime("%d-%b-%Y", time.localtime(os.path.getmtime(fn)))
    time.sleep(2)
    for url in (f"https://www.screener.in/company/{sym}/consolidated/", f"https://www.screener.in/company/{sym}/"):
        r = subprocess.run(["curl", "-sS", "-L", "--compressed", "-A", "Mozilla/5.0", "--max-time", "60", url], capture_output=True)
        b = r.stdout.decode("utf-8", "replace")
        if 'id="quarters"' in b: return b, "live " + time.strftime("%d-%b-%Y")
    return None, "no page"


def top_ratio(p, name):
    m = re.search(r'<span class="name">\s*' + re.escape(name) + r'\s*</span>.*?<span class="number">([^<]*)</span>', p, re.S)
    return float(m.group(1).replace(",", "")) if m and m.group(1).strip() not in ("", "-") else None


def cagr3(p):
    m = re.search(r"Compounded Sales Growth.*?3 Years:\s*</td>\s*<td>\s*(-?[\d.]+)\s*%", p, re.S)
    return float(m.group(1)) if m else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", default=os.path.join(ROOT, "research_notes", "Universe"))
    ap.add_argument("--tag", default="2026-12")
    ap.add_argument("--short", type=int, default=5); ap.add_argument("--excl", type=int, default=5)
    ap.add_argument("--seed", type=int, default=20261212)
    ap.add_argument("--fetch", action="store_true"); ap.add_argument("--out")
    a = ap.parse_args()
    sl = list(csv.DictReader(open(os.path.join(a.dir, f"step1_shortlist_{a.tag}.csv"))))
    ex = [r for r in csv.DictReader(open(os.path.join(a.dir, f"step1_excluded_{a.tag}.csv")))
          if r["reason"] not in ("EX_MCAP_LT1000",)]          # size exclusions are mechanical; check the judgement-bearing ones
    rng = random.Random(a.seed)
    pick = [("shortlist", r) for r in rng.sample(sl, a.short)] + [("excluded", r) for r in rng.sample(ex, a.excl)]
    L = ["| Group | Symbol | Reason / flags | Ours: TTM rev Rs cr / profit q of 12 / rev x3y (CAGR) / mcap / P/E | "
         "Screener (source date): TTM sales / profit q of 12 / 3y sales CAGR / mcap / P/E | Verdict |", "|---|---|---|---|---|---|"]
    for grp, r in pick:
        p, src = page(r["symbol"], a.fetch)
        if not p:
            L.append(f"| {grp} | {r['symbol']} | {r['reason']} {r['flags']} | | {src} | not checked |"); continue
        f = parse_screener(p)
        qs = sorted(f["Q"])
        last12 = [f["Q"][d].get("net_profit") for d in qs[-12:]]
        pos = sum(1 for x in last12 if x is not None and x > 0)
        ttm = sum(f["Q"][d].get("sales") or 0 for d in qs[-4:]) if len(qs) >= 4 else None
        mc, pe, cg = top_ratio(p, "Market Cap"), top_ratio(p, "Stock P/E"), cagr3(p)
        notes = []
        try:
            our_ttm = float(r["ttm_rev_cr"]) if r["ttm_rev_cr"] else None
            if our_ttm and ttm: notes.append(f"TTM rev diff {100 * (our_ttm / ttm - 1):+.0f}%")
            if r["profit_quarters_of_12"]: notes.append(f"profit q {r['profit_quarters_of_12']} vs {pos}")
            if r["mcap_cr"] and mc: notes.append(f"mcap diff {100 * (float(r['mcap_cr']) / mc - 1):+.0f}%")
        except ValueError:
            pass
        L.append(f"| {grp} | {r['symbol']} | {r['reason']} {r['flags']} | {r['ttm_rev_cr']} / {r['profit_quarters_of_12']} / "
                 f"{r['rev_growth_3y_x']} ({r['rev_cagr_3y_pct']}%) / {r['mcap_cr']} / {r['pe_ttm']} | {src}: {ttm:.0f} / {pos} (of {len(last12)}, "
                 f"latest {qs[-1] if qs else '-'}) / {cg if cg is not None else '-'}% / {mc if mc else '-'} / {pe if pe else '-'} | "
                 f"{'; '.join(notes)} |")
    txt = "\n".join(L) + "\n"
    if a.out: open(a.out, "w").write(txt)
    print(txt)


if __name__ == "__main__":
    main()
