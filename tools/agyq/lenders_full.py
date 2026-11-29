#!/usr/bin/env python3
"""Full lender AR extraction (cloud-20261129-1358-5): fetch each lender's FY2016/FY2018 annual report from BSE and queue ONE
agy job per lender (priority 45, inputs pre-placed; Gemini via the normal queue). Blind: no outcomes are read or passed.

    python3 tools/agyq/lenders_full.py            # fetch + queue everything not yet queued (resumable, safe to re-run)
    python3 tools/agyq/lenders_full.py --status   # what is fetched / queued / done
    python3 tools/agyq/lenders_full.py --combine  # build research_notes/Antigravity/lenders-full-2026-11/ CSV from finished jobs
"""
import csv, glob, json, os, re, subprocess, sys, time

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(ROOT, "tools"))
import run_queue as R  # noqa: E402

LIST = os.path.join(ROOT, "comms", "agy_queue", "lender_ar_full_list.txt")
OUT = os.path.join(ROOT, "research_notes", "Antigravity", "lenders-full-2026-11")
DL = os.path.expanduser("~/Desktop/money/agy-dl/lenders-full")
PILOT = os.path.expanduser("~/Desktop/money/agy-work/lenders")      # 15 FY2016 texts from the pilot (reused)
FIELDS = ["gnpa_pct", "nnpa_pct", "crar_pct", "tier1_pct", "alm_liab_lt1y", "alm_assets_lt1y", "cp_share_pct", "top20_conc_pct"]

PROMPT = """The file under ./docs is a public annual report of an Indian lender ({tag}) for the financial year ending 31 March {year}.
Page breaks are marked '=== PAGE n ==='; pages tagged [OCR] were read by OCR (check numbers carefully).
Extract ONLY values PRINTED in the report, as at 31 March {year} (standalone unless only consolidated is given), each with the
PAGE number and a short verbatim snippet:
gnpa_pct (gross NPA % of gross advances), nnpa_pct (net NPA %), crar_pct (capital adequacy ratio %), tier1_pct (Tier-1 %, or CET1 %
if that is what is printed; say which), alm_liab_lt1y (total liabilities maturing within 1 year from the maturity-pattern / ALM
table: give the bucket totals you added, with unit), alm_assets_lt1y (total assets maturing within 1 year from the same table),
cp_share_pct (commercial paper as % of total borrowings: give the printed CP amount and total borrowings, both with pages),
top20_conc_pct (top-20 borrowers' share of total advances/exposure, or top-20 depositors' share of deposits; say which).
If a value is not printed, write "not in document". Do not estimate.
Write extract.json in this folder: {{"lender": "{tag}", "fy": "FY{year}", "fields": {{<name>: {{"value": ..., "unit": ...,
"page": n, "snippet": "...", "note": "..."}}}}, "notes": "..."}}."""


def rows():
    out = []
    for line in open(LIST):
        p = [x.strip() for x in line.split("|")]
        if len(p) == 3 and p[0].startswith("bse:"):
            out.append({"code": p[0][4:], "name": p[1], "fy": p[2], "year": p[2][2:]})
    return out


def tag_of(r):
    t = re.sub(r"[^A-Za-z0-9]+", "", r["name"].split("(")[0].replace(" Ltd", "").replace(" Limited", ""))[:18].upper()
    return f"{r['code']}_{t}"


def job_id(r):
    return f"lenders-full-{r['code']}-{r['fy'].lower()}"


# Same company under its pre-merger / pre-rename BSE code (not a substitute; cloud rule for merged entities, 29-Nov-2026)
CODE_ALIAS = {"544597": "511072"}   # DHFL: 544597 now lists only Piramal Finance's 2026 AR; DHFL's own ARs are under 511072

def bse_ar_url(code, year):
    import bse_fetch as B
    code = CODE_ALIAS.get(code, code)
    txt = B._curl(f"https://api.bseindia.com/BseIndiaAPI/api/AnnualReport_New/w?scripcode={code}")
    tab = json.loads(txt if isinstance(txt, str) else txt.decode()).get("Table", [])
    hit = [x for x in tab if str(x.get("Year")) == str(year)]
    return (hit[0]["PDFDownload"] if hit else None), sorted({str(x.get("Year")) for x in tab})


def to_text(pdf, out_txt, url):
    t = out_txt + ".raw"
    subprocess.run(["pdftotext", "-layout", pdf, t], capture_output=True, timeout=600)
    if not os.path.exists(t):
        return 0, 0
    k = R.ocr_fill(pdf, t)
    R.add_page_markers(t)
    body = open(t).read(); os.remove(t)
    open(out_txt, "w").write(f"SOURCE: {url}\n" + body)
    return len(body.split()), k


