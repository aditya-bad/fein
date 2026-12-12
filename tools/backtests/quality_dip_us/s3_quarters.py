#!/usr/bin/env python3
"""Quality-dip US, step 3 (library + inspector): point-in-time quarterly series from reduced SEC companyfacts.

reduce_facts(cf) keeps only the tags below, every fact version as [start, end, val, form, filed].
build(red, splits) -> {qkey: {qe, ev, rev, np, eps_a, wsh}} where
  qkey    calendar quarter of (period end - 45 days), so 52/53-week and non-calendar fiscal quarters map uniquely.
  value   for each period the FIRST-FILED version is used; ev (known date) = latest 'filed' among the values used
          (so a figure first seen as a comparative in a later filing is only known from that later filing).
  rev     per period, the largest value among the revenue tags (firms switch tags, e.g. SalesRevenueNet ->
          RevenueFromContractWithCustomer... in 2018; the total is the largest) - impl.
  np      NetIncomeLoss, else ProfitLoss, else NetIncomeLossAvailableToCommonStockholdersBasic.
  eps     EarningsPerShareDiluted, else EarningsPerShareBasicAndDiluted, else EarningsPerShareBasic; each value is
          split-adjusted to today's share basis with the Yahoo splits dated after its own filing date.
  missing quarters (usually fiscal Q4, which has no 10-Q) are derived: FY - 9M YTD (same start), else FY - (Q1+Q2+Q3);
          also Q2 = H1 - Q1 and Q3 = 9M - H1 where only year-to-date was tagged. EPS is derived the same way from
          split-adjusted values (approximation: share counts differ across the year).
  wsh     WeightedAverageNumberOfDilutedSharesOutstanding (3-month; for Q4 the FY figure), today's basis.
cover_shares(red, splits) -> sorted [(filed, shares_today_basis)] from dei EntityCommonStockSharesOutstanding.
Usage (inspect): python3 s3_quarters.py WORKDIR CIK"""
import collections, datetime as dt, json, math, os, sys

REV = ["Revenues", "RevenueFromContractWithCustomerExcludingAssessedTax", "RevenueFromContractWithCustomerIncludingAssessedTax",
       "SalesRevenueNet", "SalesRevenueGoodsNet", "SalesRevenueServicesNet", "RevenuesNetOfInterestExpense",
       "RevenueNet" ]
NI = ["NetIncomeLoss", "ProfitLoss", "NetIncomeLossAvailableToCommonStockholdersBasic"]
EPS = ["EarningsPerShareDiluted", "EarningsPerShareBasicAndDiluted", "EarningsPerShareBasic"]
WSH = ["WeightedAverageNumberOfDilutedSharesOutstanding"]
COVER = ["EntityCommonStockSharesOutstanding"]
STATS = collections.Counter()


def reduce_facts(cf):
    out = {}
    facts = (cf or {}).get("facts", {})
    for tax, tags in (("us-gaap", REV + NI + EPS + WSH), ("dei", COVER)):
        f = facts.get(tax, {})
        for t in tags:
            if t not in f: continue
            for unit, rows in f[t]["units"].items():
                if unit not in ("USD", "shares", "USD/shares"): continue
                out[t] = [[r.get("start"), r["end"], r["val"], r.get("form"), r.get("filed")] for r in rows if r.get("filed")]
    return out


D = dt.date.fromisoformat


def qkey(end):
    m = end - dt.timedelta(days=45)
    return m.year * 4 + (m.month - 1) // 3


def split_factor(sp, after):
    f = 1.0
    for sd, ratio in sp:
        if sd > after: f *= ratio
    return f


