#!/usr/bin/env python3
"""Quality-dip v3 (prereg_v3_predictable_earnings.md, frozen at 101446e): do traits known at the dip predict that earnings hold?

Sample: v1 Intact events (30% threshold) with a measure-A label (held / flat / broke) in side_foresight_events.csv.
Outcome: held (A == 'held') vs not held (flat or broke).

The 9 traits (prereg list; implementation choices marked 'impl', all fixed before any outcome was looked at).
L = the latest quarter known at the event (v1 known_L: filing strictly before the event date). Quarters are loaded with the v1
loaders through entries.Market (eps_a = split-adjusted EPS, rev_rs, np_rs), exactly as foresight.py does.
  T1 eps_stab   share of the last 12 quarters q = L-11..L with TTM EPS(q) > TTM EPS(q-4) (TTM = 4 consecutive quarters).
                impl: computed over the quarters where both TTMs exist; needs >= 8 of 12, else missing.
  T2 eps_cv     sd / |mean| of quarterly EPS over L-11..L (sample sd). impl: needs >= 8 of 12 quarters and |mean| > 0.
  T3 rev_cons   number of the last 8 quarters q = L-7..L with revenue(q) / revenue(q-4) - 1 > 0. impl: all 8 needed.
  T4 margin_sd  sd of net margin (np / revenue) over L-11..L (sample sd). impl: quarters with revenue > 0, needs >= 8.
  T5 log_mcap   ln(market cap at the event), v1 event file (India mcap_cr, US mcap_bn; terciles are within-market).
  T6 drawdown   v1 'drawdown' at the event (close / 252-day high - 1; more negative = deeper fall).
  T7 market_wide  v1 flag (1 = index <= 0.9 x its 252-day high). impl: binary, so its 'terciles' are the two groups
                (top = 1, bottom = 0).
  T8 pe_rel     v1 pe / pe_median5y (missing when either is missing).
  T9 eps_yoy    v1 ttm_eps_yoy at the event.
Terciles (impl): within market, by average rank: tercile = min(3, floor(3 * (avg_rank - 0.5) / n) + 1) among events where the
trait is present, so tied values always share a tercile.
Logistic (impl): held ~ all 9 traits standardised (z-scores within the fitted sample), complete cases only, own IRLS (numpy),
Wald z = coef / se. A mean-imputed fit is printed as a sensitivity check only (not used for selection).
Selection (prereg): keep traits with |held-rate(top tercile) - held-rate(bottom tercile)| >= 10 pts AND the logistic coefficient
of the same sign with |z| >= 2; at most 3 (impl: if more than 3 pass, the 3 with the largest |z|).
Score (prereg 'average tercile rank'): for each chosen trait, tercile oriented so that 3 = the side with the higher India held
rate (for a positive-sign trait the tercile as is, for a negative one 4 - tercile); score = mean over the chosen traits
(impl: all chosen traits must be present). In each market the terciles are formed on that market's own events.
US confirmation: score terciles (same tie rule) -> top vs bottom held-rate gap, pooled two-proportion z; ex12 cohort means
(event month, v1 s5 'one'/'two' via stats.py) and their difference with Welch t.

Usage:
  python3 v3_traits.py india WORK_INDIA EVENTS_INDIA LABELS_CSV OUT_DIR     (exploration + selection -> OUT_DIR/v3_selection.json)
  python3 v3_traits.py us    WORK_US    EVENTS_US    LABELS_CSV OUT_DIR     (needs OUT_DIR/v3_selection.json; confirmation)
"""
import csv, datetime as dt, json, math, os, statistics as st, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from entries import Market
from stats import one, two, pct, fmt_t

TRAITS = ["eps_stab", "eps_cv", "rev_cons", "margin_sd", "log_mcap", "drawdown", "market_wide", "pe_rel", "eps_yoy"]
F = lambda x: float(x) if x not in ("", None) else None


def q_traits(qd, L):
    g = lambda k, f: (qd.get(k) or {}).get(f)

    def ttm(q):
        v = [g(q - i, "eps_a") for i in range(4)]
        return sum(v) if all(x is not None for x in v) else None
    out = {}
    pos = []
    for q in range(L - 11, L + 1):
        a, b = ttm(q), ttm(q - 4)
        if a is not None and b is not None: pos.append(a > b)
    out["eps_stab"] = sum(pos) / len(pos) if len(pos) >= 8 else None
    eps = [g(q, "eps_a") for q in range(L - 11, L + 1)]
    eps = [x for x in eps if x is not None]
    if len(eps) >= 8 and abs(st.mean(eps)) > 1e-12:
        out["eps_cv"] = st.stdev(eps) / abs(st.mean(eps))
    else:
        out["eps_cv"] = None
    ry = []
    for q in range(L - 7, L + 1):
        a, b = g(q, "rev_rs"), g(q - 4, "rev_rs")
        if a is not None and b is not None and b > 0: ry.append(a / b - 1 > 0)
    out["rev_cons"] = float(sum(ry)) if len(ry) == 8 else None
    m = []
    for q in range(L - 11, L + 1):
        r, n = g(q, "rev_rs"), g(q, "np_rs")
        if r is not None and n is not None and r > 0: m.append(n / r)
    out["margin_sd"] = st.stdev(m) if len(m) >= 8 else None
    return out


