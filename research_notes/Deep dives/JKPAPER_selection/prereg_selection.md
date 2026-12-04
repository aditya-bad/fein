# Live deep dive #12 — selection rules, written 2026-12-02 ~22:10 UTC (03-Dec IST) BEFORE the frame was built or any candidate name/ratio was seen

(This folder is renamed to `<TICKER>_selection/` after the draw; the text above the "Frame and walk log" heading is not edited
after it was written. Its sha256 is recorded in the walk log below that heading.) Stage 4 (deep dive), step 1 of 2; third live
dive run the L61 way (agy reads before our write-up). Template: CHENNPETRO_selection/prereg_selection.md (dd11), same rules with
a new seed, a mechanically defined sector set, and CHENNPETRO added to the exclusions. Unlocks: step 2 (our write-up, card, dated
calls) and a third scored agy-vs-us forecast pair.

Task rule (from caller): one NSE/BSE company in a sector not yet dived live; same seeded procedure as CHENNPETRO_selection; repo
tools rather than web screens. Universe = research_notes/Backtests/india_pead_live/universe.csv joined to industry_map.csv; India;
mcap Rs 1,000-20,000 cr at the latest NSE bhavcopy close (DATE1 column). Need >= 1 annual report and >= 2 transcripts on NSE.

Seen before writing (disclosed): CHENNPETRO_selection/ (prereg, walk log, selection_order.json incl. its precomputed rule-7 queue
names for 7 sectors - the first names of that queue were NOT read; only the dd11 order of Oil/Gas names was read), CHENNPETRO_plan.md;
industry_map rows (macro/sector/industry) of the 10 prior India live subjects only; the 8 sector value counts disclosed in dd11's
prereg. No mcaps, ratios, PEAD values or filings of any name in a candidate sector were looked at for this draw.

## Operational definitions (fixed now)
1. **Sector set (mechanical, not hand-picked).** S = sorted(set of non-empty stripped industry_map `sector` values) MINUS the
   sectors of the prior India live subjects as the map records them: Capital Goods (SUNFLAG, HARSHA), Automobile and Auto
   Components (AUTOAXLES), Healthcare (INDRAMEDCO, VIYASH), Financial Services (UTKARSHBNK), Chemicals (SHK), Fast Moving Consumer
   Goods (UTTAMSUGAR), Construction Materials (INDIACEM), "Oil, Gas & Consumable Fuels" (CHENNPETRO). (SUNFLAG is a steel maker but
   the map files it under Capital Goods; the map value is what counts.) Values whose map rows are all Financial Services by `macro`
   are also dropped. Sector choice = `random.Random(20261209).choice(S)`. If the chosen sector has < 5 eligible names after rules
   2-4, add the next sector in S (wrapping) until >= 5; log it.
2. **Latest bhavcopy close.** Try NSE `sec_bhavdata_full_DDMMYYYY.csv` for 03-Dec-2026, then 02-Dec, 01-Dec, 30-Nov; first HTTP 200
   with > 500 data rows wins. **Frame close date = the DATE1 column** (L42), not the file name. Series EQ/BE/BZ, CLOSE_PRICE.
   Mcap = universe.csv shares x close / 1e7 (Rs cr); keep 1,000 <= mcap <= 20,000. Unpriced symbols dropped (counted). If NSE refuses
   the cloud for all four, the draw script is posted to the Pi and run there (no hand-picked fallback price source).
3. **Sector join.** Keep rows whose industry_map `sector` (stripped) equals the chosen value exactly. In-band symbols absent from the
   map are dropped (counted).
4. **Exclusions.** Any `sector` or `macro` = `Financial Services`. Prior live subjects SUNFLAG, AUTOAXLES, INDRAMEDCO, UTKARSHBNK,
   HARSHA, SHK, UTTAMSUGAR, VIYASH, INDIACEM, CHENNPETRO; practice/dry-run CUMMINSIND, VMM, FEDERALBNK, FIVE; promise forward-test
   cohort 1 (JASH, KIRLOSBROS, RISHABH, ANUP, NEOGEN, GALAXYSURF, YASHO, TATVA, KRSNAA, ORCHPHARMA, SYNGENE, SHILPAMED) and cohort 2
   (SUPRAJIT, GREENLAM, LANDMARK, SFL, RATEGAIN, INTELLECT); promise-pilot ledger names KPIL, SKIPPER, KEC, UNIPARTS, SANSERA,
   SONACOMS, HAPPYFORGE, ENDURANCE, PERSISTENT, COFORGE, MPHASIS, KPITTECH; GULFPETRO, REPRO (c2 exclusion list).
5. **Draw.** Eligible list (all sectors added under rule 1 or rule 7, pooled) sorted alphabetically by symbol; order = copy; a FRESH
   `random.Random(20261209).shuffle(order)` (separate instance from rule 1). Walk in that order.
