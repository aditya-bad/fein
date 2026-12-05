#!/usr/bin/env python3
"""Shareholder voting results (Reg 44(3)) for a BSE scrip: per-resolution votes by category, net of promoter votes.

Roadmap stage 2/3 (hard filter / signal) for the minority-dissent pre-registration
(research_notes/Backtests/minority_dissent_prereg_DRAFT.md; L68, L70, L72).

    python3 -I tools/governance/votes.py scrip 517385 --from 20250701 --to 20250810          # XBRL, PDF fallback
    python3 -I tools/governance/votes.py scrip 517385 --from 20170401 --to 20210331 --pdf-too --out x.csv
    python3 -I tools/governance/votes.py parse-pdf FILE.pdf        # parse one cached scrutiniser/outcome PDF
    python3 -I tools/governance/votes.py parse-xbrl FILE.xml       # parse one cached voting XBRL (.xml or iXBRL .html)

Sources (all public, BSE; >= 1.5 s between requests via tools/bse_fetch.py, curl --http2):
  1. Structured "Voting Results" filings: api VotingResults/w?type=2|3|5|6 (AGM|EGM|Postal ballot|Court convened)
     -> one row per resolution with Fld_XMLName = /XBRLFILES/VTUploadDocument/...xml (2016+ plain XBRL) or
     .../VT.html (inline XBRL, ~2024+). Contexts carry Resolution n x CategoryOfShareholders x ModeOfVoting,
     so the category table is read exactly (no layout guessing). Primary source.
  2. Announcements (tools/bse_fetch.py) in category AGM/EGM / Postal Ballot whose subject is a scrutiniser report,
     voting results or "Outcome of AGM/EGM": the PDF is fetched from AttachHis, then AttachLive, then
     CorpAttachment/<yyyy>/<m>/ (older PDFFLAG=2 files live only there), cached under ~/fein-data/votes/pdf/,
     converted with `pdftotext -layout` and parsed by `parse_pdf_text` (fallback when no XBRL exists).
Downloaded files are untrusted data: run this script with `python3 -I`; files are only read as text/bytes and
pdftotext runs as a subprocess with a timeout. Image-only PDFs (no text layer) are marked "scanned"; PDFs whose
scanner-OCR text layer gives no parseable table are marked "ocr_garbled" (no OCR in the cloud; agy/tesseract on the Pi).

Output row per resolution: scrip, meeting_date, meeting_type, res_no, res_text (short), category, promoter_interested,
{p,i,ni}_{held,polled,for,against}, np_against_pct = (i_against + ni_against) / (i_polled + ni_polled) * 100,
headline_against_pct, source (xbrl|pdf), check (ok | reason).
Research data, not SEBI-registered advice.
"""
import argparse
import csv
import datetime as dt
import html
import json
import os
import re
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))          # tools/ (our own code, not the download dir)
import bse_fetch as bse                            # noqa: E402

CACHE = os.path.expanduser(os.environ.get("FEIN_VOTES_CACHE", "~/fein-data/votes"))
SITE = "https://www.bseindia.com"
MEETING_TYPES = {"2": "AGM", "3": "EGM", "5": "Postal Ballot", "6": "Court Convened"}
CATS = ("p", "i", "ni")
FIELDS = ["scrip", "meeting_date", "meeting_type", "res_no", "res_text", "category", "promoter_interested",
          "res_type"] + [f"{c}_{k}" for c in CATS for k in ("held", "polled", "for", "against")] + \
         ["tot_polled", "tot_against", "headline_against_pct", "np_against_pct", "source", "doc", "check"]
FLAG_CATS = {"related_party", "s186_loans_investments", "s180_borrowing_charge", "scheme", "preferential",
             "remuneration"}

# ---------------------------------------------------------------- classification

