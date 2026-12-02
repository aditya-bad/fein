#!/usr/bin/env python3
"""Stage 2: split transcript text into speaker turns.

    python3 -I turns.py SYMBOL [--cache DIR] [--roster "Name A,Name B"]   # all calls in manifest
    python3 -I turns.py --txt file.txt [--print]                          # one file, ad hoc

Output per call: <cache>/<SYMBOL>/turns/<call_date>.json
    {"symbol","call_date","quarter","source_url","roster":[{name,role}],
     "turns":[{"i","label","speaker","role","section","text","question_i","analyst_firm","role_basis"}],
     "label_report":{label: {"role","n","basis"}}}

role    = management | analyst | moderator | host
section = opening (management before the first question = volunteered)
          qa      (answers to analysts = prompted)
          closing (management after the moderator asks for closing remarks = volunteered)

Unreliable labels (pilot lesson): pdftotext labels come as "Paramjit Soni", "Parmjit Soni",
"Paramjit Sonis", "Management", "Aditya Dujari :" etc.  Roles are decided in this order:
  1. the cover-page MANAGEMENT roster, unioned over every call of the company (+ --roster,
     + rosters.json next to this script), fuzzy-matched (difflib) on full name / surname;
  2. generic labels ("Management", "Company", "Speaker") -> management;
  3. names the moderator announces ("next question is from the line of X from Y") -> analyst;
  4. anything else: content vote (questions vs "we/our" answers); a near-tie (|vote| <= 1) goes to management
     if the speaker mostly answers questions and to analyst if they mostly ask.
L67 (Dec-2026): rosters are also read from 'Mr Name, Title.' intro sentences and name-only intro lists
('We have with us today Mr A, Mr B and Ms C'); a full name on the roster is never an analyst (even if a similar
name was announced); roster names with an Investor-Relations title, the speaker who opens the call before
management, and speakers whose turns mostly route questions are 'host' (not analyst, not a promise source).
`role_basis` records which rule fired so a reviewer can audit it.
Boilerplate removed: cover letter, page headers/footers (repeated lines, "Page n of m"),
safe-harbour / forward-looking-statement disclaimers, operator housekeeping.
"""
import argparse
import difflib
import json
import os
import re
import sys
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C  # noqa: E402

LABEL_RX = re.compile(r"^\s{0,8}([A-Z][A-Za-z\.\'’\-]*(?:\s+[A-Z][A-Za-z\.\'’\-]*){0,4})\s*:\s?(.*)$")
NOT_LABELS = {"tel", "subject", "scrip code", "regd. office", "corporate office", "date", "dn", "encl",
              "cin", "dated", "email", "e-mail", "website", "phone", "fax", "symbol", "note", "registered office",
              "management", "moderator", "isin", "web", "mobile", "ph", "for", "nse", "bse", "address",
              "regd office", "kind attn", "attn", "ref", "url", "q", "a", "and", "the", "also", "so", "but",
              "sub", "memb. no", "membership no", "place", "time", "venue", "to", "from", "re", "yours faithfully"}
GENERIC_MGMT = {"management", "company", "speaker", "company speaker", "company management",
                "unidentified company speaker", "unknown speaker"}
HONORIFIC = re.compile(r"^(mr|ms|mrs|dr|shri|smt|prof|ca)\.?\s+", re.I)
SAFE_HARBOUR = re.compile(
    r"forward[\s-]+looking|safe[\s-]+harbou?r|risks? and uncertaint|actual results (may|might|could) differ|"
    r"undertake no obligation|does not undertake|not (be )?construed|disclaimer|"
    r"listen[\s-]+only mode|press(ing)? star then|touch[\s-]?tone|conference is being recorded|"
    r"signal an operator", re.I)
