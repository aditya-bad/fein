#!/usr/bin/env python3
"""Quality-dip v2 (prereg_v2_entry_timing.md, frozen at 183789f): entry rules E0-E5 for v1-style Intact events.
Shared by India and US through a small market adapter. The v1 functions are REUSED, not copied: the function
definitions (load_px, split_factor, qkey, at_or_before, load_quarters, fundamentals, classify, known_L) are pulled out of
quality_dip_{india,us}/s4_events.py with `ast` and executed in a private namespace (s4 itself runs its whole pipeline
at import, so it cannot be imported directly).

Usage: python3 entries.py india|us WORKDIR EVENTS_CSV OUT_CSV
  EVENTS_CSV = a v1 s4 events file (30% threshold). Only class == intact rows are used (prereg_v2 section 2).
  OUT_CSV    = one row per (event, rule) with entry date, outcomes and the never-entered / not-mature flags.

Rules (prereg_v2 section 3). t = event day index; every rule waits at most 252 trading days (trigger day k <= t + 252);
entry is at the close of trigger day + 1 (index k + 1).
  E0  trigger k = t (entry t + 1 = the v1 entry).
  E1  k = first trading day after t on which a NEWER quarterly result than the one known at the event is known
      point-in-time (known_L(qd, day) > L_event, i.e. its filing date is strictly before day k, exactly as v1's 'known');
      only if classify(fundamentals(qd, known_L)) == 'intact' on that day; otherwise no trade (the rule does not wait
      for a later result).
  E2  k = first day in (t, t+252] with close > SMA100 (mean of the 100 split-adjusted closes ending at k, inclusive).
  E3  k = first day >= E1's trigger day (and <= t+252) with close > SMA50; no trade if E1 has no trade.
  E4  k = first day in (t, t+252] with close >= 1.15 x the lowest close over [t, k].
  E5  three legs, each with its own entry: E0's entry (t+1); trigger t+63 (entry t+64); E2's trigger, or t+252 if E2
      never fires (entry k+1). Outcomes = average of the three legs' outcomes; cohort month = first leg's entry month.
Outcomes per entry index i (v1 conventions, s4 ret/bench_ret):
  ret12 = close on the last trading day <= entry + 365 d / entry close - 1; bench12 the same for the index;
  ex12 = ret12 - 1% - bench12 (cost on the stock leg only). 6-month: 182 d. maxdd = min close over (entry, entry+365 d] /
  entry - 1. An outcome is 'not mature' (missing) unless both the stock and the index have prices on or after entry + 365 d
  (resp. + 182 d) and the stock's last close in the window is at most 15 calendar days before the window end (v1 needed
  no maturity check because its entries ended by mid-2025).
"""
import ast, bisect, collections, csv, datetime as dt, json, math, os, sqlite3, statistics as st, sys

HERE = os.path.dirname(os.path.abspath(__file__))
WANT = ("load_px", "split_factor", "qkey", "at_or_before", "load_quarters", "fundamentals", "classify", "known_L")
RULES = ("E0", "E1", "E2", "E3", "E4", "E5")
WIN = 252


def v1_functions(market, W):
    src_fn = os.path.join(HERE, "..", f"quality_dip_{market}", "s4_events.py")
    tree = ast.parse(open(src_fn).read())
    mod = ast.Module(body=[n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name in WANT], type_ignores=[])
    ns = {"W": W, "fun": collections.Counter(), "bisect": bisect, "collections": collections, "csv": csv, "dt": dt,
          "json": json, "math": math, "os": os, "st": st, "sys": sys}
    if market == "us":
        sys.path.insert(0, os.path.join(HERE, "..", "quality_dip_us"))
        import s3_quarters as Q
        ns["Q"] = Q
    exec(compile(mod, src_fn, "exec"), ns)
    missing = [n for n in WANT if n not in ns]
    if missing: raise SystemExit(f"v1 functions not found in {src_fn}: {missing}")
    return ns


class Market:
    """Adapter: how to find a company's prices / quarters and which benchmark to use."""

    def __init__(self, market, W):
        self.m, self.W, self.f = market, W, v1_functions(market, W)
        self.bench_sym = "^CRSLDX" if market == "india" else "^GSPC"
        self.bm = self.f["load_px"](self.bench_sym)
        if market == "india":
            self.cur = dict(sqlite3.connect(os.path.expanduser("~/fein-data/fein.sqlite"))
                            .execute("select symbol,total_shares from pledges where total_shares>0").fetchall())
        self.cache = {}

    def company(self, row):
        key = row["symbol"] if self.m == "india" else row["cik"]
        if key in self.cache: return self.cache[key]
        px = self.f["load_px"](row["symbol"])
        if px is None: self.cache[key] = None; return None
        if self.m == "india":
            qd = self.f["load_quarters"](row["symbol"], px, self.cur.get(row["symbol"]))
        else:
            qd, _ = self.f["load_quarters"](row["cik"], px)
        self.cache[key] = (px, qd)
        return self.cache[key]


def outcome(mk, px, i, days):
    """(ret, bench, ex, maxdd) from entry index i over `days` calendar days; None if not mature."""
    f = mk.f; d0 = px["d"][i]; end = d0 + dt.timedelta(days=days)
    if px["d"][-1] < end or mk.bm["d"][-1] < end: return None
    j = f["at_or_before"](px, end)
    if j is None or j <= i: return None
    b0 = f["at_or_before"](mk.bm, d0); b1 = f["at_or_before"](mk.bm, end)
    r = px["c"][j] / px["c"][i] - 1; b = mk.bm["c"][b1] / mk.bm["c"][b0] - 1
    dd = min(px["c"][i + 1:j + 1]) / px["c"][i] - 1
    gap = (end - px["d"][j]).days
    if gap > 15: return None                                 # stock stopped trading well before the window end
    return r, b, r - 0.01 - b, dd