_RULES = [  # first match wins; order matters (e.g. "auditor ... remuneration" is an auditor item)
    ("accounts_dividend", r"financial statements?|annual accounts|balance sheet|\bdividend|\bdivided on equity|"
                          r"audited (standalone|consolidated)"),
    ("auditor", r"\baudit(or|ors)\b|cost audi|cost accountants?|audit of the cost|statutory\s+a\s?u\s?d\s?i\s?t|"
                r"secretarial auditor"),
    ("scheme", r"scheme of (arrangement|amalgamation|merger|demerger|compromise)|amalgamation|demerger"),
    ("related_party", r"related[ -]part|\brpts?\b|section 188|material (related )?(party )?transaction|"
                      r"regulation 23\b"),
    ("s186_loans_investments", r"\b186\b|loans?,? (and |or )?(make )?investments?|inter[- ]?corporate|"
                               r"give (any )?(loans?|guarantees?)|provide (any )?securit(y|ies) in connection"),
    ("asset_sale", r"sell,? lease or otherwise dispose|dispos(e|al) of (the )?(whole|substantially)|divest|"
                   r"(sell|sale|transfer)[^.]{0,60}(undertaking|shareholding|stake|business)"),
    ("s180_borrowing_charge", r"\b180\b|borrow(ing)? (limit|powers?|money|monies)|borrowing|create (a )?charge|"
                              r"creation of (charge|mortgage)|mortgage|hypothecat"),
    ("preferential", r"preferential|warrants?\b"),
    ("remuneration", r"remuneration|commission|\bminimum remuneration|managerial|\bsection 197\b|"
                     r"variation in (the )?terms|revision in (the )?(terms|salary)|\bsalary"),
    ("director_appointment", r"\b(re-?)?appoint|re-?designat|director|retires? by rotation|continuation of"),
]


def classify(text):
    t = (text or "").lower()
    for cat, rx in _RULES:
        if re.search(rx, t):
            return cat
    return "other"


def short(text, n=140):
    t = re.sub(r"\s+", " ", html.unescape(text or "")).strip()
    return t if len(t) <= n else t[:n - 1] + "…"


# ---------------------------------------------------------------- numbers

def np_against(r):
    """Non-promoter against-% = (inst_against + noninst_against) / (inst_polled + noninst_polled) * 100."""
    try:
        den = r["i_polled"] + r["ni_polled"]
        return round(100.0 * (r["i_against"] + r["ni_against"]) / den, 2) if den > 0 else None
    except (TypeError, KeyError):
        return None


def check_row(r, tol=0.005):
    """Accounting identities that a correctly read category table satisfies. Returns 'ok' or a reason."""
    for c in CATS:
        pol, f, a = r.get(f"{c}_polled"), r.get(f"{c}_for"), r.get(f"{c}_against")
        if None in (pol, f, a):
            return f"missing {c}"
        if f + a > pol * (1 + tol) + 2:
            return f"{c}: for+against > polled"
        if pol > 0 and f + a < pol * 0.90:          # invalid/abstain rarely > 10% of a category
            return f"{c}: for+against << polled"
        held = r.get(f"{c}_held")
        if held is not None and held > 0 and pol > held * (1 + tol) + 2:
            return f"{c}: polled > held"
    tp = r.get("tot_polled")
    if tp is not None and tp > 0:
        s = sum(r[f"{c}_polled"] for c in CATS)
        if abs(s - tp) > max(2, tp * tol):
            return "categories != total polled"
    return "ok"


def finish(r):
    r["np_against_pct"] = np_against(r)
    tp, ta = r.get("tot_polled"), r.get("tot_against")
    if tp is None and all(r.get(f"{c}_polled") is not None for c in CATS):
        tp = r["tot_polled"] = sum(r[f"{c}_polled"] for c in CATS)
        ta = r["tot_against"] = sum(r[f"{c}_against"] for c in CATS)
    r["headline_against_pct"] = round(100.0 * ta / tp, 2) if tp and ta is not None else None
    r["category"] = classify(r.get("res_text_full") or r.get("res_text"))
    r["res_text"] = short(r.get("res_text_full") or r.get("res_text"))
    r["check"] = check_row(r)
    return r


# ---------------------------------------------------------------- XBRL (plain .xml and inline .html)

def _num(s):
    s = re.sub(r"<[^>]+>", "", s or "").strip().replace(",", "")
    if s in ("", "-", "NIL", "Nil", "nil"):
        return 0.0
    try:
        return float(s)
    except ValueError:
        return None


def _cat_of(members):
    m = " ".join(members)
    if "Promoter" in m:
        return "p"
    if "NonInstitution" in m:
        return "ni"
    if "Institution" in m:
        return "i"
    if "TotalShareholding" in m:
        return "tot"
    return None


