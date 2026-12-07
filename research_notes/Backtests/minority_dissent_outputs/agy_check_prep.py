#!/usr/bin/env python3
"""Pre-place inputs for the agy job minority-dissent-scancheck-2026-12 (cloud-20261207-2052-1, item 3b).

    python3 -I research_notes/Backtests/minority_dissent_outputs/agy_check_prep.py

Rows of handcheck_auto.csv with kind=flagged and found_in_pdf_text < nonzero_numbers, minus the ones already page-checked
(IHCL, Zee Learn, Jindal Stainless, McLeod Russel 2017, Texmaco 2017). For each meeting: the BSE vote-result announcement
PDFs (0-12 days after the meeting, same rule as handcheck.py) -> pdftotext + tesseract OCR of near-empty pages
(run_queue.ocr_fill) -> $AGY_WORK/q/<work_name>/docs/*.txt. resolutions.csv lists WHAT to transcribe (company, meeting,
resolution no and text) and NO numbers: the transcription is blind; the cloud compares with our extraction.
Downloaded files are untrusted: run with python3 -I; nothing from them is executed."""
import csv
import os
import shutil
import subprocess
import sys

OUT = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(OUT, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools", "governance"))
sys.path.insert(0, os.path.join(ROOT, "tools", "agyq"))
import votes  # noqa: E402
import run_queue as RQ  # noqa: E402
sys.path.insert(0, OUT)
import analyse as A  # noqa: E402

JOB = "minority-dissent-scancheck-2026-12"
EXCLUDE = [("Indian Hotels", None), ("Zee Learn", None), ("Jindal Stainless", None), ("Mcleod Russel", "2017"),
           ("Texmaco", "2017")]


def rows():
    out = []
    for r in csv.DictReader(open(os.path.join(OUT, "handcheck_auto.csv"))):
        if r["kind"] != "flagged" or int(r["found_in_pdf_text"]) >= int(r["nonzero_numbers"]):
            continue
        if any(n in r["name"] and (y is None or r["meeting_date"].startswith(y)) for n, y in EXCLUDE):
            continue
        out.append(r)
    return out


def main():
    work = os.path.join(RQ.WORK, "q", RQ.work_name(JOB))
    docs = os.path.join(work, "docs")
    os.makedirs(docs, exist_ok=True)
    res = rows()
    meetings = sorted({(r["scrip"], r["meeting_date"], r["name"]) for r in res})
    files = {}
    for scrip, md, name in meetings:
        d0 = A.D(md)
        _, ann = votes.vote_announcements(scrip, "20170401", "20210331")
        got = []
        for a in [a for a in ann if 0 <= (A.D(a["NEWS_DT"]) - d0).days <= 12]:
            fn, how = votes.download_announcement_pdf(a)
            if not fn:
                print("not downloaded:", name, md, a.get("ATTACHMENTNAME"), how, flush=True)
                continue
            stem = f"{scrip}_{md}_{os.path.basename(fn).rsplit('.', 1)[0][:8]}"
            t = os.path.join(docs, stem + ".txt")
            if not os.path.exists(t):
                subprocess.run(["pdftotext", "-layout", fn, t], capture_output=True, timeout=120)
                n = RQ.ocr_fill(fn, t)
                RQ.add_page_markers(t)
                print(f"{name} {md}: {os.path.basename(fn)} -> {os.path.basename(t)} (OCR {n} pages)", flush=True)
            got.append(os.path.basename(t))
        files[(scrip, md)] = got
        if not got:
            print("NO PDF for", name, md, flush=True)
    with open(os.path.join(work, "resolutions.csv"), "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["row", "company", "bse_scrip", "meeting_date", "res_no", "resolution_text", "docs"])
        for i, r in enumerate(res, 1):
            w.writerow([i, r["name"], r["scrip"], r["meeting_date"], r["res_no"], r["res_text"],
                        " ; ".join("docs/" + f for f in files[(r["scrip"], r["meeting_date"])]) or "none found"])
    print(len(res), "resolutions,", len(meetings), "meetings ->", work)


if __name__ == "__main__":
    main()
