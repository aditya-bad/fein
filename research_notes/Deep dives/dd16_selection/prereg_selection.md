# Live deep dive #16 — selection rules, written 2026-12-09 ~04:30 UTC (10:00 IST) BEFORE the frame was built or any candidate name/ratio was seen

(This folder is renamed to `<TICKER>_selection/` after the draw; the text above the "Frame and walk log" heading is not edited
after it was written. Its sha256 is recorded in the walk log below that heading.) Stage 4 (deep dive), step 1 of 2. Template:
BBOX_selection/prereg_selection.md (dd15), same rules with a new seed **20270106**, Information Technology (BBOX) added to the covered
sectors and BBOX to the exclusions, and 08-Dec-2026 added to the front of the bhavcopy date list. Unlocks: step 2 (the full dive) and the 16th
live card for the stage-7 scoreboard. Dive for the week of 14-Dec (L66 pace: 1 live dive per week); drawn early so the Pi can fetch documents.

Task rule (09-Dec-2026): **Antigravity is STOPPED on the Pi by the user (08-Dec), so L61 cannot apply: Claude reads; the Pi fetches** (rule 8 below). Same band/frame rules; frame = the latest
NSE bhavcopy close available from the cloud (08-Dec, then 07-Dec, 04-Dec back to 02-Dec). **No workaround of any NSE block**: only the repo's own
tools/nse_fetch.py, tools/bse_fetch.py and tools/detectors code as they are.

Seen before writing (disclosed): BBOX_selection/prereg_selection.md in full, incl. its walk log (11-sector list; IT order BBOX, SONATSOFTW,
ACCELYA, LATENTVIEW, INFOBEAN ... — IT is now excluded); the dd15 draw script. I did NOT open any selection_order.json this session. Since dd15 I
saw: Antigravity promise lists and open calls for HCLTECH, HDFCAMC, HDFCLIFE, HINDALCO, HINDUNILVR, HONASA, ICICIBANK, ICICIGI, INFY, INDOTECH;
08-Dec alerts/news names (BGLOBAL, EDUCOMP, RAJVIR, SELMC, LASA, NITINFIRE, VALECHAENG, JBFIND, FEL, KELLTONTEC, DAULAT, ECS, AIFL, UWCSL,
DPWIRES, GODREJCP, ADANIPOWER, EICHERMOT, HEXAGON, NCLIND, HINDCON, CENTURYPLY, USHAMART, GALLANTT, ...); test #22's pooled MF results
(no per-company output was printed beyond the 20-name pilot of 07-Dec). No mcaps, ratios, PEAD values or filings of any candidate were looked at
for selection. The seed-20270106 order cannot be inferred from any of these.

## Operational definitions (fixed now)
1. **Sector set (mechanical, not hand-picked).** S = sorted(set of non-empty stripped industry_map `sector` values) MINUS the
   sectors of the prior India live subjects as the map records them: Capital Goods (SUNFLAG, HARSHA), Automobile and Auto
   Components (AUTOAXLES), Healthcare (INDRAMEDCO, VIYASH), Financial Services (UTKARSHBNK), Chemicals (SHK), Fast Moving Consumer
   Goods (UTTAMSUGAR), Construction Materials (INDIACEM), "Oil, Gas & Consumable Fuels" (CHENNPETRO), Forest Materials (JKPAPER),
   Consumer Durables (SYMPHONY), Textiles (PGIL), **Information Technology (BBOX)**. Values whose map rows are all Financial Services by `macro` are also dropped. Expected: 10
   sectors. Sector choice = `random.Random(20270106).choice(S)`. If the chosen sector has < 5 eligible names after rules 2-4, add the
   next sector in S (wrapping) until >= 5; log it.
2. **Latest bhavcopy close.** Fetch NSE `products/content/sec_bhavdata_full_DDMMYYYY.csv` from nsearchives.nseindia.com with the repo's
   tools/detectors/fein_common.http_get (as_text) for 08-Dec-2026, then 07-Dec, 04-Dec, 03-Dec, 02-Dec; first file with > 500 data
   rows wins. **Frame close date = the DATE1 column** (L42), not the file name. Series EQ/BE/BZ, CLOSE_PRICE. Mcap = universe.csv
   shares x close / 1e7 (Rs cr); keep 1,000 <= mcap <= 20,000. Unpriced symbols dropped (counted). If NSE refuses the cloud for all
   five, STOP and report (no other price source for the frame; no workaround).
3. **Sector join.** Keep rows whose industry_map `sector` (stripped) equals the chosen value exactly. In-band symbols absent from the
   map are dropped (counted).
