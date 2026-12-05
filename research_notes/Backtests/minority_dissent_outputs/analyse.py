#!/usr/bin/env python3
"""Minority-dissent test (backlog #21) - step 2: flags, primary cohort test, secondary event study, sensitivities.

    python3 -I research_notes/Backtests/minority_dissent_outputs/analyse.py

Frozen plan: research_notes/Backtests/minority_dissent_prereg_DRAFT.md, "FROZEN DEFINITIONS - 05-Dec-2026" (commit
4fd8884). Inputs: frame.csv, resolutions.csv, meetings.csv, price_map.csv (this folder); the panel
(solvency_india_outputs/panel.csv); Yahoo prices in ~/fein-data/votes/prices; Screener price series of the panel build
(env BT_SOLV_IN) for names Yahoo no longer carries. Writes flags.csv, row_flags.csv, events.csv, results.json.

Interpretations fixed in this script before any outcome was computed (the frozen text leaves them open):
  * CI = 95% percentile bootstrap (two-sided); "excluding 0" = both ends on the same side of 0.
  * Primary T = the panel's snapshot date for FY2018 rows (30-Sep-2018, tools/backtests/solvency_india/common.py SNAPS).
  * Row status: flagged if any qualifying resolution in [01-Apr-2017, T]; otherwise "unknown" if the company has no BSE
    code, no meeting at all in the window, any meeting there without readable votes, or a flag-set resolution whose numbers
    fail the accounting checks; otherwise unflagged. Unknown rows are reported and left out (sensitivity: as unflagged).
  * s.180 = votes.py category s180_borrowing_charge (borrowing limits and the charge/mortgage that secures them);
    asset sales (s.180(1)(a) disposal) are their own category, in the set (sensitivity: out).
  * Promoter share of a meeting (D5) = max over its resolutions of promoter shares held / all shares held.
  * Event-study return: close on the last trading day <= meeting date to the last close <= meeting + 3 years;
    annualised excess = CAGR(stock) - CAGR(Nifty 500 TRI proxy ^CRSLDX, price index) over the same dates. Yahoo adjclose
    (dividends in) where available. Series that stop > 31 days before the end: if the panel marks the company o_fail=1,
    multiple 0 (the row rule); otherwise exit at the last price, annualised over the held period. Events are unweighted.
    Statistic = mean over flagged events of (event excess - mean excess of unflagged company-meetings in the same
    calendar quarter); quarters without unflagged meetings drop the event.
Research, not SEBI-registered advice."""
import csv
import datetime as dt
import json
import os
import random
import re

OUT = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(OUT, "..", "..", ".."))
PANEL = os.path.join(ROOT, "research_notes", "Backtests", "solvency_india_outputs", "panel.csv")
PRICES = os.path.expanduser("~/fein-data/votes/prices")
SOLV = os.environ.get("BT_SOLV_IN", "/tmp/claude-0/-home-user-fein/5b06430f-c120-564f-b9b0-6102d4d6d193/scratchpad/bt_solv_in")
SEED, B = 20261205, 10000
W0, W1 = dt.date(2017, 4, 1), dt.date(2021, 3, 31)
T18 = dt.date(2018, 9, 30)
KMP = re.compile(r"managing director|whole[- ]?time|executive director|chairman|\bceo\b|\bcfo\b|key managerial|promoter|"
                 r"chief executive|chief financial|company secretary|executive chairman", re.I)
BASE_SET = {"related_party", "s186_loans_investments", "s180_borrowing_charge", "scheme", "preferential",
            "remuneration", "asset_sale"}