ANNOUNCE_RX = re.compile(
    r"(?:question|questions|follow[\s-]up)\s+(?:is\s+|comes\s+)?(?:from|on)\s+(?:the\s+line\s+of\s+)?"
    r"(?:Mr\.?|Ms\.?|Mrs\.?|Dr\.?)?\s*([A-Z][A-Za-z\.\'’]+(?:\s+[A-Z][A-Za-z\.\'’]+){0,3})"
    r"(?:\s+(?:from|of|with)\s+([A-Z][A-Za-z&\.\'’ ]{1,60}?))?(?:[\.,]|\s+(?:Please|please|Go|go)\b|$)")
CLOSING_RX = re.compile(r"closing (comments|remarks|statement|thoughts)|concluding (comments|remarks)|"
                        r"last question|hand the (conference|call|floor) (back|over) to the management for", re.I)
HANDOVER_RX = re.compile(r"(hand|handing|turn) (the )?(call|conference|floor|it) over|over to you", re.I)
FIRST_Q_RX = re.compile(r"(first|next) question|question[\s-]and[\s-]answer session|begin the q", re.I)

HERE = os.path.dirname(os.path.abspath(__file__))


def norm_name(s):
    s = HONORIFIC.sub("", s.strip().strip(".:").strip())
    s = re.sub(r"\s+", " ", s)
    return s.title()


TITLE_WORDS = (r"Chairman|Chairperson|Chair|Director|Chief|CEO|CFO|COO|CTO|CRO|CMD|MD|ED|President|Officer|Head|"
               r"Founder|Promoter|Secretary|Treasurer|Investor Relations|IR|Vice|VP|SVP|EVP|Partner|Manager|"
               r"Controller|Executive|General Counsel|Business|Strategy")
TITLE_RX = re.compile(r"\b(?:" + TITLE_WORDS + r")\b")
IR_RX = re.compile(r"investor relation|\bIR\b|investor & public relations", re.I)
HON = r"(?:Mr|Ms|Mrs|Dr|Shri|Smt|Prof)\.?"
NAME_TOK = r"[A-Z][A-Za-z\.\'’\-]*"
# 'Mr Arun Jain, Chairman and Managing Director.' / 'Mr. Tanmaya Das, our CFO' / 'Mr. Rahul Gautam (Executive Chairman)'
INTRO_RX = re.compile(r"\b" + HON + r"\s+(" + NAME_TOK + r"(?:\s+" + NAME_TOK + r"){0,3}?)\s*(?:,|\(|\s[–—]|\s-{1,2})\s*"
                      r"(?:who is\s+|is\s+)?(?:our\s+|the\s+)?([^.;()\n]{2,120}?)(?=\)|\.\s|\.$|;|,?\s+and\s+(?:" + HON +
                      r"|$)|,?\s*" + HON + r"\s|\n|$)")
MGMT_LIST_RX = re.compile(r"(?:we have with us(?: today)?|joining (?:me|us)(?: on (?:the|this) call| today)?(?: are| is)?|"
                          r"from the management(?: side)?,?(?: we have)?|representing the (?:company|management),?(?: we have)?)"
                          r"\s*[:,]?\s*(?:,\s*)?(?=" + HON + r"\s)", re.I)
HEADER_RX = re.compile(r"^\s*(?:MANAGEMENT|COMPANY PARTICIPANTS|COMPANY REPRESENTATIVES?|PARTICIPANTS?|SPEAKERS?|"
                       r"PANELISTS?|ON THE CALL)\s*:?(.*?)(?=^\s*(?:MODERATORS?|ANALYSTS?|HOSTS?|OPERATOR)\s*:|\n\s*\n\s*\n|\Z)",
                       re.S | re.M | re.I)


def _clean_role(role, title=True):
    role = re.sub(r"\s+", " ", role).strip(" ,.;:–—-")
    # drop a trailing company name ('... – Sheela Foam Limited')
    role = re.split(r"\s+[–—]\s+|\s+-{1,2}\s+", role)[0] if re.search(r"limited|ltd|inc\b", role, re.I) else role
    return role.title()[:80] if title and role.isupper() else role[:80]


