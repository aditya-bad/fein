#!/usr/bin/env python3
"""Check a YouTuber's DISCLOSED trades against real daily price ranges (Yahoo v8 chart, split-adjusted).

Usage: python3 tools/youtube/check_trades.py <trade_ledger.json> [--out report.md] [--cache DIR]

Ledger: {"trades": [[ticker, side, price, window_start, window_end, video, note], ...]}
  side = buy | trim | sell | claim-low | claim-high
For buy/trim/sell: PASS if the price lies inside the [low, high] range of at least one trading day
in the window (0.5% tolerance for caption/rounding). claim-low / claim-high: PASS if the window's
lowest low / highest high is within 3% of the stated figure.
This only tests whether a stated price was POSSIBLE. It can't show that the trade happened, or
anything about the trades that were never shown.
"""
import argparse, datetime as dt, json, os, sys, time, urllib.request

UA = {"User-Agent": "Mozilla/5.0"}


def fetch(sym, cache):
    path = os.path.join(cache, f"{sym.replace('^', '_')}.json")
    if os.path.exists(path):
        return json.load(open(path))
    p1 = int(dt.datetime(2022, 1, 1).timestamp()); p2 = int(time.time())
    url = f"https://query1.finance.yahoo.com/v8/finance/chart/{sym}?period1={p1}&period2={p2}&interval=1d&events=split"
    for i in range(4):
        try:
            r = json.load(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30))
            break
        except Exception as e:  # network hiccup: back off
            if i == 3:
                raise
            time.sleep(2 ** i)
    res = r["chart"]["result"][0]; q = res["indicators"]["quote"][0]
    rows = {}
    for t, o, h, l, c in zip(res["timestamp"], q["open"], q["high"], q["low"], q["close"]):
        if None in (h, l, c):
            continue
        d = dt.datetime.fromtimestamp(t + res["meta"].get("gmtoffset", 0), dt.timezone.utc).date().isoformat()
        rows[d] = [round(o or c, 4), round(h, 4), round(l, 4), round(c, 4)]
    json.dump(rows, open(path, "w"))
    return rows


def check(tr, data):
    tk, side, price, a, b, vid, note = tr
    days = {d: v for d, v in data.items() if a <= d <= b}
    if not days:
        return dict(status="NO DATA", detail=f"no trading days {a}..{b}")
    lo = min(v[2] for v in days.values()); hi = max(v[1] for v in days.values())
    if side == "claim-low":
        ok = abs(lo - price) / price <= 0.03
        return dict(status="PASS" if ok else "FAIL", detail=f"actual low {lo:.2f}", lo=lo, hi=hi)
    if side == "claim-high":
        ok = abs(hi - price) / price <= 0.03
        return dict(status="PASS" if ok else "FAIL", detail=f"actual high {hi:.2f}", lo=lo, hi=hi)
    tol = 0.005 * price
    hits = [d for d, v in sorted(days.items()) if v[2] - tol <= price <= v[1] + tol]
    pos = (price - lo) / (hi - lo) if hi > lo else 0.5  # 0 = at the window low, 1 = at the high
    if hits:
        return dict(status="PASS", detail=f"{len(hits)} day(s) in range, first {hits[0]}", lo=lo, hi=hi, pos=pos)
    # nearest miss
    gap = min(min(abs(price - v[1]), abs(price - v[2])) for v in days.values())
    return dict(status="FAIL", detail=f"window range {lo:.2f}-{hi:.2f}; nearest miss {gap / price:.1%}", lo=lo, hi=hi, pos=pos)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ledger"); ap.add_argument("--out"); ap.add_argument("--cache", default=".price_cache")
    a = ap.parse_args()
    os.makedirs(a.cache, exist_ok=True)
    L = json.load(open(a.ledger))
    out = ["| # | Ticker | Side | Price | Window | Video | Result | Detail | Window position* |", "|---|---|---|---|---|---|---|---|---|"]
    summ = {}
    for i, tr in enumerate(L["trades"], 1):
        tk = tr[0]
        syms = ["GOOG", "GOOGL"] if tk == "GOOG" else [tk]
        best = None
        for s in syms:
            r = check(tr, fetch(s, a.cache)); r["sym"] = s
            if best is None or (r["status"] == "PASS" and best["status"] != "PASS"):
                best = r
        summ[best["status"]] = summ.get(best["status"], 0) + 1
        pos = f"{best['pos']:.0%}" if "pos" in best and tr[3] != tr[4] else ""
        out.append(f"| {i} | {best['sym']} | {tr[1]} | {tr[2]} | {tr[3]}..{tr[4]} | {tr[5]} | **{best['status']}** | {best['detail']} | {pos} |")
    out.append("")
    out.append("*Window position: where the price sits inside the window's low-high range (0% = the window low, 100% = the high); blank for single-day windows.")
    out.append("")
    out.append("Summary: " + ", ".join(f"{k} {v}" for k, v in sorted(summ.items())))
    txt = "\n".join(out)
    if a.out:
        open(a.out, "w").write(txt + "\n")
    print(txt)


if __name__ == "__main__":
    sys.exit(main())