def f(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def D(s):
    return dt.date.fromisoformat(s[:10])


# ------------------------------------------------------------------ resolutions -> qualifying flags

def load_res():
    rows = list(csv.DictReader(open(os.path.join(OUT, "resolutions.csv"))))
    for r in rows:
        for c in ("p", "i", "ni"):
            for k in ("held", "polled", "for", "against"):
                r[f"{c}_{k}"] = f(r[f"{c}_{k}"])
        try:
            r["np_turnout"] = (r["i_polled"] + r["ni_polled"]) / (r["i_held"] + r["ni_held"])
        except (TypeError, ZeroDivisionError):
            r["np_turnout"] = None
        try:
            r["prom_share"] = r["p_held"] / (r["p_held"] + r["i_held"] + r["ni_held"])
        except (TypeError, ZeroDivisionError):
            r["prom_share"] = None
        r["npa"] = f(r["np_against_pct"])
        r["date"] = D(r["meeting_date"])
        txt = r.get("res_text_full") or r["res_text"]
        cat = r["category"]
        # D3 narrowing
        if cat == "preferential":
            r["in_set"] = r["promoter_interested"] == "yes"
        elif cat == "remuneration":
            r["in_set"] = r["promoter_interested"] == "yes" or bool(KMP.search(txt))
        else:
            r["in_set"] = cat in BASE_SET
    return rows


def meeting_key(r):
    return (r["key"], r["meeting_date"], r["meeting_type"])


def qualifies(r, th=25.0, turnout=0.05, asset=True, cats=None):
    if r["check"] != "ok":
        return False
    if cats is not None:
        if r["category"] not in cats:
            return False
    elif not r["in_set"] or (not asset and r["category"] == "asset_sale"):
        return False
    return (r["npa"] or 0) >= th and (r["np_turnout"] or 0) >= turnout


def meetings_table(res, mrows, cfg):
    """{meeting key: dict(status, flagged, prom_share, ...)} under one configuration."""
    out = {}
    for m in mrows:
        k = (m["key"], m["meeting_date"], m["meeting_type"])
        out[k] = {"key": m["key"], "date": D(m["meeting_date"]), "status": "ok" if m["status"] == "ok" else "unknown",
                  "flagged": False, "uncertain": False, "prom_share": None, "n_flag": 0}
    for r in res:
        k = meeting_key(r)
        if k not in out:          # PDF rows of a gap meeting share its date/type; anything else is a bug
            raise SystemExit(f"resolution without meeting: {k}")
        m = out[k]
        if r["prom_share"] is not None:
            m["prom_share"] = max(m["prom_share"] or 0, r["prom_share"])
        if qualifies(r, **cfg["q"]):
            m["flagged"] = True
            m["n_flag"] += 1
        elif r["check"] != "ok" and (r["in_set"] if cfg["q"].get("cats") is None else r["category"] in cfg["q"]["cats"]):
            m["uncertain"] = True
    for m in out.values():
        m["guard_drop"] = cfg["guard"] and m["prom_share"] is not None and m["prom_share"] < 0.10
    return out


# ------------------------------------------------------------------ frame / panel

def load_frame():
    fr = list(csv.DictReader(open(os.path.join(OUT, "frame.csv"))))
    cov = {r["key"]: r for r in csv.DictReader(open(os.path.join(OUT, "coverage.csv")))}
    panel = {}
    for r in csv.DictReader(open(PANEL)):
        panel[(r["key"], r["snap"])] = r
    rows = []
    for x in fr:
        p = panel[(x["key"], x["snap"])]
        R = f(p["r5"]); fail = p["o_fail"] == "1"
        if R is None:
            R = 0.0                       # card_strictness row rule: failure without r5 -> 0
        rows.append(dict(key=x["key"], name=x["name"], snap=x["snap"], slug=x["slug"], scrip=x["scrip"],
                         w=float(p["weight"]), mcap=f(p["mcap"]), R=R, winner=1 if R >= 3 else 0, fail=int(fail),
                         cov=cov.get(x["key"], {}).get("status", "")))
    return rows


def row_status(row, mt, start, end):
    if not row["scrip"]:
        return "unknown:no_bse_code"
    if not row["cov"].startswith("done"):
        return "unknown:not_extracted"
    ms = [m for m in mt.values() if m["key"] == row["key"] and start <= m["date"] <= end and not m["guard_drop"]]
    if any(m["flagged"] for m in ms):
        return "flagged"
    allms = [m for m in mt.values() if m["key"] == row["key"] and start <= m["date"] <= end]
    if not allms:
        return "unknown:no_meeting_in_window"
    if any(m["status"] != "ok" for m in ms):
        return "unknown:unreadable_meeting"
    if any(m["uncertain"] for m in ms):
        return "unknown:flag_set_row_fails_checks"
    return "unflagged"


# ------------------------------------------------------------------ primary

def wmean(pairs):
    sw = sum(w for w, _ in pairs)
    return sum(w * v for w, v in pairs) / sw if sw else None


def diffs(rows):
    fl = [r for r in rows if r["flag"]]
    un = [r for r in rows if not r["flag"]]
    if not fl or not un:
        return None
    o = {}
    for k in ("R", "winner", "fail"):
        a = wmean([(r["w"], r[k]) for r in fl]); b = wmean([(r["w"], r[k]) for r in un])
        o[k + "_flagged"], o[k + "_unflagged"], o[k + "_diff"] = a, b, a - b
    o["n_flagged"], o["n_unflagged"] = len(fl), len(un)
    return o


def ci(v):
    v = sorted(v)
    if not v:
        return None
    return [v[int(0.025 * len(v))], v[min(len(v) - 1, int(0.975 * len(v)))]]


def boot_primary(rows):
    rng = random.Random(SEED)
    by = {}
    for r in rows:
        by.setdefault(r["key"], []).append(r)
    keys = sorted(by)
    acc = {"R_diff": [], "winner_diff": [], "fail_diff": []}
    skipped = 0
    for _ in range(B):
        s = [r for k in (rng.choice(keys) for _ in keys) for r in by[k]]
        d = diffs(s)
        if d is None:
            skipped += 1
            continue
        for k in acc:
            acc[k].append(d[k])
    return {k: ci(v) for k, v in acc.items()}, skipped


def terciles(rows):
    m = sorted(r["mcap"] for r in rows)
    c1, c2 = m[len(m) // 3], m[2 * len(m) // 3]
    for r in rows:
        r["terc"] = 1 if r["mcap"] < c1 else (2 if r["mcap"] < c2 else 3)
    return [round(c1, 1), round(c2, 1)]


def primary(frame, mt, with_boot=True, unknown_as_unflagged=False):
    rows = [dict(r) for r in frame if r["snap"] == "FY2018"]
    for r in rows:
        r["status"] = row_status(r, mt, W0, T18)
    st = {}
    for r in rows:
        st[r["status"]] = st.get(r["status"], 0) + 1
    use = [r for r in rows if r["status"] in ("flagged", "unflagged") or (unknown_as_unflagged and r["status"].startswith("unknown"))]
    for r in use:
        r["flag"] = r["status"] == "flagged"
    out = {"status_counts": st, "n_used": len(use), "companies_flagged": sorted(r["name"] for r in use if r["flag"])}
    out["all"] = diffs(use)
    if with_boot and out["all"]:
        out["all"]["ci95"], out["all"]["boot_skipped"] = boot_primary(use)
    cuts = terciles(use)
    out["tercile_cuts_mcap_cr"] = cuts
    out["by_tercile"] = {}
    for t in (1, 2, 3):
        sub = [r for r in use if r["terc"] == t]
        d = diffs(sub)
        if d and with_boot:
            d["ci95"], d["boot_skipped"] = boot_primary(sub)
        out["by_tercile"][t] = d if d else {"n_flagged": sum(r["flag"] for r in sub), "n_unflagged": sum(not r["flag"] for r in sub)}
    return out, rows


def primary_pass(p):
    a = p.get("all")
    if not a or "ci95" not in a:
        return False, "no flagged rows"
    r5 = a["R_diff"] <= -0.5 and a["ci95"]["R_diff"] and a["ci95"]["R_diff"][1] < 0
    fl = a["fail_diff"] >= 0.10 and a["ci95"]["fail_diff"] and a["ci95"]["fail_diff"][0] > 0
    return bool(r5 or fl), f"r5 test {'pass' if r5 else 'fail'}, o_fail test {'pass' if fl else 'fail'}"


# ------------------------------------------------------------------ prices / event study

_PX = {}


def yahoo(t):
    if t in _PX:
        return _PX[t]
    fn = os.path.join(PRICES, t.replace("/", "_").replace("^", "IDX_") + ".json")
    s = []
    try:
        r = json.load(open(fn))["chart"]["result"][0]
        ts = r["timestamp"]; adj = (r["indicators"].get("adjclose") or [{}])[0].get("adjclose") or r["indicators"]["quote"][0]["close"]
        for t_, p in zip(ts, adj):
            if p is not None and p > 0:
                s.append((dt.datetime.utcfromtimestamp(t_ + 19800).date(), float(p)))
    except (OSError, KeyError, IndexError, TypeError, ValueError):
        s = []
    _PX[t] = s
    return s


def screener(slug):
    fn = os.path.join(SOLV, "sc", slug, "chart.json")
    try:
        for ds in json.load(open(fn)).get("datasets", []):
            if ds["metric"] == "Price":
                return [(D(a), float(b)) for a, b, *_ in ds["values"] if b not in (None, "") and float(b) > 0]
    except (OSError, ValueError):
        pass
    return []


def at_or_before(s, d):
    lo = [x for x in s if x[0] <= d]
    return lo[-1] if lo else None


def three_year(s, idx, t0, failed):
    """(annualised excess, stock multiple, how) or None."""
    a = at_or_before(s, t0)
    if not a or (t0 - a[0]).days > 10:
        return None
    end = dt.date(t0.year + 3, t0.month, min(t0.day, 28)) if t0.month == 2 else dt.date(t0.year + 3, t0.month, t0.day)
    b = at_or_before(s, end)
    ia, ib = at_or_before(idx, t0), at_or_before(idx, end)
    if (end - b[0]).days <= 31:
        yrs = (b[0] - a[0]).days / 365.25
        m = b[1] / a[1]; im = ib[1] / ia[1]
        how = "full"
    elif failed:
        m, how, yrs = 0.0, "stopped_o_fail_zero", 3.0
        im = ib[1] / ia[1]
    else:
        yrs = (b[0] - a[0]).days / 365.25
        if yrs < 0.25:
            return None
        m = b[1] / a[1]
        ib = at_or_before(idx, b[0]); im = ib[1] / ia[1]
        how = "stopped_last_price"
    cs = (m ** (1 / yrs) - 1) if m > 0 else -1.0
    ci_ = im ** (1 / yrs) - 1
    return cs - ci_, m, how


def quarter(d):
    return f"{d.year}Q{(d.month - 1) // 3 + 1}"


def events(frame, mt):
    pm = {r["key"]: r["yahoo"] for r in csv.DictReader(open(os.path.join(OUT, "price_map.csv")))}
    failed = {}
    slug = {}
    for r in frame:
        failed[r["key"]] = failed.get(r["key"], 0) or r["fail"]
        slug[r["key"]] = r["slug"]
    idx = yahoo("^CRSLDX")
    ev = []
    for k, m in mt.items():
        if m["guard_drop"] or m["status"] != "ok" or m["uncertain"] and not m["flagged"]:
            continue
        if not (W0 <= m["date"] <= W1):
            continue
        key = m["key"]
        s = yahoo(pm[key]) if pm.get(key) else []
        src = "yahoo_adj" if s else "screener_price"
        if not s:
            s = screener(slug[key])
        x = three_year(s, idx, m["date"], failed[key]) if s else None
        ev.append({"key": key, "date": m["date"].isoformat(), "q": quarter(m["date"]), "flag": m["flagged"],
                   "excess": x[0] if x else None, "mult": x[1] if x else None, "how": x[2] if x else "no_price",
                   "src": src})
    return ev


def ev_stat(ev):
    qm = {}
    for e in ev:
        if not e["flag"] and e["excess"] is not None:
            qm.setdefault(e["q"], []).append(e["excess"])
    ds, raw = [], []
    for e in ev:
        if e["flag"] and e["excess"] is not None and e["q"] in qm:
            ds.append(e["excess"] - sum(qm[e["q"]]) / len(qm[e["q"]]))
            raw.append(e["excess"])
    if not ds:
        return None
    return {"diff_vs_same_q_unflagged_pp_yr": 100 * sum(ds) / len(ds), "flagged_excess_vs_n500_pp_yr": 100 * sum(raw) / len(raw),
            "unflagged_excess_vs_n500_pp_yr": 100 * sum(x for v in qm.values() for x in v) / sum(len(v) for v in qm.values()),
            "n_flag_events": len(ds), "n_unflagged_events": sum(len(v) for v in qm.values()),
            "n_flag_companies": len({e["key"] for e in ev if e["flag"] and e["excess"] is not None and e["q"] in qm})}


def boot_ev(ev):
    rng = random.Random(SEED)
    by = {}
    for e in ev:
        by.setdefault(e["key"], []).append(e)
    keys = sorted(by)
    acc, skipped = [], 0
    for _ in range(B):
        s = [e for k in (rng.choice(keys) for _ in keys) for e in by[k]]
        d = ev_stat(s)
        if d is None:
            skipped += 1
            continue
        acc.append(d["diff_vs_same_q_unflagged_pp_yr"])
    return ci(acc), skipped


def secondary(frame, mt, with_boot=True):
    ev = events(frame, mt)
    o = ev_stat(ev) or {}
    if o and with_boot:
        o["ci95"], o["boot_skipped"] = boot_ev(ev)
    o["n_no_price"] = sum(e["excess"] is None for e in ev)
    o["how"] = {}
    for e in ev:
        if e["flag"]:
            o["how"][e["how"]] = o["how"].get(e["how"], 0) + 1
    return o, ev


def secondary_pass(s):
    if not s or "ci95" not in s or not s["ci95"]:
        return False
    return s["diff_vs_same_q_unflagged_pp_yr"] <= -5 and s["ci95"][1] < 0


# ------------------------------------------------------------------ main

def cfg(**kw):
    c = {"q": {"th": 25.0, "turnout": 0.05, "asset": True, "cats": None}, "guard": True}
    for k, v in kw.items():
        if k == "guard":
            c["guard"] = v
        else:
            c["q"][k] = v
    return c


def main():
    res = load_res()
    mrows = list(csv.DictReader(open(os.path.join(OUT, "meetings.csv"))))
    frame = load_frame()
    results = {"frozen_at": "4fd8884", "bootstrap": {"draws": B, "seed": SEED, "ci": "95% percentile, by company"}}
    base = cfg()
    mt = meetings_table(res, mrows, base)
    # flag list (base definition) for the hand check
    fl = [r for r in res if qualifies(r)]
    with open(os.path.join(OUT, "flags.csv"), "w", newline="") as fh:
        cols = ["key", "name", "scrip", "meeting_date", "meeting_type", "res_no", "category", "promoter_interested", "res_type",
                "np_against_pct", "headline_against_pct", "np_turnout", "prom_share", "i_held", "i_polled", "i_against",
                "ni_held", "ni_polled", "ni_against", "p_held", "p_polled", "p_against", "source", "doc", "guard_drop", "res_text_full"]
        w = csv.DictWriter(fh, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        for r in fl:
            w.writerow(dict(r, np_turnout=round(r["np_turnout"], 4), prom_share=round(r["prom_share"] or 0, 4),
                            guard_drop=int(mt[meeting_key(r)]["guard_drop"])))
    results["extraction"] = {
        "meetings": len(mrows), "meetings_ok": sum(m["status"] == "ok" for m in mrows),
        "meetings_unknown": sum(m["status"] != "ok" for m in mrows),
        "meetings_by_source": {s: sum(m["source"] == s for m in mrows) for s in ("xbrl", "pdf", "none")},
        "resolutions": len(res), "resolutions_check_ok": sum(r["check"] == "ok" for r in res),
        "flag_set_resolutions": sum(r["in_set"] for r in res),
        "qualifying_resolutions": len(fl), "qualifying_meetings": sum(m["flagged"] for m in mt.values()),
        "qualifying_meetings_guard_dropped": sum(m["flagged"] and m["guard_drop"] for m in mt.values()),
        "qualifying_by_category": {c: sum(r["category"] == c for r in fl) for c in sorted({r["category"] for r in fl})},
        "single_holder_proxy": sum(1 for r in fl if (r["i_against"] + r["ni_against"]) <= 0.02 * (r["i_held"] + r["ni_held"])),
        "single_category_dissent": sum(1 for r in fl if min(r["i_against"], r["ni_against"]) == 0),
    }
    p, prow = primary(frame, mt)
    p["pass"], p["pass_detail"] = primary_pass(p)
    results["primary"] = p
    s, ev = secondary(frame, mt)
    s["pass"] = secondary_pass(s)
    results["secondary"] = s
    with open(os.path.join(OUT, "row_flags.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["key", "name", "snap", "w", "mcap", "status", "R", "winner", "fail"], extrasaction="ignore")
        w.writeheader()
        w.writerows(prow)
    with open(os.path.join(OUT, "events.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(ev[0]))
        w.writeheader()
        w.writerows(ev)
    # decision rule (verbatim): both -> adopted; one -> promising; none -> not adopted
    if p["pass"] and s["pass"]:
        verdict = "adopted as soft flag"
    elif p["pass"] or s["pass"]:
        verdict = "promising, re-test forward"
    else:
        verdict = "not adopted"
    results["verdict"] = verdict
    # sensitivities (descriptive; no decision weight)
    sens = {}
    for name, c in (("turnout_10pct", cfg(turnout=0.10)), ("threshold_15", cfg(th=15.0)), ("threshold_35", cfg(th=35.0)),
                    ("asset_sales_excluded", cfg(asset=False)), ("control_guard_off", cfg(guard=False)),
                    ("director_appointment_exploratory", cfg(cats={"director_appointment"}))):
        m2 = meetings_table(res, mrows, c)
        p2, _ = primary(frame, m2)
        s2, _ = secondary(frame, m2)
        sens[name] = {"primary": {k: p2[k] for k in ("status_counts", "n_used", "all")}, "primary_pass": primary_pass(p2)[0],
                      "secondary": s2, "secondary_pass": secondary_pass(s2)}
    p3, _ = primary(frame, mt, unknown_as_unflagged=True)
    sens["unknown_rows_as_unflagged"] = {"primary": {k: p3[k] for k in ("status_counts", "n_used", "all")}, "primary_pass": primary_pass(p3)[0]}
    results["sensitivities"] = sens
    json.dump(results, open(os.path.join(OUT, "results.json"), "w"), indent=1, default=str)
    print(json.dumps({k: results[k] for k in ("extraction", "verdict")}, indent=1, default=str))
    print("primary:", json.dumps(p["all"], default=str), p["pass_detail"], p["status_counts"])
    print("secondary:", json.dumps(s, default=str))


if __name__ == "__main__":
    main()