NAME_STOP = {"yes", "no", "okay", "ok", "so", "thank", "thanks", "sir", "madam", "the", "and", "we", "our"}


def _ok_name(name):
    w = name.split()
    return 1 <= len(w) <= 5 and len(name) < 45 and not re.search(r"\d", name) \
        and not TITLE_RX.search(name.upper() if name.isupper() else name) and name.lower() not in NOT_LABELS \
        and not any(t.lower().strip(".") in NAME_STOP for t in w)


def _header_entries(block):
    """Entries of a roster block; one entry per honorific, or one per line when there are no honorifics.
    Handles wrapped titles, 'Name – Title', 'Name -- Title', 'Name, Title.'"""
    out = []
    flat = re.sub(r"\s+", " ", block)
    if re.search(r"\b(?:MR|MS|MRS|DR|SHRI|SMT|PROF)\.?\s", flat, re.I):
        pieces = re.split(r"\b(?:MR|MS|MRS|DR|SHRI|SMT|PROF)\.?\s+", flat, flags=re.I)[1:]
    else:
        pieces = [ln.strip() for ln in block.split("\n") if re.search(r"[–—,]|\s-{1,2}\s", ln)]
    for piece in pieces:
        piece = piece.strip(" ,;.")
        if not piece:
            continue
        parts = re.split(r"\s*[–—]\s*|\s+-{1,2}\s+|,\s+|\s*\(\s*", piece, maxsplit=1)
        name = norm_name(parts[0])
        role = _clean_role(parts[1].rstrip(")")) if len(parts) > 1 else ""
        if _ok_name(name):
            out.append({"name": name, "role": role})
    return out


def parse_roster(text):
    """Management names from (a) a cover-page block headed MANAGEMENT / PARTICIPANTS / SPEAKERS ... (until
    MODERATOR / ANALYST / a big gap), and (b) intro sentences in the opening ('We have with us today, Mr Arun Jain,
    Chairman and Managing Director.' / 'Joining me are Mr. Tanmaya Das, our CFO'). An intro entry needs a title word
    (Chairman, CFO, Head, ...) so a host broker introduced as 'Mr X from Y' is not taken."""
    head = text[:20000]
    out = []
    for m in HEADER_RX.finditer(head):
        body = m.group(1)
        # skip speaker turns that merely start with the word ('Management: Thank you ...')
        if not re.search(r"\b(?:MR|MS|MRS|DR)\.?\s|[–—]|\s-{1,2}\s", body[:300], re.I):
            continue
        out += _header_entries(body[:3000])
    # intro sentences: opening part of the call only (before the Q&A starts)
    q = FIRST_Q_RX.search(text, 2000)
    zone = re.sub(r"[ \t]*\n[ \t]*", " ", text[:min(q.start() if q else 30000, 30000)])
    for m in INTRO_RX.finditer(zone):
        name, role = norm_name(m.group(1)), _clean_role(m.group(2), title=False)
        before = zone[max(0, m.start() - 25):m.start()]
        if re.search(r"\bto\s*$|\bfrom\s*$", before):   # 'hand over to Mr X' = host / broker, not a roster entry
            continue
        if not TITLE_RX.search(role) or re.search(r"\b(from|of)\s+[A-Z][a-z]+\s+(Securities|Capital|Research|"
                                                 r"Broking|Financial|Investments?|Global|Equities)\b", role):
            continue
        if _ok_name(name):
            out.append({"name": name, "role": role})
    # name-only lists: 'We have with us today Mr Arun Jain, Mr Manish Maakan, ... and Ms Vasudha Subramaniam.'
    for m in MGMT_LIST_RX.finditer(zone):
        seg = re.split(r"(?<!\bMr)(?<!\bMs)(?<!\bDr)(?<!\bMrs)\.\s", zone[m.end():m.end() + 500])[0]
        for n in re.finditer(r"\b" + HON + r"\s+(" + NAME_TOK + r"(?:\s+" + NAME_TOK + r"){0,3})", seg):
            after = seg[n.end():n.end() + 30]
            name = norm_name(re.sub(r"\s+(?:And|Who|Will|Our|The)$", "", n.group(1)))
            if re.match(r"\s*(?:from|of)\s", after):   # 'Mr X from Y Securities' = broker
                continue
            if _ok_name(name):
                out.append({"name": name, "role": "(intro list)"})
    seen, uniq = set(), []
    for r in out:
        if r["name"] not in seen:
            seen.add(r["name"])
            uniq.append(r)
    return uniq


