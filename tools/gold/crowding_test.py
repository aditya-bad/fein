#!/usr/bin/env python3
"""Test of the gold crowding checklist (pre-registered in research_notes/Gold/crowding_checklist_test.md).

    python3 tools/gold/crowding_test.py --fetch   # download CFTC disaggregated COT + GLD archive (public, no login)
    python3 tools/gold/crowding_test.py           # compute; writes results.json next to the data

Gauges testable from public history: G1 real yield (FRED DFII10), G2 CFTC managed money (COMEX gold 088691),
G3 GLD tonnes vs running peak. India premium and bank targets have no public history -> not testable.
CFTC zips are reduced to the verbatim gold rows (cftc_gold_disagg_rows.csv) to keep the repo small.
"""
import argparse, csv, datetime as dt, io, json, os, statistics as st, subprocess, zipfile

REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
D = os.path.join(REPO, "research_notes/Gold/crowding_test_data")
GS = os.path.join(REPO, "research_notes/Gold/gold_study_2026-11/data")
CFTC = "https://www.cftc.gov/files/dea/history/"
GLD = "https://api.spdrgoldshares.com/api/v1/historical-archive?product=gld&exchange=NYSE&lang=en"


def fetch():
    os.makedirs(D, exist_ok=True)
    srcs, rows, header = {}, [], None
    names = ["fut_disagg_txt_hist_2006_2016.zip"] + [f"fut_disagg_txt_{y}.zip" for y in range(2017, dt.date.today().year + 1)]
    now = dt.datetime.utcnow().strftime("%Y-%m-%dT%H:%MZ")
    for n in names:
        p = os.path.join(D, n)
        code = subprocess.run(["curl", "-sS", "-L", "-A", "Mozilla/5.0", "-o", p, "-w", "%{http_code}", CFTC + n],
                              capture_output=True, text=True).stdout
        srcs[n] = {"url": CFTC + n, "http": code, "as_of": now}
        if code != "200":
            continue
        with zipfile.ZipFile(p) as z:
            for m in z.namelist():
                r = csv.reader(io.TextIOWrapper(z.open(m), encoding="latin-1"))
                h = next(r)
                header = header or h
                rows += [x for x in r if len(x) > 3 and x[3].strip() == "088691"]
        os.remove(p)
    with open(os.path.join(D, "cftc_gold_disagg_rows.csv"), "w", newline="") as f:
        w = csv.writer(f); w.writerow(header); w.writerows(rows)
    p = os.path.join(D, "gld_historical_archive.xlsx")
    code = subprocess.run(["curl", "-sS", "-L", "-A", "Mozilla/5.0", "-o", p, "-w", "%{http_code}", GLD],
                          capture_output=True, text=True).stdout
    srcs["gld_historical_archive.xlsx"] = {"url": GLD, "http": code, "as_of": now}
    srcs["cftc_gold_disagg_rows.csv"] = {"derived_from": "CFTC zips above, rows with code 088691 kept verbatim", "as_of": now}
    srcs["_reused"] = {"files": [GS + "/fred_DFII10.csv", GS + "/datahub_gold_monthly.csv"], "note": "gold study cache"}
    json.dump(srcs, open(os.path.join(D, "sources.json"), "w"), indent=1)


def ym(d): return d.strftime("%Y-%m")
def add(m, k):
    y, mo = map(int, m.split("-")); t = y * 12 + mo - 1 + k
    return f"{t // 12:04d}-{t % 12 + 1:02d}"


