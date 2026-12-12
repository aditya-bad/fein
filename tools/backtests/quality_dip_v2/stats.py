"""Quality-dip v2: statistics shared by stageA.py / stageB.py / the verdict.
months / one / two are REUSED from quality_dip_india/s5_analyze.py (pulled out with `ast`; s5 runs its analysis at import):
  one(ev, f)    cohort mean (mean of monthly means), t = mean / (sd / sqrt(n_months)), bootstrap 95% CI (5,000 draws,
                seed 20261212), per-event mean and median.
  two(a, b, f)  difference of cohort means, Welch t across months, bootstrap CI.
v2 sets r['month'] = ENTRY month (prereg_v2 section 3: 'cohorts are formed by entry month')."""
import ast, csv, math, os, random, statistics as st
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
_src = os.path.join(HERE, "..", "quality_dip_india", "s5_analyze.py")
_tree = ast.parse(open(_src).read())
NS = {"B": 5000, "math": math, "random": random, "st": st, "defaultdict": defaultdict}
exec(compile(ast.Module(body=[n for n in _tree.body if isinstance(n, ast.FunctionDef) and n.name in ("months", "one", "two")],
                        type_ignores=[]), _src, "exec"), NS)
months, one, two = NS["months"], NS["one"], NS["two"]
RULES = ("E0", "E1", "E2", "E3", "E4", "E5")
F = lambda x: float(x) if x not in ("", None) else None


def load(fn, split):
    """Rows of entries.py output; period by EVENT date (v1 split), month by ENTRY date."""
    rows = list(csv.DictReader(open(fn)))
    for r in rows:
        for k in ("ret12", "bench12", "ex12", "ret6", "bench6", "ex6", "maxdd"): r[k] = F(r[k])
        r["entered"] = r["entered"] == "True"
        r["period"] = "train" if r["event_date"] < split else "test"
        r["month"] = r["entry_date"][:7] if r["entry_date"] else None
    return rows


def rule_stats(rows, rule):
    """All prereg_v2 section-3 numbers for one rule on one set of events."""
    R = [r for r in rows if r["rule"] == rule]
    e0 = {(r["symbol"], r["event_date"]): r for r in rows if r["rule"] == "E0"}
    ent = [r for r in R if r["entered"]]
    mat = [r for r in ent if r["ex12"] is not None]
    out = {"events": len(R), "entered": len(ent), "never_entered": len(R) - len(ent),
           "never_share": (len(R) - len(ent)) / len(R) if R else None, "not_mature12": len(ent) - len(mat)}
    out["ex12"] = one(mat, "ex12")
    out["ex6"] = one([r for r in ent if r["ex6"] is not None], "ex6")
    out["hit"] = sum(r["ex12"] > 0 for r in mat) / len(mat) if mat else None
    dd = [r["maxdd"] for r in mat if r["maxdd"] is not None]
    out["maxdd_median"] = st.median(dd) if dd else None
    out["maxdd_share_worse_20"] = sum(x <= -0.2 for x in dd) / len(dd) if dd else None
    w = [int(r["days_wait"]) for r in ent if r["days_wait"] not in ("", None)]
    out["wait_median_days"] = st.median(w) if w else None
    pr = []
    for r in mat:
        b = e0.get((r["symbol"], r["event_date"]))
        if b and b["ex12"] is not None: pr.append(dict(r, pdiff=r["ex12"] - b["ex12"]))
    out["paired"] = one(pr, "pdiff")          # per-event (rule - E0), cohort by the rule's entry month
    out["paired_event_mean"] = st.mean(x["pdiff"] for x in pr) if pr else None
    out["welch_vs_E0"] = two(mat, [r for r in rows if r["rule"] == "E0" and r["ex12"] is not None], "ex12")
    return out


def pct(x, d=1):
    return "n/a" if x is None else f"{100 * x:+.{d}f}"


def shr(x):
    return "n/a" if x is None else f"{100 * x:.0f}%"


def fmt_t(x):
    return "n/a" if x is None else f"{x:+.2f}"