def build(market, W, events_csv, labels_csv):
    lab = {(r["symbol"], r["event_date"]): r for r in csv.DictReader(open(labels_csv)) if r["market"] == market}
    mk = Market(market, W); f = mk.f
    rows, probs = [], {"no_label": 0, "no_prices": 0, "L_mismatch": 0}
    for r in csv.DictReader(open(events_csv)):
        if r["class"] != "intact": continue
        lb = lab.get((r["symbol"], r["event_date"]))
        if lb is None or lb["A"] not in ("held", "flat", "broke"): probs["no_label"] += 1; continue
        co = mk.company(r)
        if co is None: probs["no_prices"] += 1; continue
        px, qd = co
        L = f["known_L"](qd, dt.date.fromisoformat(r["event_date"]))
        if str(qd[L]["qe"]) != lb["L_qe"]: probs["L_mismatch"] += 1
        t = q_traits(qd, L)
        mc = F(r.get("mcap_cr") or r.get("mcap_bn"))
        pe, pm = F(r["pe"]), F(r["pe_median5y"])
        t.update(log_mcap=math.log(mc) if mc and mc > 0 else None, drawdown=F(r["drawdown"]),
                 market_wide=1.0 if r["market_wide"] == "True" else 0.0,
                 pe_rel=pe / pm if pe is not None and pm else None, eps_yoy=F(r["ttm_eps_yoy"]))
        rows.append(dict(market=market, symbol=r["symbol"], event_date=r["event_date"], month=r["event_date"][:7],
                         period=lb["period"], A=lb["A"], held=1 if lb["A"] == "held" else 0, ex12=F(lb["ex12"]), **t))
    return rows, probs


def terciles(rows, key):
    """Tercile (1..3) by average rank among rows with the trait present; binary traits: 1/3 = groups 0/1."""
    have = [r for r in rows if r.get(key) is not None]
    if key == "market_wide":
        return {id(r): (3 if r[key] == 1 else 1) for r in have}
    vals = sorted(r[key] for r in have); n = len(vals)
    first, last = {}, {}
    for i, v in enumerate(vals): first.setdefault(v, i + 1); last[v] = i + 1
    out = {}
    for r in have:
        ar = (first[r[key]] + last[r[key]]) / 2
        out[id(r)] = min(3, int(math.floor(3 * (ar - 0.5) / n)) + 1)
    return out


def logit(X, y, iters=100):
    """IRLS logistic regression with intercept; returns (coef, se) without the intercept."""
    X1 = np.column_stack([np.ones(len(y)), X]); b = np.zeros(X1.shape[1])
    for _ in range(iters):
        p = 1 / (1 + np.exp(-X1 @ b)); w = p * (1 - p)
        H = X1.T @ (X1 * w[:, None]); g = X1.T @ (y - p)
        step = np.linalg.solve(H, g); b = b + step
        if np.max(np.abs(step)) < 1e-10: break
    p = 1 / (1 + np.exp(-X1 @ b)); w = p * (1 - p)
    cov = np.linalg.inv(X1.T @ (X1 * w[:, None]))
    return b[1:], np.sqrt(np.diag(cov)[1:]), b[0]


def zstd(rows, keys, impute=False):
    M = []
    for k in keys:
        v = [r[k] for r in rows if r.get(k) is not None]; mu, sd = st.mean(v), st.pstdev(v)
        M.append([((r[k] if r.get(k) is not None else mu) - mu) / sd for r in rows])
    return np.array(M).T


def tercile_table(rows):
    res = {}
    for k in TRAITS:
        tc = terciles(rows, k); out = {"n_present": len(tc)}
        for g in (1, 2, 3):
            ev = [r for r in rows if tc.get(id(r)) == g]
            out[g] = {"n": len(ev), "held": sum(r["held"] for r in ev), "rate": (sum(r["held"] for r in ev) / len(ev)) if ev else None,
                      "lo": min((r[k] for r in ev), default=None), "hi": max((r[k] for r in ev), default=None)}
        out["gap"] = None if out[1]["rate"] is None or out[3]["rate"] is None else out[3]["rate"] - out[1]["rate"]
        res[k] = out
    return res


