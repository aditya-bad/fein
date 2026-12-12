#!/usr/bin/env python3
"""Standard-deviation channel (leojez TradingView script, re-implemented) — OPTIONAL bench metric, not a decision rule.

Per day t, fit a least-squares line to the last L daily closes (only data up to t: no repaint), take the standard
deviation of the residuals (denominator L-1, as the Pine script), and report z = (close - line end) / sd.
Bands as the user recalls Capital Growth using them: upper +1/+2, lower -3/-4 (L = 2000 daily bars).
Mode 'linear' = the script as written (raw price). Mode 'log' = same on log price (a fairer line for compounders).

Usage:
  python3 tools/bench/sd_channel.py --symbols MSFT META POLYCAB.NS ... [--length 2000] [--out FILE.md] [--cache DIR]
  python3 tools/bench/sd_channel.py --selftest
Prices: Yahoo v8 chart API (split-adjusted close; price only, no dividends). Benchmarks: ^GSPC (US), ^CRSLDX (India).
Research, not advice.
"""
import argparse, json, math, os, sys, time, urllib.request, datetime as dt
import numpy as np

UA = {"User-Agent": "Mozilla/5.0"}


def yahoo(sym, cache=None):
    path = os.path.join(cache, sym.replace("^", "_") + ".json") if cache else None
    if path and os.path.exists(path) and time.time() - os.path.getmtime(path) < 86400:
        raw = json.load(open(path))
    else:
        url = f"https://query1.finance.yahoo.com/v8/finance/chart/{sym}?period1=0&period2={int(time.time())}&interval=1d"
        raw = json.load(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60))
        if path:
            os.makedirs(cache, exist_ok=True); json.dump(raw, open(path, "w"))
        time.sleep(0.5)
    r = raw["chart"]["result"][0]
    off = r["meta"].get("gmtoffset", 0)
    out = {}
    for t, c in zip(r["timestamp"], r["indicators"]["quote"][0]["close"]):
        if c:
            out[dt.datetime.fromtimestamp(t + off, dt.timezone.utc).date()] = c
    d = sorted(out)
    return d, np.array([out[x] for x in d], float)


def channel_z(y, L):
    """z[t] for t >= L-1 using closes y[t-L+1..t]; O(n) via rolling sums. x = 0..L-1 within the window."""
    n = len(y); z = np.full(n, np.nan); mid = np.full(n, np.nan); sd = np.full(n, np.nan)
    if n < L: return z, mid, sd
    x = np.arange(L, dtype=float); Sx = x.sum(); Sxx = (x * x).sum(); den = L * Sxx - Sx * Sx
    cs = np.concatenate([[0], np.cumsum(y)]); cs2 = np.concatenate([[0], np.cumsum(y * y)])
    idx = np.arange(n, dtype=float); ci = np.concatenate([[0], np.cumsum(idx * y)])
    for t in range(L - 1, n):
        s0 = t - L + 1
        Sy = cs[t + 1] - cs[s0]; Syy = cs2[t + 1] - cs2[s0]
        Sxy = (ci[t + 1] - ci[s0]) - s0 * Sy          # sum((i - s0) * y_i)
        b = (L * Sxy - Sx * Sy) / den; a = (Sy - b * Sx) / L
        sse = Syy - a * Sy - b * Sxy                    # residual sum of squares of the OLS fit
        s = math.sqrt(max(sse, 0) / (L - 1))
        m = a + b * (L - 1)
        mid[t], sd[t] = m, s
        z[t] = (y[t] - m) / s if s > 0 else np.nan
    return z, mid, sd


def fwd(dates, px, i, days):
    tgt = dates[i] + dt.timedelta(days=days)
    j = np.searchsorted(np.array(dates, dtype="datetime64[D]"), np.datetime64(tgt))
    if j >= len(dates) or (dates[j] - tgt).days > 10: return None
    return px[j] / px[i] - 1


