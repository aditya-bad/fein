"""Card strictness test: historical yes-rate of decision card v1.5 on the L48 India non-fin panel.
Pre-registration: research_notes/Backtests/card_strictness_prereg.md (committed b77ea7f before this script was run).
Run from the repo root:  python3 research_notes/Backtests/card_strictness_outputs/card_strictness.py
Uses tools/decision/decision_card.py and tools/valuation/worksheet.py as a library (read-only); temp inputs go to a
temporary directory. Writes panel_cards.csv, live_cards.csv and results.json next to this script."""
import csv, glob, json, math, os, random, sys, tempfile, contextlib, io

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
OUT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ROOT, "tools", "decision"))
import decision_card as dc  # noqa: E402

BT = os.path.join(ROOT, "research_notes", "Backtests")
f = lambda x: float(x) if x not in ("", None) else None  # noqa: E731
TMP = tempfile.mkdtemp(prefix="card_strict_")

VARIANTS = {
    "P":  [("bear", 0.25, 0.04, 0.04, 0.80), ("base", 0.50, 0.10, 0.07, 1.00), ("bull", 0.20, 0.20, 0.10, 1.15)],
    "S1": [("bear", 0.25, 0.04, 0.04, 0.80), ("base", 0.50, 0.10, 0.07, 1.00), ("bull", 0.20, 0.20, 0.10, 1.15)],
    "S2": [("bear", 0.25, 0.08, 0.05, 0.80), ("base", 0.50, 0.18, 0.10, 1.00), ("bull", 0.20, 0.30, 0.12, 1.15)],
}


def load():
    pledge = {}
    for r in csv.DictReader(open(os.path.join(BT, "hard_filters_india_v2_outputs", "panel_v2.csv"))):
        pledge[(r["key"], r["snap"])] = f(r["pledge"])
    rows = []
    for r in csv.DictReader(open(os.path.join(BT, "solvency_india_outputs", "panel.csv"))):
        m = f(r["mcap"])
        if m is None or not (1000 <= m <= 20000):
            continue
        R = f(r["r5"]); fail = r["o_fail"] == "1"
        if R is None:
            if not fail:
                continue
            R = 0.0
        pl = pledge.get((r["key"], r["snap"]))
        rows.append(dict(key=r["key"], name=r["name"], snap=r["snap"], fy0=r["fy0"], w=float(r["weight"]), mcap=m,
                         ebit=f(r["ebit"]), interest=f(r["interest"]) or 0.0, fcf=f(r["fcf"]) or 0.0,
                         nw=f(r["net_worth"]), debt0=f(r["debt0"]) or 0.0, cash=f(r["cash"]) or 0.0,
                         icr=f(r["icr"]), pledge=(pl / 100.0 if pl is not None else None), R=R, bl=fail))
    return rows


def worksheet(r, variant, price=None):
    ebit = r["ebit"]; pat = (ebit - r["interest"]) * 0.75
    margin = ebit * 0.75 / (10 * ebit)
    den = (r["nw"] or 0) + r["debt0"] - r["cash"]
    roiic = 0.40 if den <= 0 else min(max(ebit * 0.75 / den, 0.08), 0.40)
    own_pe = min(max(r["mcap"] / pat, 5), 50)
    sc = []
    for name, p, g0, g1, mk in VARIANTS[variant]:
        sc.append({"name": name, "prob": p, "growth": g0, "growth_end": g1, "margin_end": margin * mk,
                   "exit_pe": own_pe if variant == "S1" else "dcf"})
    return {"company": r["name"], "ticker": "HIST", "market": "india",
            "practice": True, "currency": "INR", "units": "INR cr", "as_of": r["fy0"],
            "price": price or r["mcap"], "shares": 1.0, "net_debt": r["debt0"] - r["cash"],
            "base": {"fy": r["snap"], "revenue": 10 * ebit, "ebitda": ebit, "ebit": ebit, "pat": pat, "fcf": r["fcf"]},
            "tax_rate": 0.25, "roiic": roiic, "years": 10, "payout_of_fcf": 1.0, "dispersion": 0.35,
            "base_case": {"name": "base", "growth": sc[1]["growth"], "growth_end": sc[1]["growth_end"],
                          "margin_end": sc[1]["margin_end"], "exit_pe": sc[1]["exit_pe"]},
            "scenarios": sc, "blowup": {"prob": 0.05, "multiple": 0.10},
            "twin_engine": {"targets": [2, 3, 5], "horizon": 5}, "notes": ["mechanical historical input"]}


