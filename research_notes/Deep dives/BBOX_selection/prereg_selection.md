# Live deep dive #15 — selection rules, written 2026-12-07 ~19:05 UTC (08-Dec 00:35 IST) BEFORE the frame was built or any candidate name/ratio was seen

(This folder is renamed to `<TICKER>_selection/` after the draw; the text above the "Frame and walk log" heading is not edited
after it was written. Its sha256 is recorded in the walk log below that heading.) Stage 4 (deep dive), step 1 of 2. Template:
PGIL_selection/prereg_selection.md (dd14), same rules with a new seed **20261230**, Textiles (PGIL) added to the covered sectors and
PGIL to the exclusions, and 07-Dec-2026 added to the front of the bhavcopy date list. Unlocks: step 2 (the full dive) and the 15th live
card for the stage-7 scoreboard. First dive of the week of 07-Dec (L66 pace: 1 live dive per week).

Task rule (07-Dec-2026): **the Pi is up, so L61 is restored: agy reads first** (rule 8 below). Same band/frame rules; frame = the latest
NSE bhavcopy close available from the cloud (07-Dec, then 04-Dec back to 01-Dec). **No workaround of any NSE block**: only the repo's own
tools/nse_fetch.py, tools/bse_fetch.py and tools/detectors code as they are.

Seen before writing (disclosed): PGIL_selection/prereg_selection.md in full, incl. its walk log (Textiles order PGIL, LUXIND, SPAL, KKCL,
FAZE3Q, SPORTKING, GHCLTEXTIL, SBC … — Textiles is now excluded) and its 12-sector list; the dd14 draw script. I did NOT open any
selection_order.json this session, so no seed-20261223 rule-7 queue of the other sectors. Today's alerts/news named some listed companies
(e.g. RAPPID, MTNL, JUBLFOOD, ARIS, DHRUV, AZAD, IIFLCAPS, SPICEJET, VGL); no mcaps, ratios, PEAD values or filings of any candidate were
looked at for selection. The seed-20261230 order cannot be inferred from any of these.

## Operational definitions (fixed now)
1. **Sector set (mechanical, not hand-picked).** S = sorted(set of non-empty stripped industry_map `sector` values) MINUS the
   sectors of the prior India live subjects as the map records them: Capital Goods (SUNFLAG, HARSHA), Automobile and Auto
   Components (AUTOAXLES), Healthcare (INDRAMEDCO, VIYASH), Financial Services (UTKARSHBNK), Chemicals (SHK), Fast Moving Consumer
   Goods (UTTAMSUGAR), Construction Materials (INDIACEM), "Oil, Gas & Consumable Fuels" (CHENNPETRO), Forest Materials (JKPAPER),
   Consumer Durables (SYMPHONY), **Textiles (PGIL)**. Values whose map rows are all Financial Services by `macro` are also dropped. Expected: 11
   sectors. Sector choice = `random.Random(20261230).choice(S)`. If the chosen sector has < 5 eligible names after rules 2-4, add the
   next sector in S (wrapping) until >= 5; log it.
2. **Latest bhavcopy close.** Fetch NSE `products/content/sec_bhavdata_full_DDMMYYYY.csv` from nsearchives.nseindia.com with the repo's
   tools/detectors/fein_common.http_get (as_text) for 07-Dec-2026, then 04-Dec, 03-Dec, 02-Dec, 01-Dec; first file with > 500 data
   rows wins. **Frame close date = the DATE1 column** (L42), not the file name. Series EQ/BE/BZ, CLOSE_PRICE. Mcap = universe.csv
   shares x close / 1e7 (Rs cr); keep 1,000 <= mcap <= 20,000. Unpriced symbols dropped (counted). If NSE refuses the cloud for all
   five, STOP and report (no other price source for the frame; no workaround).
3. **Sector join.** Keep rows whose industry_map `sector` (stripped) equals the chosen value exactly. In-band symbols absent from the
   map are dropped (counted).
4. **Exclusions.** Any `sector` or `macro` = `Financial Services`. Prior live subjects SUNFLAG, AUTOAXLES, INDRAMEDCO, UTKARSHBNK,
   HARSHA, SHK, UTTAMSUGAR, VIYASH, INDIACEM, CHENNPETRO, JKPAPER, SYMPHONY, **PGIL**; practice/dry-run CUMMINSIND, VMM, FEDERALBNK, FIVE;
   promise forward-test cohort 1 (JASH, KIRLOSBROS, RISHABH, ANUP, NEOGEN, GALAXYSURF, YASHO, TATVA, KRSNAA, ORCHPHARMA, SYNGENE,
   SHILPAMED) and cohort 2 (SUPRAJIT, GREENLAM, LANDMARK, SFL, RATEGAIN, INTELLECT); promise-pilot ledger names KPIL, SKIPPER, KEC,
   UNIPARTS, SANSERA, SONACOMS, HAPPYFORGE, ENDURANCE, PERSISTENT, COFORGE, MPHASIS, KPITTECH; GULFPETRO, REPRO (c2 exclusion list).
5. **Draw.** Eligible list (all sectors added under rule 1 or rule 7, pooled) sorted alphabetically by symbol; order = copy; a FRESH
   `random.Random(20261230).shuffle(order)` (separate instance from rule 1). Walk in that order.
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
   skipping sectors already used), build its eligible list under rules 2-4, shuffle it with a fresh `random.Random(20261230)`, and walk
   it the same way, appended after the walked names. Repeat until a subject is found or all sectors in S are used; if all are used,
   stop and report (no hand pick).