def extra_roster(symbol):
    path = os.path.join(HERE, "rosters.json")
    d = C.load_json(path, {}) or {}
    return [{"name": n, "role": "(rosters.json)"} for n in d.get((symbol or "").upper(), [])]


def name_match(label, names):
    """Fuzzy match a speaker label to a list of full names. Returns (name, score) or (None, 0)."""
    lab = norm_name(re.sub(r"[’']s?$", "", label)).lower()
    lt = lab.split()
    best, bs = None, 0.0
    for n in names:
        nl = n.lower()
        nt = nl.split()
        r = difflib.SequenceMatcher(None, lab, nl).ratio()
        if len(lt) == 1:  # single-token label: equal (fuzzy) to a first or last name
            r = max(r, max(difflib.SequenceMatcher(None, lt[0], t).ratio() for t in nt) - 0.05)
        elif len(nt) >= 2:
            # surname + first name similar (handles 'Parmjit Soni', 'Paramjit Sonis', dropped middle name)
            sur = difflib.SequenceMatcher(None, lt[-1], nt[-1]).ratio()
            first = difflib.SequenceMatcher(None, lt[0], nt[0]).ratio()
            if len(lt[0]) <= 2 and lt[0][:1] == nt[0][:1]:   # initial: 'A. Jain'
                first = 0.8
            if sur >= 0.8 and first >= 0.7:
                r = max(r, (sur + first) / 2)
            else:   # two full names need both first name and surname to agree ('Rahul Jain' is not 'Arun Jain')
                r = min(r, 0.79)
        if r > bs:
            best, bs = n, r
    return (best, bs) if bs >= 0.8 else (None, bs)


def canonical(name, names):
    """'Paramjit Soni' -> 'Paramjit Singh Soni' when both are in the roster."""
    t = name.lower().split()
    longer = [n for n in names if len(n.split()) > len(t) and n.lower().split()[0] == t[0]
              and n.lower().split()[-1] == t[-1]]
    return max(longer, key=len) if longer else name


def clean_lines(text):
    lines = text.replace("\f", "\n").split("\n")
    stripped = [ln.strip() for ln in lines]
    cnt = Counter(s for s in stripped if s)
    out = []
    for ln, s in zip(lines, stripped):
        if not s:
            out.append("")
            continue
        if re.fullmatch(r"(Page\s*)?\d+\s*(of\s*\d+)?|Page \d+", s, re.I):
            continue
        # repeated short header/footer lines (company name, call date, logo garbage)
        if cnt[s] >= 3 and len(s.split()) <= 9 and not LABEL_RX.match(ln):
            continue
        if len(s) <= 3 and not re.search(r"[a-z]{2}", s):
            continue
        out.append(ln)
    return out


def join_text(parts):
    t = ""
    for p in parts:
        p = p.strip()
        if not p:
            if t and not t.endswith("\n"):
                t += "\n"
            continue
        if t.endswith("-") and p[:1].islower():
            t = t[:-1] + p
        elif not t or t.endswith("\n"):
            t += p
        else:
            t += " " + p
    t = re.sub(r"[ \t]+", " ", t)
    return t.strip()


def strip_safe_harbour(t):
    sents = re.split(r"(?<=[\.\?!])\s+(?=[A-Z“\"])", t)
    keep = [s for s in sents if not SAFE_HARBOUR.search(s)]
    return " ".join(keep).strip(), len(sents) - len(keep)