def card(r):
    return {"worksheet": "ws.json", "decision_date": r["fy0"], "practice": True, "analyst": "mechanical",
            "thesis": "mechanical historical card", "variant_view": None,
            "stage2": {"source": "not checked historically; assumed pass",
                       "hard": [{"rule": "all hard filters", "status": "pass", "evidence": "assumed"}], "graded": []},
            "stage3": {"pead": {"applicable": False, "note": "not observable"}, "credibility": {}, "detectors": []},
            "stage4": {"soft_flags": [], "override_log": []},
            "survival": {"pledge_pct_of_promoter": r["pledge"], "interest_cover": r["icr"], "already_owned": False,
                         "is_financial": False, "core_asset_threat": None},
            "tail_anchor": {"base_weight": 0.5, "evidence": None},
            "base_rate_class": "india_nonfin_1000_20000cr_5y",
            "sizing": {"tier": "satellite", "kelly_fraction": 0.25, "max_pct_at_cost": None, "portfolio_value": 1.0,
                       "adv_value": None, "adv_pct": 0.10, "days_to_exit": 5},
            "kill_criteria": [{"if": "x", "measure": "x", "by": "2030-01-01"}], "pre_mortem": ["x"], "review_date": None}


def run_card(cd, wsd, d=TMP):
    wp = os.path.join(d, "ws.json"); cp = os.path.join(d, "card.json")
    json.dump(wsd, open(wp, "w")); json.dump(cd, open(cp, "w"))
    with contextlib.redirect_stderr(io.StringIO()):
        F, recs, wres = dc.build(cd, cp)
    dec = [x for x in recs if x["type"] == "decision"][-1]["data"]
    return dec, wres


def evaluate(r, variant):
    out = {"variant": variant}
    if r["ebit"] is None or r["ebit"] <= 0 or (r["ebit"] - r["interest"]) <= 0:
        out.update(yes=False, reason="not buildable", ev_anc=None, ev_raw=None, hurdle=None, fstar=None, size=0.0)
        return out
    try:
        dec, wres = run_card(card(r), worksheet(r, variant))
    except (ValueError, ZeroDivisionError) as ex:   # DEVIATION 1: worksheet crashes when a scenario mult5 <= 0
        out.update(yes=False, reason="worksheet error (scenario multiple <= 0)", err=str(ex), ev_anc=None, ev_raw=None, hurdle=None,
                   fstar=None, size=0.0)
        return out
    sc = wres["scenarios"]
    blocked = [g["gate"] for g in dec["gates"] if g["blocks"]]
    size = dec["size_after_gates"]
    if size > 0:
        reason = "yes"
    elif "Expected value vs hurdle" in blocked:
        reason = "EV gate"
    elif not blocked and (dec["kelly_f_star"] or 0) <= 0:
        reason = "Kelly f*=0"
    else:
        reason = "other gate: " + "; ".join(blocked)
    out.update(yes=size > 0, reason=reason, ev_anc=dec["ev_mult5_anchored"], ev_raw=dec["ev_mult5_raw"],
               hurdle=sc.get("hurdle_mult5"), fstar=dec["kelly_f_star"], size=size,
               surv=dec["survival_cap"]["status"], irr_base=wres["reverse"].get("implied_coe_base", wres["reverse"].get("irr_base")),
               dcf_pe5_base=[s["dcf_pe5"] for s in sc["scenarios"] if s["name"] == "base"][0])
    return out


