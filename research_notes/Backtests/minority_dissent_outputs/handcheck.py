#!/usr/bin/env python3
"""Minority-dissent test - source check of every flagged resolution + 15 random unflagged ones (seed 20261205).

    python3 -I research_notes/Backtests/minority_dissent_outputs/handcheck.py prep    # -> handcheck_auto.csv + texts

For each checked resolution: the meeting's vote-result announcement PDFs (published 0-12 days after the meeting) are
downloaded (cache ~/fein-data/votes/pdf), converted with pdftotext, and each of the 9 numbers (inst / non-inst held,
polled, against; promoter held, polled, against) is searched in the text in Indian (12,34,567), Western (1,234,567) and
plain digit form. Scans without text are listed for a visual check (page images under ~/fein-data/votes/pages/).
The category / text check is done by reading res_text_full (recorded by hand in handcheck.md section of the report).
Downloaded files are untrusted: run with python3 -I."""
import csv
import datetime as dt
import os
import random
import subprocess
import sys

OUT = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(OUT, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools", "governance"))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import votes  # noqa: E402
sys.path.insert(0, OUT)
import analyse as A  # noqa: E402

NUMS = ["i_held", "i_polled", "i_against", "ni_held", "ni_polled", "ni_against", "p_held", "p_polled", "p_against"]
PAGES = os.path.expanduser("~/fein-data/votes/pages")


def forms(x):
    n = int(round(x))
    s = str(n)
    west = f"{n:,}"
    if len(s) > 3:                               # Indian grouping
        head, tail = s[:-3], s[-3:]
        parts = []
        while len(head) > 2:
            parts.insert(0, head[-2:])
            head = head[:-2]
        if head:
            parts.insert(0, head)
        ind = ",".join(parts) + "," + tail
    else:
        ind = s
    return {s, west, ind}


def found(x, text, flat):
    if x is None:
        return None
    if int(round(x)) == 0:
        return True                               # zeros are printed as 0 / - / Nil; not informative
    fs = forms(x)
    return any(f in text for f in fs if "," in f) or (str(int(round(x))) in flat)


def prep():
    res = A.load_res()
    mrows = list(csv.DictReader(open(os.path.join(OUT, "meetings.csv"))))
    mt = A.meetings_table(res, mrows, A.cfg())
    flagged = [r for r in res if A.qualifies(r)]
    pool = [r for r in res if not A.qualifies(r) and r["check"] == "ok" and r["source"] == "xbrl"]
    rnd = random.Random(20261205).sample(pool, min(15, len(pool)))
    rows = []
    for kind, lst in (("flagged", flagged), ("random_unflagged", rnd)):
        for r in lst:
            d0 = A.D(r["meeting_date"])
            _, ann = votes.vote_announcements(r["scrip"], "20170401", "20210331")
            docs = [a for a in ann if 0 <= (A.D(a["NEWS_DT"]) - d0).days <= 12]
            texts, statuses = [], []
            for a in docs:
                fn, how = votes.download_announcement_pdf(a)
                if not fn:
                    statuses.append("not_downloaded")
                    continue
                st, _, pages, scanned = votes.pdf_status(fn)
                txt = votes.pdf_to_text(fn) or ""
                statuses.append(f"{os.path.basename(fn)}:{st}:{'scan' if scanned else 'digital'}:{pages}p")
                texts.append(txt)
                if st in ("scanned_no_text", "scanned_unparsed", "table_unverified", "unparsed"):
                    os.makedirs(PAGES, exist_ok=True)
                    stem = os.path.join(PAGES, os.path.basename(fn).rsplit(".", 1)[0])
                    if not os.path.exists(stem + "-01.png") and not os.path.exists(stem + "-1.png"):
                        subprocess.run(["pdftoppm", "-r", "70", "-png", "-l", "12", fn, stem], capture_output=True, timeout=120)
            text = "\n".join(texts)
            flat = text.replace(",", "")
            hits = {k: found(r[k], text, flat) for k in NUMS}
            nz = [k for k in NUMS if r[k] and int(round(r[k])) != 0]
            rows.append({"kind": kind, "name": r["name"], "scrip": r["scrip"], "meeting_date": r["meeting_date"],
                         "res_no": r["res_no"], "category": r["category"], "np_against_pct": r["npa"],
                         "np_turnout": round(r["np_turnout"], 4), "source": r["source"],
                         "nonzero_numbers": len(nz), "found_in_pdf_text": sum(1 for k in nz if hits[k]),
                         "missing": " ".join(k for k in nz if not hits[k]), "pdfs": " | ".join(statuses),
                         "guard_drop": int(mt[A.meeting_key(r)]["guard_drop"]),
                         "res_text": r["res_text_full"][:400]})
            print(rows[-1]["name"], rows[-1]["meeting_date"], rows[-1]["res_no"], rows[-1]["found_in_pdf_text"], "/",
                  rows[-1]["nonzero_numbers"], rows[-1]["pdfs"][:120], flush=True)
    with open(os.path.join(OUT, "handcheck_auto.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)


if __name__ == "__main__":
    {"prep": prep}[sys.argv[1]]()