def parse_xbrl(text):
    """Parse a BSE voting-results XBRL instance (plain XML or inline XBRL HTML).
    Returns (meeting: dict, resolutions: list of dicts)."""
    ctx = {}
    for cid, body in re.findall(r"<xbrli:context\s+id=['\"]([^'\"]+)['\"][^>]*>(.*?)</xbrli:context>", text, re.S):
        res = re.search(r"ResolutionsDomain>\s*([^<]+?)\s*<", body)
        mem = re.findall(r"explicitMember[^>]*>\s*([^<]+?)\s*<", body)
        rn = None
        if res and "Member" in res.group(1):          # variant: category written into the typed member
            mem = mem + [res.group(1)]
            res = None
        if res:
            mm = re.search(r"(\d+)\s*$", res.group(1))
            rn = int(mm.group(1)) if mm else res.group(1)
        elif mem:                                   # inline XBRL: resolution only in the id, e.g. ResolutionPITotal1
            mm = re.search(r"(\d+)$", cid)
            rn = int(mm.group(1)) if mm else None
        mode = "total"
        for x in mem:
            if "EVoting" in x:
                mode = "evoting"
            elif "PostalBallot" in x:
                mode = "postal"
            elif "Poll" in x:
                mode = "poll"
        ctx[cid] = (rn, _cat_of(mem), mode if mem else None)
    facts = []
    # plain XML facts: <in-bse-voting:Name contextRef="X" ...>value</in-bse-voting:Name>
    for name, attrs, val in re.findall(r"<in-bse-voting:(\w+)\s+([^>]*contextRef[^>]*)>(.*?)</in-bse-voting:\1>",
                                       text, re.S):
        facts.append((name, attrs, val))
    # inline XBRL: <ix:nonFraction name='in-bse-voting:Name' contextRef='X'>value</ix:nonFraction>
    for kind, attrs, val in re.findall(r"<ix:(nonFraction|nonNumeric)\s+([^>]*)>(.*?)</ix:\1>", text, re.S | re.I):
        m = re.search(r"name=['\"]in-bse-voting:(\w+)['\"]", attrs)
        if m:
            facts.append((m.group(1), attrs, val))
    meeting, res = {}, {}
    numkey = {"NumberOfSharesHeld": "held", "NumberOfVotesPolled": "polled", "NumberOfVotesInFavour": "for",
              "NumberOfVotesAgainst": "against"}
    for name, attrs, val in facts:
        cm = re.search(r"contextRef=['\"]([^'\"]+)['\"]", attrs)
        rn, cat, mode = ctx.get(cm.group(1), (None, None, None)) if cm else (None, None, None)
        sval = html.unescape(re.sub(r"<[^>]+>", " ", val)).strip()
        if rn is None:
            if name in ("TypeOfMeeting", "DateOfMeeting", "NameOfTheCompany", "ScripCode", "Symbol"):
                meeting[name] = sval
            continue
        d = res.setdefault(rn, {"res_no": rn, "_modes": {}})
        if name == "DescriptionOfResolutionConsidered":
            d["res_text_full"] = sval
        elif name == "TypeOfResolution":
            d["res_type"] = sval
        elif name == "WhetherPromoterOrPromoterGroupAreInterestedInTheAgendaOrResolution":
            d["promoter_interested"] = "yes" if sval.lower() in ("true", "yes", "y") else "no"
        elif name in numkey and cat:
            d["_modes"].setdefault((cat, mode), {})[numkey[name]] = _num(val)
    out = []
    for rn in sorted(res, key=lambda x: (isinstance(x, str), x)):
        d = res.pop(rn)
        modes = d.pop("_modes")
        for c in CATS + ("tot",):
            tot = modes.get((c, "total"))
            parts = [v for (cc, mo), v in modes.items() if cc == c and mo != "total"]
            if tot is None and parts:                   # no Total member: sum the voting modes
                tot = {k: sum((p.get(k) or 0) for p in parts) for k in ("polled", "for", "against")}
                tot["held"] = max((p.get("held") or 0) for p in parts)
            if tot is None:
                continue
            pre = "tot" if c == "tot" else c
            for k in ("held", "polled", "for", "against"):
                if pre == "tot" and k in ("held", "for"):
                    continue
                d[f"{pre}_{k}"] = tot.get(k)
        out.append(finish(d))
    return meeting, out