def load():
    gold = {r["Date"]: float(r["Price"]) for r in csv.DictReader(open(GS + "/datahub_gold_monthly.csv"))}
    ry = {}
    for r in csv.DictReader(open(GS + "/fred_DFII10.csv")):
        if r["DFII10"] not in ("", "."):
            ry.setdefault(r["observation_date"][:7], []).append(float(r["DFII10"]))
    ry = {k: st.mean(v) for k, v in ry.items()}
    # CFTC weekly: managed money net % OI
    wk = {}
    for r in csv.DictReader(open(os.path.join(D, "cftc_gold_disagg_rows.csv"), encoding="latin-1")):
        d = r["Report_Date_as_YYYY-MM-DD"].strip()
        oi = float(r["Open_Interest_All"]); l = float(r["M_Money_Positions_Long_All"]); s = float(r["M_Money_Positions_Short_All"])
        wk[d] = 100 * (l - s) / oi
    wk = sorted(wk.items())
    import openpyxl
    ws = openpyxl.load_workbook(os.path.join(D, "gld_historical_archive.xlsx"), read_only=True)["US GLD Historical Archive"]
    gld = {}
    for r in list(ws.iter_rows(values_only=True))[1:]:
        if r[0] and isinstance(r[9], (int, float)):
            d = r[0] if isinstance(r[0], dt.datetime) else dt.datetime.strptime(r[0].strip(), "%d-%b-%Y")
            gld[d.date()] = float(r[9])
    return gold, ry, wk, sorted(gld.items())


def gauges(gold, ry, wk, gld):
    g = {}
    months = sorted(gold)
    for m in months:
        if m < "2003-01":
            continue
        e = {}
        win = [ry[add(m, -k)] for k in range(24) if add(m, -k) in ry]
        if m in ry and len(win) == 24:
            e["ry"] = ry[m]; e["ry_drop"] = max(win) - ry[m]; e["G1"] = e["ry_drop"] >= 0.5
        idx = [i for i, (d, _) in enumerate(wk) if d[:7] == m]
        if idx:
            i = idx[-1]; hist = [v for _, v in wk[max(0, i - 155):i + 1]]
            e["mm"] = wk[i][1]; e["mm_date"] = wk[i][0]
            if len(hist) >= 104:
                e["mm_pct"] = 100 * sum(v <= wk[i][1] for v in hist) / len(hist)
                e["G2"] = e["mm_pct"] <= 20; e["G2_netshort"] = wk[i][1] <= 0
        pts = [(d, t) for d, t in gld if ym(d) <= m]
        if pts and ym(pts[-1][0]) == m:
            peak = max(t for _, t in pts); e["gld_t"] = pts[-1][1]; e["gld_dd"] = 100 * (pts[-1][1] / peak - 1)
            e["gld_date"] = str(pts[-1][0]); e["G3"] = e["gld_dd"] <= -10
        g[m] = e
    return g