def raw_turns(text):
    lines = clean_lines(text)
    # body starts at the first 'Moderator:' (or first label after the roster block)
    start = next((i for i, ln in enumerate(lines) if re.match(r"^\s{0,8}Moderator\s*:", ln)), None)
    if start is None:
        start = next((i for i, ln in enumerate(lines) if re.match(r"^\s{0,8}Operator\s*:", ln)), None)
    if start is None:   # no moderator label: skip the stock-exchange cover letter (its 'Sub:' / 'Memb. No.:' lines)
        ends = [i for i, ln in enumerate(lines[:120]) if re.match(
            r"^\s*(Encl\b|Yours (faithfully|truly|sincerely)|Company Secretary|Memb(ership)?\.? No|"
            r"Digitally signed|Date:\s*\d{4}\.\d\d)", ln, re.I)]
        start = ends[-1] + 1 if ends else 0
    turns, cur, buf = [], None, []
    for ln in lines[start:]:
        m = LABEL_RX.match(ln)
        ok = False
        if m:
            lab = m.group(1).strip()
            low = lab.lower().rstrip(".")
            words = lab.split()
            ok = (low not in NOT_LABELS or low in ("management", "moderator")) and len(lab) <= 40 \
                and not re.search(r"\S\s{2,}\S", lab) \
                and len(words) <= 5 and not lab.isupper() or low in ("moderator", "management")
            # a real label starts the line near column 0 and is followed by wide spacing or text
            if ok and len(ln) - len(ln.lstrip()) > 4:
                ok = False
        if ok:
            if cur is not None:
                turns.append((cur, join_text(buf)))
            cur, buf = m.group(1).strip(), [m.group(2)]
        else:
            buf.append(ln)
    if cur is not None:
        turns.append((cur, join_text(buf)))
    return [(lab, txt) for lab, txt in turns if txt]


def qness(t):
    """>0 looks like a question, <0 looks like an answer."""
    tl = t.lower()
    q = t.count("?") * 2 + len(re.findall(r"\b(my (first |next |last |second )?question|could you|can you|"
                                         r"would you|just wanted to|wanted to understand|what is the|how do you|"
                                         r"congratulations|thank you for the opportunity)\b", tl))
    a = len(re.findall(r"\b(we|our|us)\b", tl)) / 4 + len(re.findall(r"\b(yes|no|so,? basically|see,)\b", tl[:60]))
    return q - a


def _vote(rt, lab, role_of=None):
    """Content vote for one label: (avg qness, answers, asks). answers = turns that follow another speaker's
    question-like turn; asks = turns that are question-like and followed by another speaker's answer-like turn,
    or that come right after a moderator/host hand-off."""
    votes, answers, asks = [], 0, 0
    for k, (l2, t) in enumerate(rt):
        if l2 != lab:
            continue
        qv = qness(t)
        votes.append(qv)
        prev = rt[k - 1] if k else None
        nxt = rt[k + 1] if k + 1 < len(rt) else None
        prev_role = (role_of or {}).get(prev[0]) if prev else None
        if prev and prev[0] != lab and prev_role not in ("moderator", "host") and qness(prev[1]) > 0:
            answers += 1
        elif prev and prev_role in ("moderator", "host") and qv > 0:
            asks += 1
        elif qv > 0 and nxt and nxt[0] != lab and qness(nxt[1]) < 0:
            asks += 1
    return sum(votes) / len(votes), answers, asks


HOST_OPEN_RX = re.compile(r"\bwelcome\b|we have with us|ladies and gentlemen|on behalf of|listen[\s-]+only|"
                          r"good (morning|afternoon|evening|day)[^.]{0,40}(everyone|all)", re.I)
