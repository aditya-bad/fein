# Live deep dive #10 — selection rules, written 2026-11-29 ~03:25 UTC BEFORE the frame was built or any in-frame name/ratio was seen

(This folder is renamed to `<TICKER>_selection/` after the draw; the text above the "Frame and walk log" heading is not edited
after it was written. Its sha256 is recorded in the walk log below that heading.) Stage 4 (deep dive), backlog #12, step 1 of 2;
first live dive run the L61 way (agy reads before our write-up).

Task rule (from caller): Universe = research_notes/Backtests/india_pead_live/universe.csv joined to industry_map.csv; India; mcap
Rs 1,000-20,000 cr at the latest bhavcopy close (date from the bhavcopy date column; if NSE blocks the cloud, use the latest file in
the repo and say so). Sector: one not yet covered by live dives, from Power, Construction, Realty, Textiles, Construction Materials,
Services, Telecommunication (exact map values). Exclude financials, prior live subjects, promise-test cohorts.
Draw: random.Random(20261207) over the alphabetically sorted eligible list; walk with the stage-2 checks the cloud can do; log skips.

Seen before writing (disclosed): whole-map sector value counts (not by band) for the 7 candidate values: Power 22, Construction 55,
Realty 53, Textiles 79, Construction Materials 26, Services 74, Telecommunication 15 (of 1,547 rows) - all 7 exact values exist;
header + first row of both csv files; VIYASH_selection/ (dd9's prereg and IT/Healthcare eligible list); the promise forward-test
cohort lists (c1 README names; c2 README names); the exclusion list in forward_test_2026-11-c2/draw.py. No mcaps, ratios, PEAD values
or filings of any name in the 7 candidate sectors were looked at for this draw. No bhavcopy file exists in the repo (searched).

## Operational definitions (fixed now)
1. **Sector choice (not hand-picked).** `random.Random(20261207).choice(sorted([...7 values...]))` picks ONE sector. (Python sorts:
   Construction, Construction Materials, Power, Realty, Services, Telecommunication, Textiles.) If the chosen sector has < 5 eligible
   names after rules 2-4, add the next sector in that same sorted list (wrapping) until >= 5; log it.
2. **Latest bhavcopy close.** Try NSE `sec_bhavdata_full_DDMMYYYY.csv` for 27-Nov-2026 (Fri), then 26-Nov, then 25-Nov; first HTTP 200
   with > 500 data rows wins. **Frame close date = the DATE1 column** (L42), not the file name. Series EQ/BE/BZ, CLOSE_PRICE.
   Mcap = universe.csv shares x close / 1e7 (Rs cr); keep 1,000 <= mcap <= 20,000. Unpriced symbols dropped (counted).
   If NSE refuses the cloud for all three, the frame is NOT built on the cloud: the draw script is posted to the Pi and run there
   (no hand-picked fallback price source).
3. **Sector join.** Keep rows whose industry_map `sector` (stripped) equals the chosen value exactly. In-band symbols absent from the
   map are dropped (counted).
4. **Exclusions.** Any `sector` or `macro` = `Financial Services`. Prior live subjects SUNFLAG, AUTOAXLES, INDRAMEDCO, UTKARSHBNK,
   HARSHA, SHK, UTTAMSUGAR, VIYASH; practice/dry-run CUMMINSIND, VMM, FEDERALBNK, FIVE; promise forward-test cohort 1 (JASH,
   KIRLOSBROS, RISHABH, ANUP, NEOGEN, GALAXYSURF, YASHO, TATVA, KRSNAA, ORCHPHARMA, SYNGENE, SHILPAMED) and cohort 2 (SUPRAJIT,
   GREENLAM, LANDMARK, SFL, RATEGAIN, INTELLECT); promise-pilot ledger names KPIL, SKIPPER, KEC, UNIPARTS, SANSERA, SONACOMS,
   HAPPYFORGE, ENDURANCE, PERSISTENT, COFORGE, MPHASIS, KPITTECH; GULFPETRO, REPRO (on the c2 exclusion list).
5. **Draw.** Eligible list sorted alphabetically by symbol; order = copy; a FRESH `random.Random(20261207).shuffle(order)` (separate
   instance from rule 1). Walk in that order.
6. **Skip checks per walked name, in order; first failure = skip (logged with reason):**
   a. **scoreability:** listed entity not scheduled to cease to exist before 2027-11-30 (no sanctioned/pending scheme that dissolves
      it, no open offer + delisting, no NCLT/IBC admission; a scheme where it survives as transferee is not a skip). Check = NSE
      announcements API (24 months) where reachable, else BSE announcements; plus a quarterly result for Q2 FY27 in eps_history.csv or
      an NSE/BSE filing. Also: annual report + >= 2 earnings-call transcripts listed on NSE (the agy jobs need documents; no
      documents = not scoreable by the L61 method).
   b. **governance / fraud flags (v3 hard):** forensic audit; SEBI/ED/SFIO action naming the company/promoters for fraud; search &
      seizure with unexplained outcome; rating default or INC in the last 2 years; qualified/adverse opinion or mid-term
      statutory-auditor resignation in the last 2 FYs. Cloud check = announcements subjects/text + memdb; anything the cloud cannot
      see is listed as "Pi to confirm" (does not stop the walk; if the Pi later finds a failure, the next name in the order is taken).
   c. **pledge:** promoter pledge <= 50% of promoter holding (NSE corporate-pledgedata via tools/scoreboard/sources.py or nse_fetch;
      SHP XBRL fallback). If unreachable from the cloud: "Pi to confirm", same rule as b.
   d. **PEAD avoid window:** latest SUE quintile 1-2 (live_tracker.sue_for on eps_history.csv + sue_cutpoints.json) with the event
      within 63 trading days before the frame close. No EPS history -> skip ("unchecked").
   e. **solvency:** tools/detectors/solvency_screen.py India grade not red (needs screener.in; if blocked: "Pi to confirm").
   The first name passing a-e (with any "Pi to confirm" items listed) is the subject. Names after it are not checked.
   If the subject is the merged entity of a > 50%-of-revenue scheme in the last 2 years, it is NOT skipped; own history/PEAD are
   marked "not comparable" in the dive (L53).

## Frame and walk log