def fetch_and_queue():
    os.makedirs(DL, exist_ok=True)
    import bse_fetch as B
    for r in rows():
        jid = job_id(r); jf = os.path.join(R.Q, jid + ".json"); dj = os.path.join(R.Q, jid + ".done.json")
        retry = (r["code"] in CODE_ALIAS and os.path.exists(dj) and json.load(open(dj)).get("status", "").startswith("missing"))
        if os.path.exists(jf) and not retry:
            continue
        if retry:
            os.remove(dj)
        wdir = os.path.join(R.WORK, "q", R.work_name(jid)); docs = os.path.join(wdir, "docs"); os.makedirs(docs, exist_ok=True)
        tag = tag_of(r); txt = os.path.join(docs, f"{tag}_AR_{r['fy']}.txt")
        if not os.path.exists(txt):
            pilot = glob.glob(os.path.join(PILOT, f"{r['code']}_*", f"*_AnnualReport_{r['fy']}.txt"))
            if pilot:
                open(txt, "w").write(open(pilot[0]).read()); note = "reused pilot text"
            else:
                try:
                    url, years = bse_ar_url(r["code"], r["year"])
                except Exception as e:
                    R.log("LIST FAILED", r["code"], e); continue
                if not url:
                    R.log("MISSING", r["code"], r["name"], r["fy"], "years listed:", years[:8])
                    json.dump({"id": jid, "status": "missing:no_ar_on_bse", "lender": tag, "fy": r["fy"], "years_listed": years},
                              open(os.path.join(R.Q, jid + ".done.json"), "w"), indent=1)
                    json.dump({"id": jid, "title": f"Lender {r['fy']} AR extraction: {tag} (MISSING on BSE)", "priority": 45,
                               "fetch": [], "prompt": "missing", "outputs": ["extract.json"]}, open(jf, "w"), indent=1)
                    continue
                pdf = os.path.join(DL, f"{tag}_{r['fy']}.pdf")
                B._curl(url, out=pdf); time.sleep(2)
                kind = subprocess.run(["file", "-b", pdf], capture_output=True, text=True).stdout if os.path.exists(pdf) else ""
                if "PDF" not in kind:
                    R.log("NOT PDF", r["code"], r["fy"], kind[:60], url); continue
                words, k = to_text(pdf, txt, url); note = f"{words} words, {k} OCR pages"
        else:
            note = "text present"
        json.dump({"id": jid, "title": f"Lender {r['fy']} AR extraction: {tag}", "priority": 45, "fetch": [],
                   "prompt": PROMPT.format(tag=tag, year=r["year"]), "outputs": ["extract.json", "*.md"], "timeout_min": 60,
                   "needs_inputs": "pre-placed by Pi (tools/agyq/lenders_full.py): docs/<tag>_AR_<FY>.txt"},
                  open(jf, "w"), indent=1)
        R.log("queued", jid, note)
    # one commit at the end (the queue runner also commits; per-job git calls here could collide on the index lock)
    for i in range(3):
        R.sync_push("lenders-full: queue jobs (tools/agyq/lenders_full.py)")
        if R.git("diff", "--cached", "--quiet").returncode == 0:
            break
        time.sleep(30)


def status():
    st = {"queued": 0, "done": 0, "failed": 0, "missing": 0, "not queued": 0}
    for r in rows():
        jid = job_id(r)
        d = os.path.join(R.Q, jid + ".done.json")
        if os.path.exists(d):
            s = json.load(open(d))["status"]
            st["done" if s == "done" else "missing" if s.startswith("missing") else "failed"] += 1
        elif os.path.exists(os.path.join(R.Q, jid + ".json")):
            st["queued"] += 1
        else:
            st["not queued"] += 1
    print(st)


def combine():
    os.makedirs(os.path.join(OUT, "raw"), exist_ok=True)
    out, cov = [], {f: 0 for f in FIELDS}
    for r in rows():
        jid = job_id(r); tag = tag_of(r); rec = {"lender": tag, "name": r["name"], "fy": r["fy"], "status": "pending"}
        d = os.path.join(R.Q, jid + ".done.json"); ex = os.path.join(R.RES, jid, "extract.json")
        if os.path.exists(d):
            rec["status"] = json.load(open(d))["status"]
        if os.path.exists(ex):
            try:
                j = json.load(open(ex)); fl = j.get("fields", {})
                json.dump(j, open(os.path.join(OUT, "raw", f"{tag}_{r['fy']}.json"), "w"), indent=1)
                for f in FIELDS:
                    v = fl.get(f) or {}
                    for k in ("value", "unit", "page", "snippet", "note"):
                        rec[f"{f}_{k}"] = str(v.get(k) if v.get(k) is not None else "")[:300]
                    if v.get("value") not in (None, "", "not in document"):
                        cov[f] += 1
            except Exception as e:
                rec["status"] += f" (bad extract.json: {e})"
        out.append(rec)
    keys = ["lender", "name", "fy", "status"] + [f"{f}_{k}" for f in FIELDS for k in ("value", "unit", "page", "snippet", "note")]
    with open(os.path.join(OUT, "lenders_full_agy.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=keys, extrasaction="ignore"); w.writeheader(); w.writerows(out)
    n = sum(1 for x in out if x["status"] == "done")
    open(os.path.join(OUT, "_coverage.txt"), "w").write(f"{n}/{len(out)} lender-years done\n" +
                                                         "\n".join(f"{f}: {c}/{n}" for f, c in cov.items()) + "\n")
    print(open(os.path.join(OUT, "_coverage.txt")).read())


if __name__ == "__main__":
    a = sys.argv[1:]
    if "--status" in a: status()
    elif "--combine" in a: combine()
    else: fetch_and_queue()