def score(rows, sel):
    """Average oriented tercile over the chosen traits (all must be present)."""
    tcs = {k: terciles(rows, k) for k in sel}
    for r in rows:
        if all(id(r) in tcs[k] for k in sel):
            r["score"] = st.mean(tcs[k][id(r)] if sgn > 0 else 4 - tcs[k][id(r)] for k, sgn in sel.items())
        else:
            r["score"] = None


def split_stats(rows):
    """Score top vs bottom tercile: held rates, two-proportion z, ex12 cohort means and Welch t."""
    tc = terciles(rows, "score")
    top = [r for r in rows if tc.get(id(r)) == 3]; bot = [r for r in rows if tc.get(id(r)) == 1]
    mid = [r for r in rows if tc.get(id(r)) == 2]
    h1, n1, h0, n0 = sum(r["held"] for r in top), len(top), sum(r["held"] for r in bot), len(bot)
    p1, p0 = h1 / n1, h0 / n0; pp = (h1 + h0) / (n1 + n0)
    z = (p1 - p0) / math.sqrt(pp * (1 - pp) * (1 / n1 + 1 / n0))
    ex = lambda g: [r for r in g if r["ex12"] is not None]
    return {"n_scored": len(tc), "top": {"n": n1, "held": h1, "rate": p1, "ex12": one(ex(top), "ex12")},
            "mid": {"n": len(mid), "held": sum(r["held"] for r in mid), "rate": sum(r["held"] for r in mid) / len(mid) if mid else None,
                    "ex12": one(ex(mid), "ex12")},
            "bottom": {"n": n0, "held": h0, "rate": p0, "ex12": one(ex(bot), "ex12")},
            "held_gap": p1 - p0, "z": z, "ex12_diff": two(ex(top), ex(bot), "ex12"),
            "score_cut": {"top_min": min(r["score"] for r in top), "bottom_max": max(r["score"] for r in bot)}}


def write_traits(rows, fn):
    cols = ["market", "symbol", "event_date", "period", "A", "held", "ex12"] + TRAITS + (["score"] if "score" in rows[0] else [])
    with open(fn, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols, extrasaction="ignore"); w.writeheader()
        for r in rows: w.writerow({k: (round(r[k], 6) if isinstance(r.get(k), float) else ("" if r.get(k) is None else r[k])) for k in cols})


def india(W, ev, lab, od):
    rows, probs = build("india", W, ev, lab)
    print("india labelled intact events:", len(rows), "held:", sum(r["held"] for r in rows), "problems:", probs)
    print("missing per trait:", {k: sum(r.get(k) is None for r in rows) for k in TRAITS})
    tt = tercile_table(rows)
    print("\n## India: held rate by tercile (top = highest trait values; market_wide: 1 = flag set, 3 = flag)")
    print("| Trait | n | Bottom (range) | Middle | Top (range) | Top − bottom |")
    print("|---|---|---|---|---|---|")
    for k in TRAITS:
        o = tt[k]
        rng = lambda g: f"{o[g]['lo']:.3g}–{o[g]['hi']:.3g}" if o[g]["n"] else ""
        cell = lambda g: f"{o[g]['held']}/{o[g]['n']} = {100 * o[g]['rate']:.0f}%" if o[g]["n"] else "—"
        print(f"| {k} | {o['n_present']} | {cell(1)} ({rng(1)}) | {cell(2)} | {cell(3)} ({rng(3)}) | {pct(o['gap'])} |")
    cc = [r for r in rows if all(r.get(k) is not None for k in TRAITS)]
    X = zstd(cc, TRAITS); y = np.array([r["held"] for r in cc], float)
    b, se, b0 = logit(X, y)
    lr = {k: {"coef": float(b[i]), "se": float(se[i]), "z": float(b[i] / se[i])} for i, k in enumerate(TRAITS)}
    print(f"\n## India logistic (complete cases n = {len(cc)}, held = {int(y.sum())}; standardised; intercept {b0:+.3f})")
    print("| Trait | Coef | SE | z |"); print("|---|---|---|---|")
    for k in TRAITS: print(f"| {k} | {lr[k]['coef']:+.3f} | {lr[k]['se']:.3f} | {lr[k]['z']:+.2f} |")
    Xi = zstd(rows, TRAITS, impute=True); yi = np.array([r["held"] for r in rows], float)
    bi, sei, _ = logit(Xi, yi)
    print(f"\nSensitivity (NOT used for selection): mean-imputed fit, n = {len(rows)}: " +
          ", ".join(f"{k} {bi[i] / sei[i]:+.2f}" for i, k in enumerate(TRAITS)))
    passing = []
    for k in TRAITS:
        gap, z = tt[k]["gap"], lr[k]["z"]
        ok = gap is not None and abs(gap) >= 0.10 and abs(z) >= 2 and (gap > 0) == (z > 0)
        print(f"selection {k}: gap {pct(gap)} z {z:+.2f} -> {'PASS' if ok else 'fail'}")
        if ok: passing.append(k)
    chosen = sorted(passing, key=lambda k: -abs(lr[k]["z"]))[:3]
    sel = {k: (1 if lr[k]["z"] > 0 else -1) for k in chosen}
    out = {"market": "india", "n_events": len(rows), "n_held": sum(r["held"] for r in rows), "problems": probs,
           "missing": {k: sum(r.get(k) is None for r in rows) for k in TRAITS}, "terciles": tt,
           "logit": {"n": len(cc), "held": int(y.sum()), "intercept": float(b0), "coefs": lr,
                     "imputed_z": {k: float(bi[i] / sei[i]) for i, k in enumerate(TRAITS)}},
           "passing": passing, "chosen": sel}
    if sel:
        score(rows, sel); sp = split_stats([r for r in rows if r["score"] is not None])
        out["india_in_sample_score"] = sp
        print(f"\nIndia in-sample score split (descriptive only): top {sp['top']['held']}/{sp['top']['n']} vs bottom "
              f"{sp['bottom']['held']}/{sp['bottom']['n']}, gap {pct(sp['held_gap'])}, z {sp['z']:+.2f}; ex12 top "
              f"{pct(sp['top']['ex12'].get('cohort_mean'))} bottom {pct(sp['bottom']['ex12'].get('cohort_mean'))} diff "
              f"{pct(sp['ex12_diff'].get('diff'))} t {fmt_t(sp['ex12_diff'].get('t'))}")
    print("\nCHOSEN:", sel or "none")
    json.dump(out, open(os.path.join(od, "v3_selection.json"), "w"), indent=1, default=str)
    write_traits(rows, os.path.join(od, "v3_traits_india.csv"))