# ---------------------------------------------------------------- PDF text (scrutiniser / Reg 44 outcome)

_NUM = r"(?<![\w.,])(?:\d{1,3}(?:,\d{2,3})+|\d+)(?:\.\d+)?(?![\w,])"


def _nums(s):
    return [float(x.replace(",", "")) for x in re.findall(_NUM, s)]


def _read_row(line):
    """Map one table row to held/polled/for/against. Tokens with a decimal point are percentages and are
    ignored for counts (layouts differ: %for may sit between for and against). Standard SEBI order of the
    count columns is held, polled, for, against [, invalid]; if held is printed on another line the row
    starts at polled. Else search for (polled, for, against) with for + against ~= polled."""
    toks = re.findall(_NUM, line)
    vals = [float(x.replace(",", "")) for x in toks]
    if vals and all(v == 0 for v in vals):
        return {"held": 0.0, "polled": 0.0, "for": 0.0, "against": 0.0}
    c = [float(x.replace(",", "")) for x in toks if "." not in x]

    def ok(p, f, a):
        return p > 0 and abs(f + a - p) <= max(2, 0.005 * p)
    if len(c) >= 4:
        h, p, f, a = c[:4]
        if ok(p, f, a) and h >= p * 0.999:
            return {"held": h, "polled": p, "for": f, "against": a}
        if p == 0 and f == 0 and a == 0:
            return {"held": h, "polled": 0.0, "for": 0.0, "against": 0.0}
    if len(c) >= 3 and ok(*c[:3]):
        return {"held": None, "polled": c[0], "for": c[1], "against": c[2]}
    for i in range(len(c)):
        for j in range(i + 1, min(i + 3, len(c))):
            for k in range(j + 1, min(j + 3, len(c))):
                if ok(c[i], c[j], c[k]):
                    held = c[i - 1] if i >= 1 and c[i - 1] >= c[i] * 0.999 else None
                    return {"held": held, "polled": c[i], "for": c[j], "against": c[k]}
    return None


def _label(line):
    m = re.search(_NUM, line)
    return (line[:m.start()] if m else line).strip().lower()


_RES_HEAD = re.compile(r"^\s*(?:resolution|item|agenda)\s*(?:no\.?|number|#)?\s*[:.\-]?\s*(\d{1,2})\b", re.I)


def parse_pdf_text(text):
    """Parse pdftotext -layout output of a Reg 44 voting-results / scrutiniser report into resolution dicts.
    A table = the category TOTAL rows (Promoter, Public-Institutions, Public-Non-Institutions[, grand TOTAL]).
    Returns (status, resolutions): status 'ok' | 'no_text' | 'no_table'."""
    if len(re.sub(r"\s", "", text)) < 200:
        return "no_text", []
    lines = text.splitlines()
    rows = []                                    # (line_idx, label, numbers)
    for i, ln in enumerate(lines):
        nums = _nums(ln)
        if len(nums) >= 5:
            rows.append((i, _label(ln), ln, ln.lower()))
    tables, cur = [], []
    # Format A: rows whose own line says TOTAL -> P total, I total, NI total, grand total (in that order).
    tot_rows = [r for r in rows if re.search(r"\btotal\b", r[3])]
    if len(tot_rows) >= 3:
        for r in tot_rows:
            cur.append(r)
            if len(cur) == 4 or (len(cur) == 3 and _is_last_of_table(rows, r, tot_rows)):
                tables.append(cur)
                cur = []
    else:
        # Format B: one row per category, labelled on its own line.
        for r in rows:
            lab = r[1]
            if "promoter" in lab:
                cur = [r]
            elif cur and "non" in lab and "institution" in lab.replace(" ", ""):
                cur.append(r)
                tables.append(cur)
                cur = []
            elif cur and "institution" in lab:
                cur.append(r)
    out, prev_end = [], 0
    for t in tables:
        start = t[0][0]
        # the header lines between the previous table and this one hold the resolution text
        head = lines[prev_end:start]
        prev_end = t[-1][0] + 1
        cats = [_read_row(r[2]) for r in t[:3]]
        d = {"res_no": None, "res_text_full": "", "promoter_interested": None}
        if len(t) >= 4:
            g = _read_row(t[3][2])
            if g:
                d["tot_polled"], d["tot_against"] = g["polled"], g["against"]
        for c, v in zip(CATS, cats):
            for k in ("held", "polled", "for", "against"):
                d[f"{c}_{k}"] = v.get(k) if v else None
        htxt = "\n".join(head)
        for ln in head:
            m = _RES_HEAD.match(ln)
            if m:
                d["res_no"] = int(m.group(1))
        m = re.search(r"interested[^\n]*?\b(yes|no)\b", htxt, re.I | re.S) or \
            re.search(r"interested.{0,120}?\b(yes|no)\b", htxt, re.I | re.S)
        if m:
            d["promoter_interested"] = m.group(1).lower()
        m = re.search(r"(ordinary|special)\s+resolution", htxt, re.I)
        if m:
            d["res_type"] = m.group(1).title()
        d["res_text_full"] = _res_text(head)
        out.append(finish(d))
    for k, d in enumerate(out, 1):
        if d["res_no"] is None:
            d["res_no"] = k
    return ("ok" if out else "no_table"), out


