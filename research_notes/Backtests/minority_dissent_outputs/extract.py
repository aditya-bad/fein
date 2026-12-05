#!/usr/bin/env python3
"""Minority-dissent test (backlog #21) - step 1: frame + vote extraction. No outcomes are read here.

    python3 -I research_notes/Backtests/minority_dissent_outputs/extract.py frame     # frame.csv (205 rows / 129 cos)
    python3 -I research_notes/Backtests/minority_dissent_outputs/extract.py run       # fetch every company (resumable)
    python3 -I research_notes/Backtests/minority_dissent_outputs/extract.py write     # combine caches -> CSVs

Frozen plan: research_notes/Backtests/minority_dissent_prereg_DRAFT.md, section "FROZEN DEFINITIONS - 05-Dec-2026"
(commit 4fd8884). Frame = card_strictness.py row rule on solvency_india_outputs/panel.csv (mcap Rs 1,000-20,000 cr at T;
r5 present, or o_fail=1). Source = tools/governance/votes.py: BSE Voting Results XBRL first; announcement PDFs only for
meetings without XBRL (gap check: every vote-result announcement in the window that is not 0-12 days after an XBRL
meeting is a "gap meeting"; its PDFs are parsed; scans / unreadable -> "unknown"). Window 01-Apr-2017 .. 31-Mar-2021.
Per-company results are cached in ~/fein-data/votes/full/<scrip>.json; BSE pacing >= 1.5 s (tools/bse_fetch.py).
Research data, not SEBI-registered advice."""
import csv
import datetime as dt
import json
import os
import sys