def break_even(r, variant="P"):
    """Price (as a fraction of the actual price) at which the card first says yes. None if not found in [0.02, 50]."""
    def yes_at(k):
        try:
            dec, _ = run_card(card(r), worksheet(r, variant, price=r["mcap"] * k))
        except (ValueError, ZeroDivisionError):
            return False
        return dec["size_after_gates"] > 0
    lo, hi = 0.02, 50.0
    if not yes_at(lo):
        return None
    if yes_at(hi):
        return hi
    for _ in range(25):
        mid = math.sqrt(lo * hi)
        if yes_at(mid):
            lo = mid
        else:
            hi = mid
    return lo


# ----------------------------------------------------------------------------- metrics

def wmean(xs):
    W = sum(w for w, _ in xs)
    return sum(w * v for w, v in xs) / W if W else None


def metrics(rows, res):
    yes = [(r["w"], r) for r, e in zip(rows, res) if e["yes"]]
    no = [(r["w"], r) for r, e in zip(rows, res) if not e["yes"]]
    allr = [(r["w"], r) for r in rows]
    m = {}
    m["yes_rate"] = wmean([(w, 1.0 if e["yes"] else 0.0) for (w, r), e in zip(allr, res)])
    t3 = [(r["w"], 1.0 if e["yes"] else 0.0) for r, e in zip(rows, res) if r["R"] >= 3]
    m["sensitivity"] = wmean(t3) if t3 else None
    p_yes = wmean([(w, 1.0 if r["R"] >= 3 else 0.0) for w, r in yes]) if yes else None
    p_no = wmean([(w, 1.0 if r["R"] >= 3 else 0.0) for w, r in no]) if no else None
    m["precision"] = p_yes; m["ge3_rate_no"] = p_no
    m["lift"] = (p_yes / p_no) if (p_yes is not None and p_no) else None
    m["meanR_yes"] = wmean([(w, r["R"]) for w, r in yes]) if yes else None
    m["meanR_no"] = wmean([(w, r["R"]) for w, r in no]) if no else None
    m["meanR_diff"] = (m["meanR_yes"] - m["meanR_no"]) if m["meanR_yes"] is not None else None
    for lab, c in (("le_half", lambda r: r["R"] <= 0.5), ("blowup", lambda r: r["bl"])):
        m[lab + "_yes"] = wmean([(w, 1.0 if c(r) else 0.0) for w, r in yes]) if yes else None
        m[lab + "_no"] = wmean([(w, 1.0 if c(r) else 0.0) for w, r in no]) if no else None
    m["n_yes_rows"] = len(yes); m["n_rows"] = len(rows)
    return m


def bootstrap(rows, res, B=2000, seed=20261205):
    rng = random.Random(seed)
    by = {}
    for i, r in enumerate(rows):
        by.setdefault(r["key"], []).append(i)
    keys = sorted(by)
    acc = {}
    for _ in range(B):
        idx = [i for k in (rng.choice(keys) for _ in keys) for i in by[k]]
        m = metrics([rows[i] for i in idx], [res[i] for i in idx])
        for k, v in m.items():
            if v is not None:
                acc.setdefault(k, []).append(v)
    ci = {}
    for k, v in acc.items():
        v.sort()
        ci[k] = [v[int(0.05 * len(v))], v[int(0.95 * len(v)) - 1], len(v)]
    return ci


def reason_shares(rows, res, cond):
    tot = sum(r["w"] for r, e in zip(rows, res) if cond(r) and not e["yes"])
    out = {}
    for r, e in zip(rows, res):
        if cond(r) and not e["yes"]:
            out[e["reason"]] = out.get(e["reason"], 0) + r["w"] / tot
    return out


def auc(rows, res):
    pts = [(e["ev_anc"] / e["hurdle"] if e.get("ev_anc") else 0.0, r["R"] >= 3, r["w"]) for r, e in zip(rows, res)]
    pos = [(s, w) for s, y, w in pts if y]; neg = [(s, w) for s, y, w in pts if not y]
    num = sum(wp * wn * (1.0 if sp > sn else 0.5 if sp == sn else 0.0) for sp, wp in pos for sn, wn in neg)
    return num / (sum(w for _, w in pos) * sum(w for _, w in neg))