def _is_last_of_table(rows, r, tot_rows):
    """Three TOTAL rows and no grand total: the table ends when the next TOTAL row is far below (a new table)."""
    k = tot_rows.index(r)
    return k + 1 >= len(tot_rows) or tot_rows[k + 1][0] - r[0] > 12


_SKIP = re.compile(r"no\. of|mode of voting|category|polled|in favou?r|against|outstanding|\(\d\)|^\s*shares\s*$|"
                   r"resolution required|whether promoter|interested|^\s*e-?voting|^\s*poll\b|postal ballot|total", re.I)


def _res_text(head):
    keep = []
    for ln in head[-40:]:
        s = ln.strip()
        if not s or _SKIP.search(s) or len(_nums(s)) >= 3:
            continue
        s = re.sub(r"^(?:resolution|item|agenda)\s*(?:no\.?)?\s*[:.\-]?\s*\d{1,2}\s*[:.\-]?\s*", "", s, flags=re.I)
        keep.append(s)
    return " ".join(keep[-6:])


def pdf_to_text(path, timeout=60):
    with open(path, "rb") as f:
        if f.read(5) != b"%PDF-":
            return None
    r = subprocess.run(["pdftotext", "-layout", path, "-"], capture_output=True, timeout=timeout)
    return r.stdout.decode("utf-8", "replace")


def scanned_pages(path, timeout=60):
    """(pages, pages carrying a page-size raster image) via `pdfimages -list`. A page-size image means the
    filing is a scan, whatever text layer (scanner OCR, e.g. font HiddenHorzOCR) sits on top of it."""
    r = subprocess.run(["pdfimages", "-list", path], capture_output=True, timeout=timeout)
    big = set()
    for ln in r.stdout.decode("utf-8", "replace").splitlines()[2:]:
        f = ln.split()
        if len(f) > 4 and f[2] == "image" and f[3].isdigit() and f[4].isdigit() and int(f[3]) >= 1000 \
                and int(f[4]) >= 1000:
            big.add(f[0])
    r = subprocess.run(["pdfinfo", path], capture_output=True, timeout=timeout)
    m = re.search(r"Pages:\s+(\d+)", r.stdout.decode("utf-8", "replace"))
    return (int(m.group(1)) if m else 0), len(big)