OPERATOR_RX = re.compile(r"ladies and gentlemen|listen[\s-]+only|conference (call )?(is being )?recorded|"
                         r"press(ing)? (star|\*)|touch[\s-]?tone|I am .{0,30} your (moderator|operator)", re.I)


ROUTER_RX = re.compile(r"next question|(?:next|now),? we have|we have (?:a )?(?:follow[\s-]up|question) from|"
                       r"please (?:unmute|go ahead|ask)|you can (?:ask|go ahead|proceed|start)|over to you|"
                       r"raise[\s-]hand|that concludes", re.I)


def split_turns(text, roster_names, symbol=None, roster=None):
    """roster_names: management names (str). roster: optional [{name, role}] (titles let an IR head be tagged host).
    Rules (L67): a label that matches the management roster is management even if the moderator announced a
    similar name; an IR head / call host / moderator is 'host' or 'moderator', never analyst; a tied content vote
    goes to management if the speaker mostly answers questions and to analyst if they mostly ask."""
    roster_names = [r["name"] if isinstance(r, dict) else r for r in roster_names]
    ir_names = {r["name"] for r in (roster or []) if isinstance(r, dict) and IR_RX.search(r.get("role") or "")}
    rt = raw_turns(text)
    labels = Counter(lab for lab, _ in rt)
    announced = {}  # analyst name -> firm
    for lab, t in rt:
        if lab.lower().startswith("moderator") or lab.lower() == "operator":
            for m in ANNOUNCE_RX.finditer(t):
                announced[norm_name(m.group(1))] = (m.group(2) or "").strip()
    # roles per label
    role_of, basis_of, speaker_of = {}, {}, {}
    for lab in labels:
        low = norm_name(lab).lower()
        if low in ("moderator", "operator"):
            role_of[lab], basis_of[lab], speaker_of[lab] = "moderator", "label", "Moderator"
            continue
        if low in GENERIC_MGMT:
            role_of[lab], basis_of[lab], speaker_of[lab] = "management", "generic-label", "Management (unnamed)"
            continue
        n, sc = name_match(lab, roster_names)
        n = canonical(n, roster_names) if n else n
        an, asc = name_match(lab, list(announced))
        multi = len(norm_name(lab).split()) >= 2
        if n and n in ir_names:
            role_of[lab], basis_of[lab], speaker_of[lab] = "host", f"roster-IR~{sc:.2f}", n
        elif n and (multi or not an or sc >= asc):
            # a full name on the management roster is never an analyst, even if a similar name was announced
            role_of[lab], basis_of[lab], speaker_of[lab] = "management", f"roster~{sc:.2f}" + (
                f"(announced~{asc:.2f})" if an else ""), n
        elif an:
            role_of[lab], basis_of[lab], speaker_of[lab] = "analyst", f"announced~{asc:.2f}", an
        else:
            role_of[lab], basis_of[lab], speaker_of[lab] = None, None, norm_name(lab)
    # host broker analyst: introduced by moderator before management speaks ("hand over to Mr. X from ...")
    first_mod = next((t for lab, t in rt if role_of.get(lab) == "moderator"), "")
    for lab in labels:
        if role_of[lab] is None:
            last = norm_name(lab).split()[-1]
            if re.search(r"\b" + re.escape(last) + r"\b", first_mod, re.I) and HANDOVER_RX.search(first_mod):
                role_of[lab], basis_of[lab] = "host", "introduced-by-moderator"
    # unnamed operator / call host: the first speaker of the body, before any management turn, who opens the call
    # ('Ladies and gentlemen ... listen-only mode' = moderator; 'Greetings and welcome ... we have with us' = host)
    for k, (lab, t) in enumerate(rt):
        if role_of[lab] == "management" and len(t) >= 200:   # short 'management' bits = cover-letter signature
            break
        if role_of[lab] is None and HOST_OPEN_RX.search(t[:1500]):
            if all(len(t0) < 200 for _, t0 in rt[:k]):
                if OPERATOR_RX.search(t[:1500]) and not re.search(r"we have with us|on behalf of", t[:1500], re.I):
                    role_of[lab], basis_of[lab] = "moderator", "opens-call(operator)"
                else:
                    role_of[lab], basis_of[lab] = "host", "opens-call(host)"
                # the moderator may hand over to a host broker next
                if role_of[lab] == "moderator":
                    for lab2 in labels:
                        if role_of[lab2] is None and HANDOVER_RX.search(t) and re.search(
                                r"\b" + re.escape(norm_name(lab2).split()[-1]) + r"\b", t, re.I):
                            role_of[lab2], basis_of[lab2] = "host", "introduced-by-moderator"
            break
    # question router: a speaker whose turns mostly call the next questioner ('Next, we have Mr X. Please unmute')
    for lab in labels:
        if role_of[lab] is None and labels[lab] >= 3:
            ts = [t for l2, t in rt if l2 == lab]
            if sum(bool(ROUTER_RX.search(t)) for t in ts) >= 0.5 * len(ts):
                role_of[lab], basis_of[lab] = "host", "routes-questions"
    # aliases: a one-word label that is the first/last name of a host/moderator label takes its role ('Praveen')
    for lab in labels:
        if role_of[lab] is None and len(norm_name(lab).split()) == 1:
            tok = norm_name(lab).lower()
            for l2 in labels:
                if role_of[l2] in ("host", "moderator") and l2 != lab and tok in norm_name(l2).lower().split():
                    role_of[lab], basis_of[lab], speaker_of[lab] = role_of[l2], f"alias-of({l2})", speaker_of[l2]
                    break
    # content vote for the rest; a near-tie is decided by position (answers a question -> management)
    for lab in labels:
        if role_of[lab] is None:
            avg, answers, asks = _vote(rt, lab, role_of)
            if abs(avg) <= 1.0 and answers != asks:
                role_of[lab] = "management" if answers > asks else "analyst"
                basis_of[lab] = f"content-vote({avg:+.1f},tie:answers{answers}/asks{asks})"
            elif abs(avg) <= 1.0:
                role_of[lab] = "management" if labels[lab] >= 8 else ("analyst" if avg > 0 else "management")
                basis_of[lab] = f"content-vote({avg:+.1f},tie)"
            else:
                role_of[lab] = "analyst" if avg > 0 else "management"
                basis_of[lab] = f"content-vote({avg:+.1f})"
    # build turns with sections
    out, section, seen_q, last_q = [], "opening", False, None
    for i, (lab, t) in enumerate(rt):
        role = role_of[lab]
        if role == "moderator":
            if FIRST_Q_RX.search(t):
                seen_q = True
                section = "qa"
            if seen_q and CLOSING_RX.search(t) and re.search(r"closing|concluding|hand", t, re.I):
                section = "closing"
        if role == "analyst" and section == "opening" and i > 2:
            # an analyst speaking before the moderator announced Q&A
            section, seen_q = "qa", True
        clean, n_sh = strip_safe_harbour(t)
        if not clean:
            continue
        # an unlabelled answer inside an analyst label (label lost): long, we/our heavy, no '?'
        rb = basis_of[lab]
        if role in ("analyst", "management") and not rb.startswith("roster") and section == "opening" and not any(
                o["role"] == "management" for o in out) and re.search(
                r"on behalf of|I welcome|we have with us|hand (it |the call )?over to the management", clean, re.I):
            role, rb = "host", rb + "+override(host-intro)"
        elif role == "analyst" and section == "qa" and qness(clean) < -6 and len(clean) > 600 and "?" not in clean:
            role, rb = "management", rb + "+override(answer-like)"
        rec = {"i": len(out), "label": lab, "speaker": speaker_of[lab], "role": role, "section": section,
               "text": clean, "role_basis": rb}
        if n_sh:
            rec["safe_harbour_sentences_removed"] = n_sh
        if role == "analyst":
            last_q = rec["i"]
            rec["analyst_firm"] = announced.get(speaker_of[lab], "")
        elif role == "management" and section == "qa":
            rec["question_i"] = last_q
        out.append(rec)
    report = {lab: {"role": role_of[lab], "speaker": speaker_of[lab], "n": labels[lab], "basis": basis_of[lab]}
              for lab in labels}
    return out, report