6. **Skip checks per walked name; any failure = skip (logged with reason). Checks may be run cheapest-first; since any failure is a
   skip, the order of checks does not change the subject:**
   a. **scoreability:** listed entity not scheduled to cease to exist before 2027-11-30 (no sanctioned/pending scheme that dissolves
      it, no open offer + delisting, no NCLT/IBC admission; a scheme where it survives as transferee is not a skip). Check = NSE
      announcements API (24 months), else BSE; plus a Q2 FY27 result in eps_history.csv or an NSE/BSE filing. Also: >= 1 annual
      report and >= 2 earnings-call transcripts listed on NSE (tools/nse_fetch.py annual_reports / transcripts).
   b. **governance / fraud flags (v3 hard):** forensic audit; SEBI/ED/SFIO action naming the company/promoters for fraud in the last
      5 years or still unresolved and post-dating the current promoter; search & seizure with unexplained outcome; rating default or
      INC in the last 2 years; qualified/adverse opinion or mid-term statutory-auditor resignation in the last 2 FYs. Cloud check =
      announcements subjects/text + memdb; anything the cloud cannot see is "Pi to confirm" (does not stop the walk; if the Pi later
      finds a failure, the next name in the order is taken).
   c. **pledge:** promoter pledge <= 50% of promoter holding (NSE pledge API; if empty, latest shareholding-pattern XBRL encumbrance
      fields). If unreachable: "Pi to confirm", same rule as b.
   d. **PEAD avoid window:** latest SUE quintile 1-2 (live_tracker.sue_for on eps_history.csv + sue_cutpoints.json, files in
      research_notes/Backtests/india_pead_live/) with the event within 63 trading days before the frame close. No EPS history -> skip
      ("unchecked").
   e. **solvency:** tools/detectors/solvency_screen.py India grade not red (if screener.in is blocked: "Pi to confirm").
   The first name passing a-e (with any "Pi to confirm" items listed) is the subject. Names after it are not checked.
   If the subject is the merged entity of a > 50%-of-revenue scheme in the last 2 years, it is NOT skipped; own history/PEAD are
   marked "not comparable" in the dive (L53).
7. **EXHAUSTION rule (L64).** If every name in the order is skipped, add the next sector in S after the last sector used (wrapping;
   skipping sectors already used), build its eligible list under rules 2-4, shuffle it with a fresh `random.Random(20261209)`, and walk
   it the same way, appended after the walked names. Repeat until a subject is found or all sectors in S are used; if all are used,
   stop and report (no hand pick).

## Frame and walk log
(appended 2026-12-04 ~06:00 UTC, after the frame, the draw and the Pi's NSE checks; folder renamed DD12_selection -> JKPAPER_selection)
Prereg text above, up to and including the "## Frame and walk log" heading: sha256 a232b7ba053e785bb09c5b6ad12c289d9d67f885a80f4f2566863a9d1b2a3585
(written 2026-12-02 ~22:07 UTC, before the frame; the hash was checked again before this append). Draw script: session scratchpad (same logic as dd11 draw.py; full output in selection_order.json).
**Sector set (rule 1):** 14 map sectors after removing the 8 covered ones: Construction, Consumer Durables, Consumer Services, Diversified, Forest Materials, Information Technology,
"Media, Entertainment & Publication", Metals & Mining, Power, Realty, Services, Telecommunication, Textiles, Utilities. random.Random(20261209).choice -> **Forest Materials**.
5 eligible (= 5, so no second sector added).
**Bhavcopy (rule 2):** 03-Dec file HTTP 404; `sec_bhavdata_full_02122026.csv` HTTP 200 (3,564 rows), every row DATE1 = 02-Dec-2026 -> **frame close = 02-Dec-2026**.
Frame: 1,547 universe symbols, 1 unpriced; **813** in Rs 1,000-20,000 cr; 0 in-band names missing from the map; no Financial Services rows; no excluded name present.
Fresh random.Random(20261209).shuffle -> order: ANDHRAPAP, SESHAPAPER, JKPAPER, WSTCSTPAPR, NRAIL (rule-7 queue for the other 13 sectors precomputed in selection_order.json, unused).

**Deviation (disclosed, no effect on the rule):** on 03-Dec the NSE corporate API answered HTTP 403 to the cloud's tools/nse_fetch.py, so the rule-6a/6c NSE checks
(transcripts, annual reports, announcements 03-12-2024..03-12-2026, pledge) were run on the Pi (mailbox task cloud-20261204-0340-1, reply pi-20261204-0959-2; raw output in
pi_nse_checks/). The Pi found NSE now refuses the full Chrome user-agent string but accepts plain "Mozilla/5.0" and changed nse_fetch.py's UA (pushed). A cloud BSE
announcements pass (bse_fetch.py) was run first for ANDHRAPAP/SESHAPAPER/JKPAPER; it missed JKPAPER's call transcripts entirely, so BSE counts were NOT used for any skip.
Pledge = the NSE pledge API's promoter fields (percPromoterShares / percTotShares); the separate "percSharesPledged" field (depository-wide) was not used.
SUE = live_tracker.sue_for on eps_history.csv (split list empty), latest quarter Q2 FY27 (qe 2026-09-30); cutpoints sue_cutpoints.json. Solvency = solvency_screen.py run
03-Dec-2026 22:10 UTC (FY26, consolidated).

| # | Symbol | Mcap Rs cr | Result | Reason |
|---|---|---|---|---|
| 1 | ANDHRAPAP | 1,254 | skip (a, documents) | **0 earnings-call transcripts on NSE** (17 ARs). d: SUE +0.13 Q3 (pass); e: not red; c: promoter pledge 0%. |
| 2 | SESHAPAPER | 1,260 | skip (a, documents) | NSE's transcript list has 3 rows, but all 3 are **AGM proceedings/transcripts** (Jul-2020, Jul-2021, Jul-2022), not earnings calls -> 0 earnings-call transcripts. Rule 6a counts earnings-call transcripts (same reading as DOLPHIN's skip in dd11). d: SUE +0.83 Q4 (pass); e: not red; c: 0%. |
| 3 | **JKPAPER** (JK Paper Ltd; JK Organisation / Singhania group; map: Forest Materials / Paper, Forest & Jute Products / Paper & Paper Products; BSE 532162) | 6,422 (close Rs 354.20, 02-Dec-2026) | **SUBJECT** | see below |