def pdf_status(path):
    """Return (status, resolutions, n_pages, scanned). status:
    ok                 table(s) parsed and at least one passes the accounting checks
    table_unverified   tables found but none passes the checks (misread / OCR digit errors)
    no_vote_table      readable text but no category table (covering letter, proceedings, narrative outcome)
    scanned_no_text    image-only scan, no text layer (needs OCR)
    scanned_unparsed   scan with a scanner-OCR text layer that does not yield a table (needs OCR/agy)
    unparsed           digital text mentioning votes against but no table found (parser gap)
    not_pdf"""
    txt = pdf_to_text(path)
    if txt is None:
        return "not_pdf", [], 0, False
    pages, big = scanned_pages(path)
    scanned = pages > 0 and big >= max(1, pages // 2)
    if len(re.sub(r"\s", "", txt)) < 100 * max(1, pages):
        return ("scanned_no_text" if scanned or big else "no_vote_table"), [], pages, scanned or big > 0
    st, res = parse_pdf_text(txt)
    if st == "ok" and any(r["check"] == "ok" for r in res):
        return "ok", res, pages, scanned
    if res:
        return "table_unverified", res, pages, scanned
    if not re.search(r"against", txt, re.I):
        return "no_vote_table", [], pages, scanned
    return ("scanned_unparsed" if scanned else "unparsed"), [], pages, scanned


# ---------------------------------------------------------------- BSE fetching

def _dt(s):
    return dt.date.fromisoformat(s[:10])


def _cached_json(key, fn):
    """API answers are cached under CACHE/api/<key>.json so a re-run makes no repeat requests."""
    path = os.path.join(CACHE, "api", key + ".json")
    if os.path.exists(path):
        with open(path) as f:
            return json.load(f)
    data = fn()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path + ".tmp", "w") as f:
        json.dump(data, f)
    os.replace(path + ".tmp", path)
    return data


def _voting_api(scrip, t, frm, to):
    """VotingResults/w for one meeting type and window (dates dd/mm/yyyy). Tested 05-Dec-2026: the API sometimes
    answers {} (no "Table") for a window that does hold meetings (NAVA 513023: 01/04/2017-31/03/2021 gives 4 AGMs,
    01/04/2017-01/04/2018 and the no-date call give {}), while an empty window gives {"Table": []}. So on {} the
    window is halved until it is <= 7 days; windows still answering {} are reported in "unresolved"."""
    rows, unresolved, todo, calls = [], [], [(_dt(frm), _dt(to))], [0]
    while todo:
        a, b = todo.pop(0)
        for attempt in range(2):                     # {} is often transient: one retry before halving
            try:
                d = bse.api("VotingResults/w", fromdt=a.strftime("%d/%m/%Y"), todt=b.strftime("%d/%m/%Y"),
                            type=t, scripcode=str(scrip))
            except RuntimeError as e:
                d = {"error": str(e)[:200]}
            if isinstance(d, dict) and "Table" in d:
                break
            time.sleep(3)
        calls[0] += attempt + 1
        if isinstance(d, dict) and "Table" in d:
            rows += d["Table"] or []
        elif (b - a).days > 7:
            mid = a + (b - a) // 2
            todo[:0] = [(a, mid), (mid + dt.timedelta(days=1), b)]
        else:
            unresolved.append([a.isoformat(), b.isoformat()])
    seen, out = set(), []
    for r in rows:
        k = (r.get("Fld_MasterID"), r.get("fld_srno"))
        if k not in seen:
            seen.add(k)
            out.append(r)
    return {"Table": out, "unresolved": unresolved, "calls": calls[0]}


def xbrl_meetings(scrip, frm, to):
    """{(meeting_type, meeting_date, master_id): [rows]} from the structured Voting Results API."""
    out = {}
    for t, name in MEETING_TYPES.items():
        d = _cached_json(f"voting_{scrip}_t{t}_{frm}_{to}", lambda: _voting_api(scrip, t, frm, to))
        if d.get("unresolved"):
            out.setdefault(("_unresolved", name, None), []).extend(d["unresolved"])
        for r in (d or {}).get("Table") or []:
            md = (r.get("Fld_MeetingDate") or "")[:10]
            if md and frm <= md.replace("-", "") <= to:
                out.setdefault((name, md, r.get("Fld_MasterID")), []).append(r)
    return out


def fetch_cached(url, sub, name=None):
    os.makedirs(os.path.join(CACHE, sub), exist_ok=True)
    fn = os.path.join(CACHE, sub, name or os.path.basename(url))
    if os.path.exists(fn) and os.path.getsize(fn) > 0:
        return fn
    try:
        bse._curl(url, out=fn, tries=2)
    except RuntimeError:
        if os.path.exists(fn):
            os.remove(fn)
        return None
    return fn