def first_filed(rows):
    """{(start, end): (val, filed)} keeping the first-filed version of each duration period.
    Unit fix (impl): if every later version of the same period differs from the first one by >= ~30x (a scale slip
    that the firm corrected in a later filing, e.g. EPS 60 vs 0.06), the median later value is used with the
    ORIGINAL filed date (the figure was public then; only its scaling was wrong)."""
    vers = {}
    for s, e, v, form, fd in rows:
        if not s or v is None: continue
        vers.setdefault((D(s), D(e)), []).append((fd, v))
    out = {}
    for k, vs in vers.items():
        vs.sort(key=lambda x: x[0])
        fd0, v0 = vs[0]
        later = [v for fd, v in vs[1:] if fd > fd0]
        if later and v0:
            lm = sorted(later)[len(later) // 2]
            if lm and (lm / v0 > 0) and abs(math.log10(abs(lm / v0))) >= 1.5:
                v0 = lm; STATS["unit_fix_from_later_filing"] += 1
        out[k] = (v0, fd0)
    return out


def fix_scale(q, field):
    """Single-quarter value >= ~300x off the median of up to 4 quarters each side -> rescale by a power of 10 (impl,
    as India unit sanity 2). Used for revenue and weighted diluted shares."""
    ks = sorted(q)
    for i, k in enumerate(ks):
        v = q[k][field]
        if not v or v <= 0: continue
        nb = [q[x][field] for x in ks[max(0, i - 4):i] + ks[i + 1:i + 5] if q[x][field] and q[x][field] > 0]
        if len(nb) < 3: continue
        r = math.log10(v / sorted(nb)[len(nb) // 2])
        if abs(r) > 2.5:
            q[k][field] = v / 10 ** round(r); STATS["unit_rescaled_" + field] += 1
            if field == "rev" and q[k]["np"] is not None: q[k]["np"] /= 10 ** round(r)


def series(red, tags, mode, sp=None):
    """Per-period value from a tag group. mode 'max' (revenue) or 'first' (priority order). EPS/shares split-adjusted."""
    per = {}
    for t in tags:
        for k, (v, fd) in first_filed(red.get(t, [])).items():
            if sp is not None:
                f = split_factor(sp, D(fd))
                v = v / f if t in EPS else v * f
            if k not in per: per[k] = (v, fd)
            elif mode == "max" and v > per[k][0]: per[k] = (v, fd)
    return per


def to_quarters(per, deriv=True, fy_as_q4=False):
    """{qkey: (val, filed, end)}; derive missing quarters from year-to-date periods."""
    q, ytd = {}, {}
    for (s, e), (v, fd) in per.items():
        n = (e - s).days + 1
        if 80 <= n <= 100:
            k = qkey(e)
            if k not in q or fd < q[k][1]: q[k] = (v, fd, e)
        elif 170 <= n <= 195: ytd[("h1", s, qkey(e))] = (v, fd, e)
        elif 260 <= n <= 285: ytd[("m9", s, qkey(e))] = (v, fd, e)
        elif 350 <= n <= 380: ytd[("fy", s, qkey(e))] = (v, fd, e)
    if not deriv: return q
    for (kind, s, k), (v, fd, e) in sorted(ytd.items(), key=lambda x: x[0][0] != "h1"):
        if k in q: continue
        if fy_as_q4:
            if kind == "fy": q[k] = (v, fd, e); STATS["wsh_q4_from_fy"] += 1
            continue
        if kind == "h1" and (k - 1) in q:
            q[k] = (v - q[k - 1][0], max(fd, q[k - 1][1]), e); STATS["derived_q2"] += 1
        elif kind == "m9":
            h1 = [x for (kd, ss, kk), x in ytd.items() if kd == "h1" and ss == s and kk == k - 1]
            if h1: q[k] = (v - h1[0][0], max(fd, h1[0][1]), e); STATS["derived_q3"] += 1
        elif kind == "fy":
            m9 = [x for (kd, ss, kk), x in ytd.items() if kd == "m9" and ss == s and kk == k - 1]
            if m9: q[k] = (v - m9[0][0], max(fd, m9[0][1]), e); STATS["derived_q4_fy_minus_9m"] += 1
            elif all((k - i) in q for i in (1, 2, 3)):
                q[k] = (v - sum(q[k - i][0] for i in (1, 2, 3)), max([fd] + [q[k - i][1] for i in (1, 2, 3)]), e)
                STATS["derived_q4_fy_minus_3q"] += 1
    return q


def build(red, sp):
    rq = to_quarters(series(red, REV, "max"))
    nq = {}
    for t in NI:                       # NI: first tag in priority order that has the quarter
        for k, x in to_quarters(series(red, [t], "first")).items(): nq.setdefault(k, x)
    eq = {}
    for t in EPS:
        for k, x in to_quarters(series(red, [t], "first", sp)).items(): eq.setdefault(k, x)
    wq = to_quarters(series(red, WSH, "first", sp), fy_as_q4=True)
    out = {}
    for k in set(rq) | set(nq):
        r, n, e, w = rq.get(k), nq.get(k), eq.get(k), wq.get(k)
        used = [x for x in (r, n, e) if x]
        out[k] = {"qe": max(x[2] for x in used), "ev": D(max(x[1] for x in used)),
                  "rev": r[0] if r else None, "np": n[0] if n else None,
                  "eps_a": e[0] if e else None, "wsh": w[0] if w else None}
    fix_scale(out, "rev"); fix_scale(out, "wsh")
    for k, v in out.items():
        # EPS sanity vs net income / diluted shares (impl, as India): > 3x off or missing -> implied value
        imp = v["np"] / v["wsh"] if v["np"] is not None and v["wsh"] and v["wsh"] > 0 else None
        ea = v["eps_a"]
        if ea is not None and imp is not None and abs(imp) > 1e-9 and (ea == 0 or not 1 / 3 < ea / imp < 3):
            v["eps_a"] = imp; STATS["eps_replaced_by_np_over_shares"] += 1
        elif ea is None and imp is not None:
            v["eps_a"] = imp; STATS["eps_missing_used_np_over_shares"] += 1
    return out


def cover_shares(red, sp):
    best = {}
    for s, e, v, form, fd in red.get("EntityCommonStockSharesOutstanding", []):
        if not v or v <= 0: continue
        k = (e, fd)
        best[k] = max(best.get(k, 0), v)   # one non-dimensional value per cover date; keep the larger if duplicated
    return sorted((D(fd), v * split_factor(sp, D(e))) for (e, fd), v in best.items())


if __name__ == "__main__":
    W, cik = sys.argv[1], sys.argv[2]
    red = json.load(open(os.path.join(W, "facts", cik + ".json")))
    sp = []
    q = build(red, sp)
    for k in sorted(q)[-16:]:
        print(k, {a: (str(b) if isinstance(b, dt.date) else b) for a, b in q[k].items()})
    print(dict(STATS))
