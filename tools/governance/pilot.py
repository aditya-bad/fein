#!/usr/bin/env python3
"""20-company extraction pilot for the minority-dissent prereg (backlog #21 step 2). Extraction only:
no stock returns, no blow-ups, no outcome statistics (that would break the pre-registration).

    python3 -I tools/governance/pilot.py sample      # draw the sample (seeded) -> sample.csv
    python3 -I tools/governance/pilot.py run         # fetch + parse every sampled company -> CSVs + summary.json
    python3 -I tools/governance/pilot.py summary     # recompute summary.json from the CSVs

Sample: research_notes/Backtests/india_pead_live/universe.csv shuffled with random.Random(20261205); walk the
shuffled list, BSE code from industry_map.csv (bse_code column), market cap = universe `shares` x BSE last price
(getScripHeaderData LTP, today) / 1e7; keep the first 20 inside Rs 1,000-20,000 cr. Window 01-Apr-2017..31-Mar-2021,
plus SYMPHONY (517385) 2025 AGM as the known-answer check.
Output: research_notes/Backtests/minority_dissent_pilot/ (sample.csv, resolutions.csv, meetings.csv, pdfs.csv,
summary.json). Research data, not SEBI-registered advice.
"""
import csv
import json
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.dirname(HERE))
import votes                                       # noqa: E402

ROOT = os.path.dirname(os.path.dirname(HERE))
UNIV = os.path.join(ROOT, "research_notes/Backtests/india_pead_live/universe.csv")
IMAP = os.path.join(ROOT, "research_notes/Backtests/india_pead_live/industry_map.csv")
OUT = os.path.join(ROOT, "research_notes/Backtests/minority_dissent_pilot")
SEED, N, LO, HI = 20261205, 20, 1000.0, 20000.0
FRM, TO = "20170401", "20210331"
KNOWN = ("SYMPHONY", "517385", "20250701", "20250831")


def sample():
    univ = list(csv.DictReader(open(UNIV)))
    code = {r["symbol"]: r.get("bse_code") or "" for r in csv.DictReader(open(IMAP))}
    order = [r for r in univ]
    random.Random(SEED).shuffle(order)
    log, kept = [], 0
    for r in order:
        if kept >= N:
            break
        sym, bc = r["sym"], code.get(r["sym"], "")
        row = {"sym": sym, "bse_code": bc, "shares": r["shares"], "ltp": "", "mcap_cr": "", "in_band": ""}
        if bc:
            try:
                d = votes.bse.api("getScripHeaderData/w", Debtflag="", scripcode=bc, seriesid="")
                ltp = float(((d or {}).get("Header") or {}).get("LTP") or 0)
            except (RuntimeError, ValueError):
                ltp = 0.0
            if ltp > 0:
                mc = float(r["shares"]) * ltp / 1e7
                row.update(ltp=ltp, mcap_cr=round(mc, 1), in_band=int(LO <= mc <= HI))
                kept += row["in_band"]
        log.append(row)
        print(row, flush=True)
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "sample.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(log[0]))
        w.writeheader()
        w.writerows(log)


MFIELDS = ["sym", "scrip", "meeting_date", "meeting_type", "master_id", "n_res_api", "xbrl", "n_res_xbrl",
           "n_res_xbrl_ok", "filed", "pdf_used"]
DFIELDS = ["sym", "scrip", "news_dt", "subject", "subcat", "pdfflag", "attachment", "download", "status", "scanned", "pages",
           "n_res", "n_res_ok"]


def run():
    picks = [r for r in csv.DictReader(open(os.path.join(OUT, "sample.csv"))) if r["in_band"] == "1"]
    jobs = [(r["sym"], r["bse_code"], FRM, TO) for r in picks] + [KNOWN]
    allr, allm, alld, pdfres = [], [], [], []
    for sym, scrip, frm, to in jobs:
        print(f"== {sym} {scrip} {frm}-{to}", flush=True)
        res, meetings, docs = votes.collect(scrip, frm, to, pdf_too=True, log=print)
        for x in res + meetings + docs:
            x["sym"] = sym
        for d in docs:                                # every parsed PDF resolution, for the PDF-vs-XBRL check
            for r in d.get("_res") or []:
                pdfres.append(dict(r, sym=sym, scrip=scrip, news_dt=d["news_dt"], doc=os.path.basename(d["_path"])))
        allr += res
        allm += meetings
        alld += docs
        print(f"   meetings {len(meetings)} (xbrl ok {sum(m['xbrl'] == 'ok' for m in meetings)}), "
              f"resolutions {len(res)}, pdfs {len(docs)}", flush=True)
    votes.write_csv(allr, os.path.join(OUT, "resolutions.csv"), ["sym"] + votes.FIELDS)
    votes.write_csv(pdfres, os.path.join(OUT, "pdf_resolutions.csv"), ["sym", "news_dt"] + votes.FIELDS)
    votes.write_csv(allm, os.path.join(OUT, "meetings.csv"), MFIELDS)
    votes.write_csv(alld, os.path.join(OUT, "pdfs.csv"), DFIELDS)
    summary()