def us(W, ev, lab, od):
    sel = json.load(open(os.path.join(od, "v3_selection.json")))["chosen"]
    if not sel: raise SystemExit("no trait chosen in India: nothing to confirm")
    rows, probs = build("us", W, ev, lab)
    print("us labelled intact events:", len(rows), "held:", sum(r["held"] for r in rows), "problems:", probs)
    print("missing per chosen trait:", {k: sum(r.get(k) is None for r in rows) for k in sel})
    score(rows, sel); sc = [r for r in rows if r["score"] is not None]
    sp = split_stats(sc)
    print(f"chosen {sel}; scored {len(sc)}")
    for g in ("top", "mid", "bottom"):
        e = sp[g]["ex12"]
        print(f"{g}: n {sp[g]['n']} held {sp[g]['held']} rate {100 * sp[g]['rate']:.1f}% ex12 cohort {pct(e.get('cohort_mean'))} "
              f"t {fmt_t(e.get('t'))} median {pct(e.get('median_event'))}")
    d = sp["ex12_diff"]
    print(f"held gap {pct(sp['held_gap'])} z {sp['z']:+.2f}; ex12 diff {pct(d.get('diff'))} Welch t {fmt_t(d.get('t'))} CI {d.get('ci')}")
    print("score cuts", sp["score_cut"])
    # per-period descriptive
    per = {}
    for p in ("train", "test"):
        sub = [r for r in sc if r["period"] == p]
        try: per[p] = split_stats(sub)
        except ZeroDivisionError: per[p] = None
        if per[p]: print(f"US {p} (terciles re-formed within period, descriptive): gap {pct(per[p]['held_gap'])} z {per[p]['z']:+.2f} "
                         f"ex12 diff {pct(per[p]['ex12_diff'].get('diff'))} t {fmt_t(per[p]['ex12_diff'].get('t'))}")
    # single-trait terciles in the US (descriptive)
    tt = tercile_table(rows)
    for k in sel: print(f"US single trait {k}: bottom {tt[k][1]['held']}/{tt[k][1]['n']} top {tt[k][3]['held']}/{tt[k][3]['n']} gap {pct(tt[k]['gap'])}")
    ok_h = sp["held_gap"] >= 0.10 and sp["z"] >= 2; ok_e = (d.get("diff") or 0) > 0
    # Weak = right sign on both (held gap > 0 and excess gap > 0) without meeting the Confirmed bar
    verdict = "Confirmed" if ok_h and ok_e else ("Weak" if sp["held_gap"] > 0 and ok_e else "Fails")
    print("VERDICT (mechanical):", verdict)
    json.dump({"chosen": sel, "problems": probs, "split": sp, "per_period": per, "single": {k: tt[k] for k in sel}, "verdict": verdict},
              open(os.path.join(od, "v3_us.json"), "w"), indent=1, default=str)
    write_traits(rows, os.path.join(od, "v3_traits_us.csv"))


if __name__ == "__main__":
    {"india": india, "us": us}[sys.argv[1]](*sys.argv[2:6])