8. **agy first (L61, restored):** as soon as the subject is known, queue `second-opinion-<sym>-2026-12` (blind: no FEIN file on the
   subject exists yet) and `promises-<sym>-2026-12` on the Pi's agy queue, with the same prompt templates as dd12/dd14. Claude does not
   read the subject's annual report or transcripts until agy's second opinion has landed or 24 h have passed after queueing, whichever is
   first (if 24 h pass, the dive proceeds and the run is scored as non-blind; logged). The draw and the rule-6 checks themselves are done
   by Claude now. Starting price for every dated call = the latest available close on the day the calls are written (two sources).
   Card v1.5 is run as coded (frozen), without --with-worksheet. L72/L74: contested approvals are a reading-habit note, not a score.

## Frame and walk log
(appended 2026-12-07 ~19:25 UTC, after the frame, the draw and the checks; folder renamed dd15_selection -> BBOX_selection)
Prereg text above, up to and including the "## Frame and walk log" heading: sha256 f85de54b636123b21aa2dbf5be1b15a23e202d4e4b0fd26aafbde64a943d1ec2
(committed and pushed as e9e61b0 at 18:50:34 UTC BEFORE the frame was built; hash re-checked before this append). Draw script: session scratchpad
`dd15/scripts/draw.py` (= dd14's with seed, covered sectors, exclusions and date list changed as the rules say; full output in selection_order.json,
incl. the unused rule-7 queue for the other 10 sectors).
**Sector set (rule 1):** 11 sectors: Construction, Consumer Services, Diversified, Information Technology, "Media, Entertainment & Publication",
Metals & Mining, Power, Realty, Services, Telecommunication, Utilities. random.Random(20261230).choice -> **Information Technology**. 36 eligible (>= 5).
**Bhavcopy (rule 2):** `sec_bhavdata_full_07122026.csv` fetched from the cloud (3,592 rows); DATE1 = 07-Dec-2026 -> **frame close = 07-Dec-2026**.
1,547 universe symbols, 1 unpriced; **811** in band; 0 in-band names missing from the map; 36 excluded names present (none in IT except the listed
cohort names KPITTECH, INTELLECT, RATEGAIN).
Fresh random.Random(20261230).shuffle -> order starts: BBOX, SONATSOFTW, ACCELYA, LATENTVIEW, INFOBEAN, AURIONPRO, SAKSOFT, NINSYS, 63MOONS, SUBEXLTD ...
**NSE access:** tools/nse_fetch.py (unchanged) answered from the cloud on 07-Dec-2026 ~19:15 UTC; no fallback or workaround needed. Raw output in nse_checks/.

| # | Symbol | Mcap Rs cr | Result | Reason |
|---|---|---|---|---|
| 1 | **BBOX** (Black Box Ltd; map: Information Technology) | 18,589 by rule 2 (universe shares x close Rs 1,046.65, 07-Dec-2026; eps_history shares 177.6m agree) | **SUBJECT** | see below |

BBOX checks: **a** pass - 201 NSE announcements 07-Dec-2024 -> 07-Dec-2026: no scheme, merger, delisting, open offer or NCLT/IBC item. Q2 FY27 in
eps_history (event 13-Nov-2026). **18 ARs on NSE (latest FY2025-26)**; **18 transcript filings** (latest 19-Nov-2026, then 20-Aug-2026, 07-Jun-2026, 19-Feb-2026 ...).
**b** pass - no forensic audit, SEBI/ED/SFIO, search, default or INC item. "Change in Auditors" 27-May-2025 = re-appointment of the **internal** auditor;
16-Jan-2026 statutory auditor's firm converted into an LLP (not a resignation). Credit rating: CRISIL **upgrade** BBB/Positive -> BBB+/Stable (18-Mar-2025),
outlook revised to BBB+/**Positive** (17-Jun-2026). Soft items for the dive: "Violation of Code of Conduct under SEBI PIT" report (22-May-2026); director/KMP
resignations (09-Jul-2026, two filings); volume-spurt queries (Apr/May-2026); promoter Essar Telecom Reg 31(4) disclosures (Apr-2025, Apr-2026).
Audit opinions FY25/FY26 to read in the dive.
**c** pass - NSE pledge API returned 0 rows (promoter encumbrance to confirm in the SHP in the dive).
**d** pass - Q2 FY27 SUE **+1.53** (consolidated, 8 prior changes; Yahoo 5:1 split of May-2022 is before the SUE window) -> quintile 5. Q1 FY27 +0.66 (Q4),
Q4 FY26 +0.39 (Q3).
**e** pass - solvency_screen 06-Dec-2026 (FY26 consolidated): grade blank (not red); 1 soft flag "dividends 17 > FCF 12 while debt ...".
**Skips: 0.** Subject = first name walked.
Seen before the draw, disclosed now: BBOX was one of the 20 random names in the MF-selling SHP pilot (07-Dec): its MF stake rows (0.03% Sep-2018, 0.01%
Mar-2021, a non-quarter-end SHP 18-Mar-2026) were in pilot output I printed; no prices, ratios or filings of BBOX were read before the draw.
**agy first (rule 8):** jobs `second-opinion-bbox-2026-12` (priority 70, blind) and `promises-bbox-2026-12` (68, blind) queued 07-Dec ~19:30 UTC; Gemini
5-h pool resets 08-Dec 01:49 IST (20:19 UTC). Claude does not read BBOX's ARs/transcripts until the second opinion lands or 24 h pass.
Unverified items: none at selection.