_VOTE_SUBJ = re.compile(r"scrutini[sz]er|voting result|outcome of (the )?(agm|egm|postal|annual|extra|court|meeting)|"
                        r"postal ballot.{0,20}(result|outcome)|result of postal|reg(ulation)?\.? ?44", re.I)


def vote_announcements(scrip, frm, to):
    rows = _cached_json(f"ann_{scrip}_{frm}_{to}", lambda: bse.all_announcements(str(scrip), frm, to))
    keep = []
    for r in rows:
        cat = (r.get("CATEGORYNAME") or "").strip().lower()
        subj = f"{r.get('NEWSSUB') or ''} {r.get('SUBCATNAME') or ''}"
        if (cat in ("agm/egm", "postal ballot", "court/ nclt convened meeting") or "meeting" in cat
                or "postal" in subj.lower()) and _VOTE_SUBJ.search(subj):
            keep.append(r)
    return rows, keep


def download_announcement_pdf(r):
    """AttachHis, then AttachLive, then CorpAttachment/<yyyy>/<m>/ (used by older PDFFLAG=2 rows).
    Returns (path or None, how)."""
    name = r.get("ATTACHMENTNAME")
    if not name:
        return None, "no_attachment"
    d = _dt(r["NEWS_DT"])
    urls = [bse.attachment_url(name, False), bse.attachment_url(name, True),
            f"{SITE}/xml-data/corpfiling/CorpAttachment/{d.year}/{d.month}/{name}"]
    if str(r.get("PDFFLAG")) == "2":
        urls = urls[2:] + urls[:2]
    for u in urls:
        fn = fetch_cached(u, "pdf", os.path.basename(name))
        if fn:
            with open(fn, "rb") as f:
                if f.read(5) == b"%PDF-":
                    return fn, u.split("/corpfiling/")[1].split("/")[0]
            os.remove(fn)                  # an HTML error page saved as .pdf
    return None, "not_found"


def collect(scrip, frm, to, pdf_too=False, log=print):
    """All resolutions for a scrip in [frm, to] (YYYYMMDD). XBRL first; for meetings without a usable XBRL,
    the matching announcement PDFs. With pdf_too, PDFs are fetched and parsed for every meeting (coverage study).
    Returns (resolutions, meetings, pdf_docs)."""
    res, meetings, docs = [], [], []
    xm = xbrl_meetings(scrip, frm, to)
    unresolved = {k[1]: v for k, v in xm.items() if k[0] == "_unresolved"}
    xm = {k: v for k, v in xm.items() if k[0] != "_unresolved"}
    if unresolved:
        log(f"  VotingResults API windows still answering {{}}: {unresolved}")
    for (mtype, md, mid), rows in sorted(xm.items(), key=lambda kv: kv[0][1]):
        m = {"scrip": scrip, "meeting_date": md, "meeting_type": mtype, "master_id": mid,
             "n_res_api": len(rows), "xbrl": "", "n_res_xbrl": 0, "n_res_xbrl_ok": 0}
        names = sorted({r.get("Fld_XMLName") for r in rows if r.get("Fld_XMLName")})
        got = []
        for nm in names:
            fn = fetch_cached(SITE + nm, "xbrl")
            if not fn:
                m["xbrl"] = "download_failed"
                continue
            with open(fn, encoding="utf-8", errors="replace") as f:
                _, rr = parse_xbrl(f.read())
            for r in rr:
                r.update(scrip=scrip, meeting_date=md, meeting_type=mtype, source="xbrl", doc=os.path.basename(fn))
            got += rr
        if got:
            m["xbrl"] = "ok"
        elif not names:
            m["xbrl"] = "no_xml_in_api"
        m["n_res_xbrl"] = len(got)
        m["n_res_xbrl_ok"] = sum(r["check"] == "ok" for r in got)
        m["filed"] = max((r.get("Filing_Date_Time") or "") for r in rows)
        m["_res"] = got
        meetings.append(m)
    # A meeting filed twice (e.g. SYMPHONY AGM 2025: master ids 79271 and 79272, 3 min apart) keeps the filing
    # with the most rows passing the checks, then the latest; the other is marked superseded.
    best = {}
    for m in meetings:
        k = (m["meeting_type"], m["meeting_date"])
        if k not in best or (m["n_res_xbrl_ok"], m["filed"]) > (best[k]["n_res_xbrl_ok"], best[k]["filed"]):
            best[k] = m
    for m in meetings:
        if best[(m["meeting_type"], m["meeting_date"])] is m:
            res += m.pop("_res")
        else:
            m.pop("_res")
            m["xbrl"] = "superseded"
    meetings = [m for m in meetings if m["xbrl"] != "superseded"] + [m for m in meetings if m["xbrl"] == "superseded"]
    if pdf_too or any(m["xbrl"] != "ok" for m in meetings) or not meetings:
        _, ann = vote_announcements(scrip, frm, to)
        for a in ann:
            fn, how = download_announcement_pdf(a)
            doc = {"scrip": scrip, "news_dt": a["NEWS_DT"][:10], "subject": short(a.get("NEWSSUB"), 90),
                   "subcat": a.get("SUBCATNAME"), "pdfflag": a.get("PDFFLAG"), "attachment": a.get("ATTACHMENTNAME"),
                   "download": how if fn else how, "status": "", "n_res": 0, "n_res_ok": 0, "pages": 0}
            if fn:
                st, rr, pages, scanned = pdf_status(fn)
                doc.update(status=st, n_res=len(rr), n_res_ok=sum(r["check"] == "ok" for r in rr), pages=pages,
                           scanned=int(scanned))
                doc["_res"] = rr
                doc["_path"] = fn
            docs.append(doc)
        # meetings with no usable XBRL: take the best-parsed PDF published within 0-12 days after the meeting
        for m in meetings + ([] if meetings else [{"meeting_date": None}]):
            if m.get("xbrl") in ("ok", "superseded"):
                continue
            cands = [d for d in docs if d.get("_res") and (m["meeting_date"] is None or
                     0 <= (_dt(d["news_dt"]) - _dt(m["meeting_date"])).days <= 12)]
            if not cands:
                continue
            best = max(cands, key=lambda d: (d["n_res_ok"], d["n_res"]))
            for r in best["_res"]:
                r.update(scrip=scrip, meeting_date=m["meeting_date"] or best["news_dt"],
                         meeting_type=m.get("meeting_type") or best.get("subcat"), source="pdf",
                         doc=os.path.basename(best["_path"]))
                res.append(r)
            m["pdf_used"] = os.path.basename(best["_path"])
    return res, meetings, docs