4. **Exclusions.** Any `sector` or `macro` = `Financial Services`. Prior live subjects SUNFLAG, AUTOAXLES, INDRAMEDCO, UTKARSHBNK,
   HARSHA, SHK, UTTAMSUGAR, VIYASH, INDIACEM, CHENNPETRO, JKPAPER, SYMPHONY, PGIL, **BBOX**; practice/dry-run CUMMINSIND, VMM, FEDERALBNK, FIVE;
   promise forward-test cohort 1 (JASH, KIRLOSBROS, RISHABH, ANUP, NEOGEN, GALAXYSURF, YASHO, TATVA, KRSNAA, ORCHPHARMA, SYNGENE,
   SHILPAMED) and cohort 2 (SUPRAJIT, GREENLAM, LANDMARK, SFL, RATEGAIN, INTELLECT); promise-pilot ledger names KPIL, SKIPPER, KEC,
   UNIPARTS, SANSERA, SONACOMS, HAPPYFORGE, ENDURANCE, PERSISTENT, COFORGE, MPHASIS, KPITTECH; GULFPETRO, REPRO (c2 exclusion list).
5. **Draw.** Eligible list (all sectors added under rule 1 or rule 7, pooled) sorted alphabetically by symbol; order = copy; a FRESH
   `random.Random(20270106).shuffle(order)` (separate instance from rule 1). Walk in that order.
6. **Skip checks per walked name; any failure = skip (logged with reason). Checks may be run cheapest-first; since any failure is a
   skip, the order of checks does not change the subject:**
   a. **scoreability:** listed entity not scheduled to cease to exist before 2027-11-30 (no sanctioned/pending scheme that dissolves
      it, no open offer + delisting, no NCLT/IBC admission; a scheme where it survives as transferee is not a skip). Check = NSE
      announcements API (24 months) via tools/nse_fetch.py, else BSE announcements (tools/bse_fetch.py / api.bseindia.com); plus a
      Q2 FY27 result in eps_history.csv or an NSE/BSE filing. Also: >= 1 annual report and >= 2 earnings-call transcripts (not AGM
      transcripts) listed on NSE (tools/nse_fetch.py annual_reports / transcripts).
      **NSE-unreachable fallback (fixed in dd13, kept):** if tools/nse_fetch.py gets 403/HTML for a name after its own retries, count
      earnings-call transcripts from (i) BSE announcements (all available history) and (ii) the company website's investor section.
      Documents **pass** if either source shows >= 2 earnings-call transcripts and >= 1 AR. Documents **fail (skip)** only if BOTH
      sources were reachable and BOTH show < 2 (two independent zeros; a BSE zero alone never skips). If the website is unreachable
      or has no investor document list, the check is **"unverified"**: the name is NOT skipped on documents (it can still be skipped
      on b-e), and the unverified status is carried into the dive as a deviation.
   b. **governance / fraud flags (v3 hard):** forensic audit; SEBI/ED/SFIO action naming the company/promoters for fraud in the last
      5 years or still unresolved and post-dating the current promoter; search & seizure with unexplained outcome; rating default or
      INC in the last 2 years; qualified/adverse opinion or mid-term statutory-auditor resignation in the last 2 FYs. Check =
      announcements subjects/text (NSE or BSE) + memdb; anything not visible from the cloud is "to confirm in the dive" (does not stop
      the walk; if the dive finds a hard failure before any call is dated, the next name in the order is taken and the switch logged).
   c. **pledge:** promoter pledge <= 50% of promoter holding (NSE pledge API; if NSE unreachable: BSE shareholding pattern
      (encumbrance / pledged columns) for the latest quarter; if neither: "unverified", same rule as b).
   d. **PEAD avoid window:** latest SUE quintile 1-2 (live_tracker.sue_for on eps_history.csv + sue_cutpoints.json, files in
      research_notes/Backtests/india_pead_live/) with the event within 63 trading days before the frame close. No EPS history -> skip
      ("unchecked").
   e. **solvency:** tools/detectors/solvency_screen.py India grade not red (if screener.in is blocked: "unverified", same rule as b).
   The first name passing a-e (with any "unverified"/"to confirm" items listed) is the subject. Names after it are not checked.
   If the subject is the merged entity of a > 50%-of-revenue scheme in the last 2 years, it is NOT skipped; own history/PEAD are
   marked "not comparable" in the dive (L53).
7. **EXHAUSTION rule (L64).** If every name in the order is skipped, add the next sector in S after the last sector used (wrapping;
   skipping sectors already used), build its eligible list under rules 2-4, shuffle it with a fresh `random.Random(20270106)`, and walk
   it the same way, appended after the walked names. Repeat until a subject is found or all sectors in S are used; if all are used,
   stop and report (no hand pick).
8. **Claude reads; the Pi fetches (agy stopped by the user, 08-Dec):** as soon as the subject is known, a mailbox task asks the Pi to
   download, with the repo's tools/nse_fetch.py only (no workaround of any block), the subject's latest 2 annual reports and last 8
   earnings-call transcripts, convert each to text (pdftotext -layout), and commit the text files plus a docs_list.txt (URL, date, pages)
   to `research_notes/Deep dives/<SYM>_docs/`. No Antigravity job is queued, so there is **no blind second opinion** for dd16 (logged as a
   deviation from L61). The draw and the rule-6 checks are done by Claude now. Starting price for every dated call = the latest available
   close on the day the calls are written (two sources). Card v1.5 is run as coded (frozen), without --with-worksheet. L72/L74:
   contested approvals are a reading-habit note, not a score. Test #22 (L76): MF selling is NOT a signal; do not weight it.

## Frame and walk log
