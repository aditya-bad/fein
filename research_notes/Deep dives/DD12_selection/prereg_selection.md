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