def spearman(rows, res):
    xs = [(e["ev_anc"] / e["hurdle"]) if e.get("ev_anc") else 0.0 for e in res]
    ys = [r["R"] for r in rows]
    def rank(v):
        o = sorted(range(len(v)), key=lambda i: v[i]); rk = [0.0] * len(v); i = 0
        while i < len(o):
            j = i
            while j + 1 < len(o) and v[o[j + 1]] == v[o[i]]:
                j += 1
            for k in range(i, j + 1):
                rk[o[k]] = (i + j) / 2.0
            i = j + 1
        return rk
    a, b = rank(xs), rank(ys); n = len(a); ma, mb = sum(a) / n, sum(b) / n
    cov = sum((x - ma) * (y - mb) for x, y in zip(a, b))
    return cov / math.sqrt(sum((x - ma) ** 2 for x in a) * sum((y - mb) ** 2 for y in b))


# ----------------------------------------------------------------------------- live cards

def live_cards():
    out = []
    for cp in sorted(glob.glob(os.path.join(ROOT, "tools", "decision", "live", "*_card.json"))):
        tick = os.path.basename(cp)[:-10]
        cd = dc._load_json(cp)
        with contextlib.redirect_stderr(io.StringIO()):
            F, recs, wres = dc.build(cd, cp)
        dec = [x for x in recs if x["type"] == "decision"][-1]["data"]
        sc = wres["scenarios"]
        hurdle = sc.get("hurdle_mult5")
        wpath = cd["worksheet"] if os.path.isabs(cd["worksheet"]) else os.path.join(os.path.dirname(cp), cd["worksheet"])
        raw_ws = dc._load_json(wpath)
        price0 = raw_ws["price"]

        def yes_at(k):
            w2 = dict(raw_ws); w2["price"] = price0 * k
            d = tempfile.mkdtemp(dir=TMP)
            wp = os.path.join(d, "ws.json")
            json.dump(w2, open(wp, "w"))
            c2 = dict(cd); c2["worksheet"] = wp
            with contextlib.redirect_stderr(io.StringIO()):
                _, r2, _ = dc.build(c2, os.path.join(d, "c.json"))
            dd = [x for x in r2 if x["type"] == "decision"][-1]["data"]
            return dd["size_after_gates"] > 0, [g["gate"] for g in dd["gates"] if g["blocks"]]
        lo, hi = 0.05, 1.0
        be = None
        if yes_at(lo)[0]:
            for _ in range(25):
                mid = math.sqrt(lo * hi)
                if yes_at(mid)[0]:
                    lo = mid
                else:
                    hi = mid
            be = lo
        out.append({"card": tick, "size": dec["size_after_gates"],
                    "blocking": "; ".join(g["gate"] for g in dec["gates"] if g["blocks"]),
                    "ev_raw": sc.get("ev_mult5"), "ev_anchored": dec["ev_mult5_anchored"], "hurdle": hurdle,
                    "gap": (dec["ev_mult5_anchored"] or sc.get("ev_mult5")) / hurdle - 1 if hurdle else None,
                    "breakeven_price_fall": (1 - be) if be else None, "kelly_f_star": dec["kelly_f_star"],
                    "irr_base": wres["reverse"].get("implied_coe_base", wres["reverse"].get("irr_base")), "survival": dec["survival_cap"]["status"],
                    "p_ge3": sc.get("p_ge_3x"),
                    "scen": "; ".join("%s %.0f%%→%.2fx" % (s["name"], 100 * s["prob"], s["mult5"] or 0)
                                      for s in sc["scenarios"])})
    return out