def process_symbol(symbol, root, extra=None):
    sdir = C.sym_dir(root, symbol)
    man = C.load_json(os.path.join(sdir, "manifest.json"), [])
    if not man:
        raise SystemExit("no manifest; run fetch.py first")
    skipped = [m for m in man if m.get("skip")]
    for m in skipped:   # v1.1: cover letters / scanned PDFs produced junk turns ("Re", "Sub") in v1
        print(f"skip {m['quarter']} {m['file']}: " + ("cover letter only" if m.get("cover_letter_only") else "scanned/too short"))
    man = [m for m in man if not m.get("skip")]
    # one call per quarter: prefer a local (website) copy over anything else
    byq = {}
    for m in man:
        if m["quarter"] not in byq or m.get("source") == "local":
            byq[m["quarter"]] = m
    man = sorted(byq.values(), key=lambda m: m["call_date"])
    texts = {m["file"]: open(m["txt"], errors="replace").read() for m in man}
    roster = []
    for m in man:
        for r in parse_roster(texts[m["file"]]):
            if r["name"] not in [x["name"] for x in roster]:
                roster.append(r)
    roster += extra_roster(symbol)
    roster += [{"name": norm_name(n), "role": "(--roster)"} for n in (extra or []) if n.strip()]
    names = [r["name"] for r in roster]
    tdir = C.sym_dir(root, symbol, "turns")
    for m in man:
        turns, rep = split_turns(texts[m["file"]], names, symbol, roster=roster)
        call_roster = parse_roster(texts[m["file"]])
        doc = {"symbol": symbol, "call_date": m["call_date"], "quarter": m["quarter"], "source_url": m["url"],
               "roster": call_roster, "company_roster": roster, "turns": turns, "label_report": rep}
        C.save_json(os.path.join(tdir, m["call_date"] + ".json"), doc)
        roles = Counter(t["role"] for t in turns)
        secs = Counter(t["section"] for t in turns if t["role"] == "management")
        inferred = [f"{lab}->{v['role']}({v['basis']})" for lab, v in rep.items()
                    if v["basis"] and not v["basis"].startswith(("roster", "announced", "label"))]
        print(f"{m['quarter']} {m['call_date']}: {len(turns)} turns {dict(roles)} mgmt-sections {dict(secs)}"
              + (f"\n    inferred: {', '.join(inferred)}" if inferred else ""))
    print("roster:", "; ".join(names))


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("symbol", nargs="?")
    p.add_argument("--cache")
    p.add_argument("--txt")
    p.add_argument("--roster", help="comma-separated extra management names")
    p.add_argument("--print", action="store_true")
    a = p.parse_args(argv)
    extra = (a.roster or "").split(",") if a.roster else []
    if a.txt:
        text = open(a.txt, errors="replace").read()
        ros = parse_roster(text)
        names = [r["name"] for r in ros] + [norm_name(n) for n in extra]
        turns, rep = split_turns(text, names, roster=ros)
        if a.print:
            for t in turns:
                tag = {"management": "**", "analyst": "Q ", "moderator": "[M]", "host": "[H]"}[t["role"]]
                print(f"{tag} {t['speaker']} ({t['section']}): {t['text'][:300 if t['role'] != 'management' else 4000]}\n")
        else:
            print(json.dumps({"roster": names, "label_report": rep, "turns": turns}, ensure_ascii=False, indent=1))
        return
    if not a.symbol:
        p.error("SYMBOL or --txt required")
    process_symbol(a.symbol.upper(), C.cache_root(a.cache), extra)


if __name__ == "__main__":
    main()