def triggers(mk, px, qd, t, L_ev):
    """Trigger day index per rule (None = never within the window)."""
    f = mk.f; c, d = px["c"], px["d"]; n = len(c)
    last = min(t + WIN, n - 2)               # need k + 1 to exist
    k = {"E0": t}
    # E1: first day a newer result is known (ev strictly before the day), and still intact on it
    k1 = None
    for j in range(t + 1, last + 1):
        L = f["known_L"](qd, d[j])
        if L is not None and L > L_ev:
            cls = f["classify"](f["fundamentals"](qd, L))
            k1 = j if cls == "intact" else -1
            break
    k["E1"] = k1 if k1 is not None and k1 >= 0 else None
    k["E1_reason"] = "intact" if k1 is not None and k1 >= 0 else ("not_intact" if k1 == -1 else "no_new_result")
    # E2: close > SMA100
    k["E2"] = next((j for j in range(t + 1, last + 1) if c[j] > sum(c[j - 99:j + 1]) / 100), None)
    # E3: from E1's trigger day, close > SMA50
    k["E3"] = None if k["E1"] is None else next((j for j in range(k["E1"], last + 1) if c[j] > sum(c[j - 49:j + 1]) / 50), None)
    # E4: close >= 1.15 x lowest close since the event (inclusive)
    lo, k4 = c[t], None
    for j in range(t + 1, last + 1):
        lo = min(lo, c[j])
        if c[j] >= 1.15 * lo: k4 = j; break
    k["E4"] = k4
    # E5 legs (trigger days)
    k["E5"] = (t, t + 63 if t + 63 <= n - 2 else None, k["E2"] if k["E2"] is not None else (t + WIN if t + WIN <= n - 2 else None))
    return k


def run(market, W, events_csv, out_csv):
    mk = Market(market, W); f = mk.f
    rows = [r for r in csv.DictReader(open(events_csv)) if r["class"] == "intact"]
    out, probs = [], collections.Counter()
    for r in rows:
        co = mk.company(r)
        if co is None: probs["no_prices"] += 1; continue
        px, qd = co
        ed = dt.date.fromisoformat(r["event_date"])
        try: t = px["d"].index(ed)
        except ValueError: probs["event_day_not_found"] += 1; continue
        if str(px["d"][t + 1]) != r["entry_date"]: probs["entry_mismatch"] += 1
        L_ev = f["known_L"](qd, ed)
        if f["classify"](f["fundamentals"](qd, L_ev)) != "intact": probs["reclass_mismatch"] += 1
        k = triggers(mk, px, qd, t, L_ev)
        base = {"symbol": r["symbol"], "event_date": r["event_date"], "cheap": r["cheap"], "market_wide": r["market_wide"]}
        for rule in RULES:
            rec = dict(base, rule=rule, entered=False, trigger_date="", entry_date="", ret12="", bench12="", ex12="",
                       ret6="", bench6="", ex6="", maxdd="", mature12=False, mature6=False, days_wait="",
                       note=k["E1_reason"] if rule in ("E1", "E3") else "")
            if rule == "E5":
                legs = k["E5"]
                if any(x is None for x in legs): probs["E5_leg_beyond_data"] += 1; out.append(rec); continue
                rec.update(entered=True, trigger_date=str(px["d"][legs[0]]), entry_date=str(px["d"][legs[0] + 1]),
                           days_wait=0, note="E2_leg" if k["E2"] is not None else "day252_leg")
                o12 = [outcome(mk, px, x + 1, 365) for x in legs]; o6 = [outcome(mk, px, x + 1, 182) for x in legs]
                if all(o is not None for o in o12):
                    rec.update(mature12=True, ret12=st.mean(o[0] for o in o12), bench12=st.mean(o[1] for o in o12),
                               ex12=st.mean(o[2] for o in o12), maxdd=st.mean(o[3] for o in o12))
                if all(o is not None for o in o6):
                    rec.update(mature6=True, ret6=st.mean(o[0] for o in o6), bench6=st.mean(o[1] for o in o6),
                               ex6=st.mean(o[2] for o in o6))
                out.append(rec); continue
            kk = k[rule]
            if kk is None: out.append(rec); continue
            i = kk + 1
            rec.update(entered=True, trigger_date=str(px["d"][kk]), entry_date=str(px["d"][i]), days_wait=kk - t)
            o12, o6 = outcome(mk, px, i, 365), outcome(mk, px, i, 182)
            if o12: rec.update(mature12=True, ret12=o12[0], bench12=o12[1], ex12=o12[2], maxdd=o12[3])
            if o6: rec.update(mature6=True, ret6=o6[0], bench6=o6[1], ex6=o6[2])
            out.append(rec)
    cols = list(out[0].keys())
    with open(out_csv, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols); w.writeheader()
        for x in out: w.writerow({a: (round(b, 6) if isinstance(b, float) else b) for a, b in x.items()})
    print(market, "intact events", len(rows), "rows", len(out), "problems", dict(probs), "->", out_csv)
    return out, probs


if __name__ == "__main__":
    run(*sys.argv[1:5])