def _f(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def summary():
    R = list(csv.DictReader(open(os.path.join(OUT, "resolutions.csv"))))
    M = list(csv.DictReader(open(os.path.join(OUT, "meetings.csv"))))
    D = list(csv.DictReader(open(os.path.join(OUT, "pdfs.csv"))))
    P = list(csv.DictReader(open(os.path.join(OUT, "pdf_resolutions.csv"))))
    test = [r for r in R if r["sym"] != KNOWN[0] or r["meeting_date"] < "2022"]
    Mall = [m for m in M if m["sym"] != KNOWN[0] or m["meeting_date"] < "2022"]
    Mt = [m for m in Mall if m["xbrl"] != "superseded"]
    Dt = [d for d in D if d["sym"] != KNOWN[0] or d["news_dt"] < "2022"]
    syms = sorted({m["sym"] for m in Mt} | {d["sym"] for d in Dt})
    s = {"companies_with_any_meeting": len(syms),
         "meetings": len(Mt),
         "meetings_by_type": {t: sum(m["meeting_type"] == t for m in Mt) for t in sorted({m["meeting_type"] for m in Mt})},
         "meetings_xbrl_ok": sum(m["xbrl"] == "ok" for m in Mt),
         "meeting_filings_superseded": len(Mall) - len(Mt),
         "meetings_by_company": {k: sum(m["sym"] == k for m in Mt) for k in syms},
         "pdf_docs": len(Dt),
         "pdf_downloaded": sum(d["status"] != "" for d in Dt),
         "pdf_download_route": {k: sum(d["download"] == k for d in Dt) for k in sorted({d["download"] for d in Dt})},
         "pdf_status": {k: sum(d["status"] == k for d in Dt) for k in sorted({d["status"] for d in Dt})},
         "pdf_scanned": sum(d.get("scanned") == "1" for d in Dt),
         "pdf_vote_docs_downloaded": sum(d["status"] not in ("", "no_vote_table") for d in Dt),
         "pdf_vote_docs_scanned": sum(d["status"] not in ("", "no_vote_table") and d.get("scanned") == "1" for d in Dt),
         "pdf_vote_docs_machine_readable_ok": sum(d["status"] == "ok" for d in Dt),
         "resolutions": len(test),
         "resolutions_check_ok": sum(r["check"] == "ok" for r in test),
         "resolutions_by_source": {k: sum(r["source"] == k for r in test) for k in sorted({r["source"] for r in test})},
         "by_category": {}}
    for c in sorted({r["category"] for r in test}):
        rows = [r for r in test if r["category"] == c and r["check"] == "ok"]
        s["by_category"][c] = {"n": len(rows),
                               "np_against_ge25": sum((_f(r["np_against_pct"]) or 0) >= 25 for r in rows),
                               "np_against_ge15": sum((_f(r["np_against_pct"]) or 0) >= 15 for r in rows),
                               "np_against_ge35": sum((_f(r["np_against_pct"]) or 0) >= 35 for r in rows),
                               "headline_ge25": sum((_f(r["headline_against_pct"]) or 0) >= 25 for r in rows)}
    for r in test:
        try:
            r["np_turnout"] = (float(r["i_polled"]) + float(r["ni_polled"])) / (float(r["i_held"]) + float(r["ni_held"]))
        except (ValueError, ZeroDivisionError):
            r["np_turnout"] = None
    flag = [r for r in test if r["category"] in votes.FLAG_CATS and r["check"] == "ok"]
    import re
    kmp = re.compile(r"managing director|whole[- ]?time|executive director|chairman|\bceo\b|\bcfo\b|"
                     r"key managerial|promoter", re.I)

    def narrow(r):        # proposed tighter definition (pilot section 6): turnout >= 5% of non-promoter shares;
        if r["category"] == "preferential" and r["promoter_interested"] != "yes":      # preferential to promoter only
            return False
        if r["category"] == "remuneration" and not (r["promoter_interested"] == "yes" or kmp.search(r["res_text"])):
            return False                                    # executive / promoter / KMP pay only
        return (r["np_turnout"] or 0) >= 0.05
    for th in (15, 25, 35):
        hit = [r for r in flag if (_f(r["np_against_pct"]) or 0) >= th and narrow(r)]
        s[f"narrow_flag_np_against_ge{th}"] = len(hit)
        s[f"narrow_flag_np_against_ge{th}_companies"] = len({r["sym"] for r in hit})
    s["narrow_flag_resolutions"] = sum(narrow(r) for r in flag)
    s["director_appointment_np_ge25_turnout_ge5"] = sum(
        r["category"] == "director_appointment" and (_f(r["np_against_pct"]) or 0) >= 25 and (r["np_turnout"] or 0) >= 0.05
        for r in test)
    s["asset_sale_np_ge25"] = sum(r["category"] == "asset_sale" and (_f(r["np_against_pct"]) or 0) >= 25 for r in test)
    for mt in (0.05, 0.10):
        hit = [r for r in flag if (_f(r["np_against_pct"]) or 0) >= 25 and (r["np_turnout"] or 0) >= mt]
        s[f"flag_np_against_ge25_turnout_ge{int(mt * 100)}pct"] = len(hit)
        s[f"flag_np_against_ge25_turnout_ge{int(mt * 100)}pct_companies"] = len({r["sym"] for r in hit})
    s["flag_category_resolutions"] = len(flag)
    for th in (15, 25, 35):
        hit = [r for r in flag if (_f(r["np_against_pct"]) or 0) >= th]
        s[f"flag_np_against_ge{th}"] = len(hit)
        s[f"flag_np_against_ge{th}_companies"] = len({r["sym"] for r in hit})
    s["flag_np_ge25_list"] = [f'{r["sym"]} {r["meeting_date"]} #{r["res_no"]} {r["category"]} '
                              f'int={r["promoter_interested"]} np={r["np_against_pct"]} head={r["headline_against_pct"]} '
                              f'np_turnout={round(r["np_turnout"] * 100, 1) if r["np_turnout"] is not None else None}%'
                              for r in flag if (_f(r["np_against_pct"]) or 0) >= 25]
    # PDF parser vs XBRL on the same resolution (meeting date within 12 days, same res_no)
    X = {}
    for r in R:
        if r["source"] == "xbrl" and r["check"] == "ok":
            X.setdefault((r["scrip"], r["res_no"]), []).append(r)
    keys = [f"{c}_{k}" for c in votes.CATS for k in ("polled", "for", "against")]
    cmp_n = cmp_exact = cmp_np_close = 0
    mism = []
    for p in P:
        if p["check"] != "ok":
            continue
        cands = [x for x in X.get((p["scrip"], p["res_no"]), [])
                 if 0 <= (votes._dt(p["news_dt"]) - votes._dt(x["meeting_date"])).days <= 12]
        if not cands:
            continue
        x = cands[0]
        cmp_n += 1
        same = all(_f(p[k]) == _f(x[k]) for k in keys)
        cmp_exact += same
        a, b = _f(p["np_against_pct"]), _f(x["np_against_pct"])
        cmp_np_close += (a is not None and b is not None and abs(a - b) < 0.1)
        if not same:
            mism.append(f'{p["sym"]} {x["meeting_date"]} #{p["res_no"]} ' +
                        ", ".join(f"{k} pdf={p[k]} xbrl={x[k]}" for k in keys if _f(p[k]) != _f(x[k])))
    s["pdf_vs_xbrl"] = {"pairs": cmp_n, "all_9_vote_numbers_equal": cmp_exact, "np_against_within_0.1pt": cmp_np_close,
                        "mismatches": mism[:20]}
    s["pdf_parse_ok_resolutions"] = sum(p["check"] == "ok" for p in P)
    s["pdf_parse_resolutions"] = len(P)
    known = [r for r in R if r["sym"] == KNOWN[0] and r["meeting_date"] >= "2025"]
    s["known_answer_symphony_2025"] = [f'{r["source"]} #{r["res_no"]} {r["category"]} np={r["np_against_pct"]} '
                                       f'head={r["headline_against_pct"]} [{r["check"]}]' for r in known]
    with open(os.path.join(OUT, "summary.json"), "w") as f:
        json.dump(s, f, indent=1)
    print(json.dumps(s, indent=1))


if __name__ == "__main__":
    {"sample": sample, "run": run, "summary": summary}[sys.argv[1]]()