def main():
    rows = load()
    res = {v: [evaluate(r, v) for r in rows] for v in VARIANTS}
    be = [break_even(r) if res["P"][i]["reason"] == "yes" or res["P"][i]["reason"] == "EV gate" else None for i, r in enumerate(rows)]
    results = {"n_rows": len(rows), "n_companies": len(set(r["key"] for r in rows)),
               "ge3_rate": wmean([(r["w"], 1.0 if r["R"] >= 3 else 0.0) for r in rows]), "variants": {}}
    for v in VARIANTS:
        m = metrics(rows, res[v])
        m["ci90"] = bootstrap(rows, res[v])
        m["reasons_all_no"] = reason_shares(rows, res[v], lambda r: True)
        m["reasons_ge3_no"] = reason_shares(rows, res[v], lambda r: r["R"] >= 3)
        m["auc_ev_ratio_ge3"] = auc(rows, res[v]); m["spearman_ev_ratio_R"] = spearman(rows, res[v])
        # secondary: gate on raw EV
        raw_yes = [dict(e, yes=bool(e.get("ev_raw") and e["ev_raw"] >= e["hurdle"] and (e["fstar"] or 0) > 0))
                   for e in res[v]]
        m["yes_rate_rawEV"] = metrics(rows, raw_yes)["yes_rate"]
        m["by_cohort"] = {c: metrics([r for r in rows if r["snap"] == c],
                                     [e for r, e in zip(rows, res[v]) if r["snap"] == c]) for c in ("FY2016", "FY2018")}
        bld = [i for i, e in enumerate(res[v]) if e["reason"] != "not buildable"]   # prereg: excludes EBIT/PAT <= 0 only
        m["buildable_only"] = metrics([rows[i] for i in bld], [res[v][i] for i in bld])
        ratios = sorted(e["ev_anc"] / e["hurdle"] for e in res[v] if e.get("ev_anc"))
        m["ev_ratio_median"] = ratios[len(ratios) // 2]
        r3 = sorted(e["ev_anc"] / e["hurdle"] for r, e in zip(rows, res[v]) if e.get("ev_anc") and r["R"] >= 3)
        m["ev_ratio_median_ge3"] = r3[len(r3) // 2] if r3 else None
        results["variants"][v] = m
    falls = sorted(1 - k for k in be if k is not None and k < 1)
    falls3 = sorted(1 - k for r, k in zip(rows, be) if k is not None and k < 1 and r["R"] >= 3)
    results["breakeven_P"] = {"median_fall_all_no": falls[len(falls) // 2] if falls else None,
                              "median_fall_ge3_no": falls3[len(falls3) // 2] if falls3 else None,
                              "n": len(falls), "n_ge3": len(falls3)}
    with open(os.path.join(OUT, "panel_cards.csv"), "w", newline="") as fh:
        wr = csv.writer(fh)
        wr.writerow(["key", "name", "snap", "weight", "mcap", "pe_T", "R5", "blowup"] +
                    ["%s_%s" % (v, k) for v in VARIANTS for k in ("yes", "reason", "ev_anc", "hurdle", "fstar", "size")] +
                    ["P_irr_base", "P_dcf_pe5_base", "P_breakeven_price_frac"])
        for i, r in enumerate(rows):
            pat = (r["ebit"] - r["interest"]) * 0.75 if r["ebit"] is not None else None
            row = [r["key"], r["name"], r["snap"], r["w"], r["mcap"], round(r["mcap"] / pat, 2) if pat and pat > 0 else "",
                   r["R"], int(r["bl"])]
            for v in VARIANTS:
                e = res[v][i]
                row += [int(e["yes"]), e["reason"], e.get("ev_anc"), e.get("hurdle"), e.get("fstar"), e.get("size")]
            row += [res["P"][i].get("irr_base"), res["P"][i].get("dcf_pe5_base"), be[i]]
            wr.writerow(row)
    live = live_cards()
    with open(os.path.join(OUT, "live_cards.csv"), "w", newline="") as fh:
        wr = csv.DictWriter(fh, fieldnames=list(live[0].keys()))
        wr.writeheader(); wr.writerows(live)
    results["live"] = live
    json.dump(results, open(os.path.join(OUT, "results.json"), "w"), indent=1, default=str)
    print(json.dumps({v: {k: results["variants"][v][k] for k in ("yes_rate", "sensitivity", "precision", "ge3_rate_no",
                                                                    "lift", "meanR_yes", "meanR_no", "n_yes_rows",
                                                                    "reasons_ge3_no", "yes_rate_rawEV")}
                      for v in VARIANTS}, indent=1, default=str))


if __name__ == "__main__":
    main()