def selftest():
    rng = np.random.default_rng(1)
    y = 100 + 0.05 * np.arange(3000) + rng.normal(0, 2, 3000)
    z, mid, sd = channel_z(y, 500)
    t = 2999; w = y[t - 499:t + 1]; x = np.arange(500)
    b, a = np.polyfit(x, w, 1); res = w - (a + b * x); s = math.sqrt((res ** 2).sum() / 499)
    assert abs(mid[t] - (a + b * 499)) < 1e-6 and abs(sd[t] - s) < 1e-6, "channel mismatch"
    print("selftest OK")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--symbols", nargs="*", default=[])
    ap.add_argument("--length", type=int, default=2000)
    ap.add_argument("--cooldown", type=int, default=126, help="trading days between counted touches")
    ap.add_argument("--out"); ap.add_argument("--cache"); ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest: return selftest()
    bench = {}
    lines = []
    events = []
    for sym in a.symbols:
        bsym = "^CRSLDX" if sym.endswith((".NS", ".BO")) else "^GSPC"
        if bsym not in bench: bench[bsym] = yahoo(bsym, a.cache)
        bd, bp = bench[bsym]; bmap = dict(zip(bd, bp))
        d, p = yahoo(sym, a.cache)
        row = {"sym": sym, "days": len(p), "first": str(d[0]), "last": str(d[-1]), "price": p[-1]}
        for mode in ("linear", "log"):
            y = p if mode == "linear" else np.log(p)
            z, mid, sd = channel_z(y, a.length)
            row[mode] = z[-1]
            row[mode + "_line"] = mid[-1] if mode == "linear" else (math.exp(mid[-1]) if not np.isnan(mid[-1]) else np.nan)
            row[mode + "_minz"] = np.nanmin(z) if np.isfinite(z).any() else np.nan
            for thr in (-3, -4, -2, -1):
                last = -10 ** 9
                for i in range(len(z)):
                    if not np.isfinite(z[i]) or z[i] > thr: continue
                    if i - last < a.cooldown: continue
                    last = i
                    r6, r12 = fwd(d, p, i, 182), fwd(d, p, i, 365)
                    bi = d[i] if d[i] in bmap else None
                    b12 = None
                    if bi:
                        bj = np.searchsorted(np.array(bd, dtype="datetime64[D]"), np.datetime64(d[i] + dt.timedelta(days=365)))
                        if bj < len(bd) and (bd[bj] - (d[i] + dt.timedelta(days=365))).days <= 10: b12 = bp[bj] / bmap[bi] - 1
                    events.append(dict(sym=sym, mode=mode, thr=thr, date=str(d[i]), price=p[i], z=z[i],
                                       r6=r6, r12=r12, b12=b12))
        lines.append(row)
    f = lambda x, k="{:+.2f}": "n/a" if x is None or (isinstance(x, float) and np.isnan(x)) else k.format(x)
    out = [f"# Std-dev channel check ({a.length} daily bars) — OPTIONAL metric, not a decision rule",
           f"Run {dt.date.today()} · Claude (cloud) · Yahoo split-adjusted closes, price only · research, not advice.", "",
           "## Where each stock is now (z = standard deviations from the line; his bands: +1/+2 upper, -3/-4 lower)",
           "| Symbol | History | Last close | Linear z | Linear line | Log z | Log line | Lowest linear z ever | Lowest log z ever |",
           "|---|---|---|---|---|---|---|---|---|"]
    for r in lines:
        out.append(f"| {r['sym']} | {r['days']} d from {r['first']} | {r['price']:.2f} | {f(r['linear'])} | {f(r['linear_line'],'{:.1f}')} | "
                   f"{f(r['log'])} | {f(r['log_line'],'{:.1f}')} | {f(r['linear_minz'])} | {f(r['log_minz'])} |")
    out += ["", "## Every touch of a lower band (first touch, then 126-day cooldown) and what happened next",
            "| Symbol | Mode | Band | Date | Price | z | 6-m return | 12-m return | Index 12-m | 12-m excess |", "|---|---|---|---|---|---|---|---|---|---|"]
    for e in sorted(events, key=lambda e: (e["mode"], e["thr"], e["sym"], e["date"])):
        ex = e["r12"] - e["b12"] if e["r12"] is not None and e["b12"] is not None else None
        out.append(f"| {e['sym']} | {e['mode']} | {e['thr']} | {e['date']} | {e['price']:.2f} | {e['z']:+.2f} | {f(e['r6'],'{:+.1%}')} | "
                   f"{f(e['r12'],'{:+.1%}')} | {f(e['b12'],'{:+.1%}')} | {f(ex,'{:+.1%}')} |")
    out += ["", "## Summary by band"]
    for mode in ("linear", "log"):
        for thr in (-1, -2, -3, -4):
            es = [e for e in events if e["mode"] == mode and e["thr"] == thr and e["r12"] is not None and e["b12"] is not None]
            if not es: out.append(f"- {mode} {thr}: no touches with a full 12 months after"); continue
            ex = [e["r12"] - e["b12"] for e in es]
            out.append(f"- {mode} {thr}: {len(es)} touches; mean 12-m excess {np.mean(ex):+.1%}, median {np.median(ex):+.1%}, "
                       f"beat index {sum(x > 0 for x in ex)}/{len(ex)}")
    txt = "\n".join(out) + "\n"
    if a.out: open(a.out, "w").write(txt)
    print(txt)


if __name__ == "__main__":
    main()