JKPAPER checks: **a** pass - 127 NSE announcements (03-Dec-2024 -> 04-Nov-2026). The only scheme is a Composite Scheme (board 13-Dec-2024, NCLT Ahmedabad sanction 03-Feb-2026,
effective 15-Mar-2026) in which **JK Paper is the transferee**: 3 wholly owned packaging subsidiaries (JKPL Utility Packaging, Securipax, Horizon Packs) and subsidiary Enviro Tech
Ventures (ETVL) merged into it (ETVL's undertaking partly demerged into PSV Agro); **1,19,16,427 new shares allotted to ETVL's shareholders on 20-Mar-2026** (16.94 -> 18.13 cr shares,
+7.0%). No delisting, open offer or NCLT/IBC admission. Q2 FY27 in eps_history (event 02-Nov-2026). FY26 AR on NSE (06-Aug-2026, 9.7 MB; **a "Revised" FY26 AR filed 12-Aug-2026**) +
**5 earnings-call transcripts** (Aug-2017, May-2022, Aug-2022, May-2023, May-2024) -> meets >= 2, but **no call transcript filed after May-2024** (none in the 24-month announcements).
**b** pass - announcements: no forensic audit, SEBI/ED/SFIO, search, default or INC item; CRISIL AA/Stable + A1+ reaffirmed 15-Sep-2026; the three "Change in Auditors" items
(19-May-2025, 18-May-2026, 02-Sep-2026) are all **secretarial** auditors, not statutory. Statutory audit opinions FY25/FY26 not read in the cloud -> agy/dive to confirm (soft).
Soft flags for the dive (not hard-rule items): secretarial auditor appointed May-2025 for 5 years resigned May-2026; independent director Anoop Seth (re-appointed for a 2nd
term May-2025) resigned 27-Jul-2026; company secretary resigned 26-Jun-2026; the revised AR; who held ETVL (promoter group?) and the swap ratio.
**c** pass - NSE pledge API (shp 30-Sep-2026): promoter holding 52.94%, promoter shares pledged 0.00%.
**d** pass - Q2 FY27 SUE +0.23 (consolidated, 7 prior changes) -> quintile 3 (event 02-Nov-2026).
**e** pass - not red, FY26 consolidated: S1 0, S2 0 (ICR 2.62x), **S3 fired** (short-term borrowings > cash + 0.5 x CFO), S4 0, S5 0; net worth Rs 5,520 cr, CFO 773, FCF 282.
**Skips: 2** - both "no earnings-call transcripts on NSE" (ANDHRAPAP; SESHAPAPER, whose 3 rows are AGM transcripts).
Comparability note (L53): the scheme merged already-consolidated subsidiaries (H1 FY25 turnover of the transferors ~Rs 500 cr vs JK Paper standalone Rs 2,963 cr; they were in the
consolidated numbers before) -> consolidated history and PEAD comparable; standalone history NOT comparable across Mar-2026; the 7% share issue is a real dilution and belongs in
per-share history. Paper is a price cycle (the cyclicals rule applies). Pi to confirm (not blocking): nothing required.