OUT = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(OUT, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools", "governance"))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import votes  # noqa: E402

PANEL = os.path.join(ROOT, "research_notes", "Backtests", "solvency_india_outputs", "panel.csv")
FULL = os.path.join(votes.CACHE, "full")
FRM, TO = "20170401", "20210331"
RFIELDS = ["key", "name", "scrip"] + votes.FIELDS + ["res_text_full", "gap_meeting"]
MFIELDS = ["key", "name", "scrip", "meeting_date", "meeting_type", "master_id", "n_res_api", "xbrl", "n_res_xbrl",
           "n_res_xbrl_ok", "filed", "pdf_used", "source", "status"]


def f(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def frame():
    rows = []
    for r in csv.DictReader(open(PANEL)):
        m = f(r["mcap"])
        if m is None or not (1000 <= m <= 20000):
            continue
        if f(r["r5"]) is None and r["o_fail"] != "1":
            continue
        rows.append(r)
    out = []
    for r in rows:
        slug = r["slug"]
        scrip = slug if slug.isdigit() else ""
        out.append({"key": r["key"], "name": r["name"], "snap": r["snap"], "slug": slug, "scrip": scrip,
                    "map": "panel_slug_bse_code" if scrip else "no_bse_listing (BSE search by ISIN: no match)"})
    with open(os.path.join(OUT, "frame.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(out[0]))
        w.writeheader()
        w.writerows(out)
    print(len(out), "rows", len({r["key"] for r in out}), "companies",
          sum(1 for r in out if not r["scrip"]), "rows unmapped")


def companies():
    seen, out = set(), []
    for r in csv.DictReader(open(os.path.join(OUT, "frame.csv"))):
        if r["key"] not in seen:
            seen.add(r["key"])
            out.append(r)
    return out


def _d(s):
    return dt.date.fromisoformat(s[:10])


def one(scrip):
    """All resolutions for one scrip, XBRL first, gap meetings from announcement PDFs."""
    res, meetings, docs = votes.collect(scrip, FRM, TO, pdf_too=False, log=print)
    if not meetings:          # collect() attaches PDF rows to a placeholder meeting; the gap check below redoes it
        res, docs = [], []
    for m in meetings:
        m["source"] = "xbrl" if m["xbrl"] in ("ok", "superseded") else ("pdf" if m.get("pdf_used") else "none")
        m["status"] = "ok" if m["source"] != "none" else "unknown"
    for r in res:
        r["gap_meeting"] = ""
    # gap check: vote-result announcements not matched to an XBRL meeting (0..12 days after it)
    try:
        _, ann = votes.vote_announcements(scrip, FRM, TO)
    except RuntimeError as e:
        print("   announcements failed:", e)
        ann = None
    xdates = [_d(m["meeting_date"]) for m in meetings if m["meeting_date"]]
    gap = []
    for a in ann or []:
        nd = _d(a["NEWS_DT"])
        if not any(0 <= (nd - x).days <= 12 for x in xdates):
            gap.append(a)
    gap.sort(key=lambda a: a["NEWS_DT"])
    clusters = []
    for a in gap:
        if clusters and (_d(a["NEWS_DT"]) - _d(clusters[-1][0]["NEWS_DT"])).days <= 12:
            clusters[-1].append(a)
        else:
            clusters.append([a])
    for cl in clusters:
        cdocs = []
        for a in cl:
            fn, how = votes.download_announcement_pdf(a)
            d = {"news_dt": a["NEWS_DT"][:10], "subject": votes.short(a.get("NEWSSUB"), 90), "subcat": a.get("SUBCATNAME"),
                 "download": how, "status": "not_downloaded", "res": []}
            if fn:
                st, rr, pages, scanned = votes.pdf_status(fn)
                d.update(status=st, res=rr, pages=pages, scanned=int(scanned), path=os.path.basename(fn))
            cdocs.append(d)
            docs.append({k: v for k, v in d.items() if k != "res"})
        oks = [d for d in cdocs if d["status"] == "ok"]
        m = {"scrip": scrip, "meeting_date": cl[0]["NEWS_DT"][:10], "meeting_type": cl[0].get("SUBCATNAME") or "",
             "master_id": "", "n_res_api": 0, "xbrl": "no_xbrl_gap", "n_res_xbrl": 0, "n_res_xbrl_ok": 0, "filed": ""}
        if oks:
            best = max(oks, key=lambda d: sum(r["check"] == "ok" for r in d["res"]))
            for r in best["res"]:
                r.update(scrip=scrip, meeting_date=m["meeting_date"], meeting_type=m["meeting_type"], source="pdf",
                         doc=best["path"], gap_meeting="1")
                res.append(r)
            m.update(pdf_used=best["path"], source="pdf", status="ok")
        else:
            sts = sorted({d["status"] for d in cdocs})
            m.update(source="none", status="unknown:" + "|".join(sts))
        meetings.append(m)
    for r in res:
        r["res_text_full"] = votes.short(r.get("res_text_full") or r.get("res_text"), 2000)
    return {"scrip": scrip, "res": res, "meetings": meetings, "docs": docs, "ann_ok": ann is not None,
            "fetched": dt.datetime.utcnow().isoformat(timespec="seconds")}


def run():
    os.makedirs(FULL, exist_ok=True)
    cos = companies()
    for i, c in enumerate(cos):
        if not c["scrip"]:
            continue
        fn = os.path.join(FULL, c["scrip"] + ".json")
        saved = os.path.join(OUT, "raw_votes", c["scrip"] + ".json")   # committed copy survives a container restart
        if not os.path.exists(fn) and os.path.exists(saved):
            with open(saved) as a, open(fn, "w") as b:
                b.write(a.read())
        if os.path.exists(fn):
            continue
        print(f"== [{i + 1}/{len(cos)}] {c['name']} {c['scrip']}", flush=True)
        try:
            d = one(c["scrip"])
        except Exception as e:  # keep going; record the failure
            print("   FAILED", repr(e)[:300], flush=True)
            continue
        with open(fn + ".tmp", "w") as fh:
            json.dump(d, fh, default=str)
        os.replace(fn + ".tmp", fn)
        print(f"   meetings {len(d['meetings'])} resolutions {len(d['res'])} "
              f"unknown {sum(m['status'] != 'ok' for m in d['meetings'])}", flush=True)
        if (i + 1) % 10 == 0:
            write()
    write()


def write():
    os.makedirs(os.path.join(OUT, "raw_votes"), exist_ok=True)
    for n in os.listdir(FULL) if os.path.isdir(FULL) else []:
        if n.endswith(".json"):
            with open(os.path.join(FULL, n)) as a, open(os.path.join(OUT, "raw_votes", n), "w") as b:
                b.write(a.read())
    R, M, C = [], [], []
    for c in companies():
        fn = os.path.join(FULL, (c["scrip"] or "_none") + ".json")
        st = "no_bse_code" if not c["scrip"] else ("pending" if not os.path.exists(fn) else "done")
        n_m = n_r = n_unk = 0
        if st == "done":
            d = json.load(open(fn))
            for r in d["res"]:
                R.append(dict(r, key=c["key"], name=c["name"]))
            for m in d["meetings"]:
                M.append(dict(m, key=c["key"], name=c["name"]))
            n_m, n_r = len(d["meetings"]), len(d["res"])
            n_unk = sum(m["status"] != "ok" for m in d["meetings"])
            st = "done" if d.get("ann_ok") else "done_no_gap_check"
        C.append({"key": c["key"], "name": c["name"], "scrip": c["scrip"], "status": st, "meetings": n_m,
                  "resolutions": n_r, "unknown_meetings": n_unk})
    votes.write_csv(R, os.path.join(OUT, "resolutions.csv"), RFIELDS)
    votes.write_csv(M, os.path.join(OUT, "meetings.csv"), MFIELDS)
    votes.write_csv(C, os.path.join(OUT, "coverage.csv"), list(C[0]))
    print("wrote", len(R), "resolutions,", len(M), "meetings,", sum(c["status"].startswith("done") for c in C), "companies done")


if __name__ == "__main__":
    {"frame": frame, "run": run, "write": write}[sys.argv[1]]()