def evaluate(gold, g, key):
    """key: function(entry)->bool or None (None = not defined)."""
    out = {}
    for h in (12, 24):
        on, allm = [], []
        for m, e in g.items():
            s = key(e)
            if s is None or add(m, h) not in gold:
                continue
            r = 100 * (gold[add(m, h)] / gold[m] - 1)
            allm.append(r)
            if s: on.append(r)
        out[f"fwd{h}"] = {"n_all": len(allm), "mean_all": round(st.mean(allm), 1) if allm else None,
                          "n_on": len(on), "mean_on": round(st.mean(on), 1) if on else None,
                          "hit_on_pos": round(100 * sum(x > 0 for x in on) / len(on)) if on else None,
                          "edge_pp": round(st.mean(on) - st.mean(allm), 1) if on and allm else None}
    lows = {}
    for nm, (a, b) in {"2015": ("2015-01", "2016-06"), "2018": ("2018-01", "2019-03"), "2022": ("2022-01", "2023-03")}.items():
        lm = min((m for m in gold if a <= m <= b), key=gold.get)
        near = [m for m in g if add(lm, -6) <= m <= add(lm, 6) and key(g[m])]
        lows[nm] = {"low_month": lm, "low_price": gold[lm], "caught": bool(near), "on_months": near}
    # episodes (gap of <=2 off months joins)
    ons = [m for m in sorted(g) if key(g[m])]
    eps = []
    for m in ons:
        if eps and add(eps[-1][-1], 3) >= m:
            eps[-1].append(m)
        else:
            eps.append([m])
    ep = []
    for e in eps:
        s = e[0]; f12 = round(100 * (gold[add(s, 12)] / gold[s] - 1), 1) if add(s, 12) in gold else None
        ep.append({"start": s, "end": e[-1], "months_on": len(e), "fwd12_from_start": f12, "false_alarm": f12 is not None and f12 < 0})
    scored = [x for x in ep if x["fwd12_from_start"] is not None]
    fa = sum(x["false_alarm"] for x in scored)
    out.update(lows=lows, episodes=ep, false_alarms=f"{fa}/{len(scored)}")
    caught = sum(v["caught"] for v in lows.values())
    p1 = caught >= 2
    p2 = (out["fwd12"]["edge_pp"] or -99) >= 5 and (out["fwd24"]["edge_pp"] or -99) >= 10
    p3 = len(scored) > 0 and fa <= len(scored) / 3
    out["pass"] = {"lows_caught": f"{caught}/3", "rule1": p1, "rule2": p2, "rule3": p3, "PASS": p1 and p2 and p3}
    return out


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--fetch", action="store_true"); a = ap.parse_args()
    if a.fetch:
        fetch()
    gold, ry, wk, gld = load()
    g = gauges(gold, ry, wk, gld)
    full = lambda e: all(k in e for k in ("G1", "G2", "G3"))
    rules = {
        "checklist_2of3": lambda e: (e["G1"] + e["G2"] + e["G3"] >= 2) if full(e) else None,
        "G1_real_yield_alone": lambda e: e.get("G1"),
        "G2_cftc_alone": lambda e: e.get("G2"),
        "G3_gld_alone": lambda e: e.get("G3"),
        "sens_G2_netshort": lambda e: e.get("G2_netshort"),
        "sens_all3": lambda e: (e["G1"] and e["G2"] and e["G3"]) if full(e) else None,
    }
    res = {k: evaluate(gold, g, f) for k, f in rules.items()}
    win = [m for m in g if full(g[m])]
    latest = {k: (m, g[m]) for k in ("G1", "G2", "G3") for m in sorted(g) if k in g[m]}
    # today's reading uses the freshest raw points, not just the last gold month
    lastry = sorted(ry)[-1]; win24 = [ry[add(lastry, -k)] for k in range(24) if add(lastry, -k) in ry]
    i = len(wk) - 1; hist = [v for _, v in wk[max(0, i - 155):]]
    peak = max(t for _, t in gld)
    today = {
        "G1_real_yield": {"month": lastry, "avg": round(ry[lastry], 2), "24m_peak": round(max(win24), 2),
                          "drop_pp": round(max(win24) - ry[lastry], 2), "uncrowded": max(win24) - ry[lastry] >= 0.5},
        "G2_cftc_mm": {"report": wk[-1][0], "net_pct_oi": round(wk[-1][1], 1),
                       "pctile_3y": round(100 * sum(v <= wk[-1][1] for v in hist) / len(hist)),
                       "uncrowded": 100 * sum(v <= wk[-1][1] for v in hist) / len(hist) <= 20},
        "G3_gld": {"date": str(gld[-1][0]), "tonnes": gld[-1][1], "peak_t": peak,
                   "peak_date": str(max(gld, key=lambda x: x[1])[0]), "dd_pct": round(100 * (gld[-1][1] / peak - 1), 1),
                   "uncrowded": gld[-1][1] / peak - 1 <= -0.10},
    }
    today["score"] = f"{sum(v['uncrowded'] for v in today.values() if isinstance(v, dict))}/3 testable"
    out = {"window": [win[0], win[-1]], "results": res, "today": today,
           "monthly": {m: {k: (round(v, 2) if isinstance(v, float) else v) for k, v in e.items()} for m, e in g.items() if m >= "2006-01"}}
    json.dump(out, open(os.path.join(D, "results.json"), "w"), indent=1)
    print(json.dumps({"window": out["window"], "today": today,
                      **{k: {"fwd12": v["fwd12"], "fwd24": v["fwd24"], "lows": {n: (x["low_month"], x["caught"]) for n, x in v["lows"].items()},
                             "false_alarms": v["false_alarms"], "pass": v["pass"]} for k, v in res.items()}}, indent=1))


if __name__ == "__main__":
    main()