def write_csv(rows, path, fields=FIELDS):
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        for r in rows:
            w.writerow({k: ("" if r.get(k) is None else (int(r[k]) if isinstance(r.get(k), float) and
                            k.endswith(("held", "polled", "for", "against")) else r[k])) for k in fields})


def _print(rows):
    for r in rows:
        print(f"{r.get('meeting_date')} {r.get('meeting_type') or '':<13} #{r.get('res_no'):<3} {r['category']:<22} "
              f"int={r.get('promoter_interested') or '?':<3} head={r.get('headline_against_pct')}% "
              f"np={r.get('np_against_pct')}% [{r['check']}] {r['res_text'][:70]}")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("scrip")
    s.add_argument("scrip")
    s.add_argument("--from", dest="frm", default="20170401")
    s.add_argument("--to", default="20210331")
    s.add_argument("--pdf-too", action="store_true", help="also fetch/parse announcement PDFs for every meeting")
    s.add_argument("--out")
    for name in ("parse-pdf", "parse-xbrl"):
        q = sub.add_parser(name)
        q.add_argument("file")
    a = p.parse_args()
    if a.cmd == "parse-pdf":
        st, rows, pages, scanned = pdf_status(a.file)
        print(f"status={st} pages={pages} scanned={scanned} resolutions={len(rows)}")
        _print(rows)
        return
    if a.cmd == "parse-xbrl":
        with open(a.file, encoding="utf-8", errors="replace") as f:
            meeting, rows = parse_xbrl(f.read())
        print(meeting)
        _print(rows)
        return
    rows, meetings, docs = collect(a.scrip, a.frm, a.to, pdf_too=a.pdf_too)
    for m in meetings:
        print("meeting", m)
    for d in docs:
        print("pdf", {k: v for k, v in d.items() if not k.startswith("_")})
    _print(rows)
    if a.out:
        write_csv(rows, a.out)


if __name__ == "__main__":
    main()
