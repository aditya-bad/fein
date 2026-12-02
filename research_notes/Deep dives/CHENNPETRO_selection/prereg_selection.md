# Live deep dive #11 — selection rules, written 2026-12-02 ~21:00 UTC BEFORE the frame was built or any in-frame name/ratio was seen

(This folder is renamed to `<TICKER>_selection/` after the draw; the text above the "Frame and walk log" heading is not edited
after it was written. Its sha256 is recorded in the walk log below that heading.) Stage 4 (deep dive), step 1 of 2; second live
dive run the L61 way (agy reads before our write-up). Template: INDIACEM_selection/prereg_selection.md (dd10), plus the
exhaustion rule L64 asked for. Unlocks: step 2 (our write-up, card, dated calls) and a second scored agy-vs-us forecast pair.

Task rule (from caller): Universe = research_notes/Backtests/india_pead_live/universe.csv joined to industry_map.csv; India; mcap
Rs 1,000-20,000 cr at the latest NSE bhavcopy close (date column). Sector drawn by random.Random(20261208).choice over sectors not yet
covered by live dives: Power, Construction, Realty, Textiles, Services, Telecommunication, Oil Gas & Consumable Fuels, Media
Entertainment & Publication (exact industry_map values; drop any absent). Exclude financials, all prior live subjects (incl. INDIACEM),
practice runs, promise cohorts 1-2, promise-pilot ledgers. Need >= 1 annual report and >= 2 transcripts on NSE.

Seen before writing (disclosed): whole-map sector value counts (not by band): Power 22, Construction 55, Realty 53, Textiles 79,
Services 74, Telecommunication 15, "Oil, Gas & Consumable Fuels" 32, "Media, Entertainment & Publication" 32 (of 1,547 rows); header +
first row of both csv files; INDIACEM_selection/ (dd10 prereg + its eligible list, Construction Materials only); c2 draw.py exclusion
list. No mcaps, ratios, PEAD values or filings of any name in the 8 candidate sectors were looked at for this draw.
**Name match note:** the caller wrote "Oil Gas & Consumable Fuels" and "Media Entertainment & Publication"; the map spells them with
commas ("Oil, Gas & Consumable Fuels", "Media, Entertainment & Publication"). These are the same sectors (punctuation only), so the
exact map values WITH commas are used; no sector is dropped. All 8 exist.

## Operational definitions (fixed now)
1. **Sector choice (not hand-picked).** `random.Random(20261208).choice(S)` with S = `sorted([...8 exact map values...])`.
   (Python sort order: Construction, "Media, Entertainment & Publication", "Oil, Gas & Consumable Fuels", Power, Realty, Services,
   Telecommunication, Textiles.) If the chosen sector has < 5 eligible names after rules 2-4, add the next sector in S (wrapping)
   until >= 5; log it.
2. **Latest bhavcopy close.** Try NSE `sec_bhavdata_full_DDMMYYYY.csv` for 02-Dec-2026 (Wed), then 01-Dec, 30-Nov, 27-Nov; first HTTP
   200 with > 500 data rows wins. **Frame close date = the DATE1 column** (L42), not the file name. Series EQ/BE/BZ, CLOSE_PRICE.
   Mcap = universe.csv shares x close / 1e7 (Rs cr); keep 1,000 <= mcap <= 20,000. Unpriced symbols dropped (counted). If NSE refuses
   the cloud for all four, the draw script is posted to the Pi and run there (no hand-picked fallback price source).
3. **Sector join.** Keep rows whose industry_map `sector` (stripped) equals the chosen value exactly. In-band symbols absent from the
   map are dropped (counted).
4. **Exclusions.** Any `sector` or `macro` = `Financial Services`. Prior live subjects SUNFLAG, AUTOAXLES, INDRAMEDCO, UTKARSHBNK,
   HARSHA, SHK, UTTAMSUGAR, VIYASH, INDIACEM; practice/dry-run CUMMINSIND, VMM, FEDERALBNK, FIVE; promise forward-test cohort 1 (JASH,
   KIRLOSBROS, RISHABH, ANUP, NEOGEN, GALAXYSURF, YASHO, TATVA, KRSNAA, ORCHPHARMA, SYNGENE, SHILPAMED) and cohort 2 (SUPRAJIT,
   GREENLAM, LANDMARK, SFL, RATEGAIN, INTELLECT); promise-pilot ledger names KPIL, SKIPPER, KEC, UNIPARTS, SANSERA, SONACOMS,
   HAPPYFORGE, ENDURANCE, PERSISTENT, COFORGE, MPHASIS, KPITTECH; GULFPETRO, REPRO (c2 exclusion list).
5. **Draw.** Eligible list (all sectors added under rule 1 or rule 7, pooled) sorted alphabetically by symbol; order = copy; a FRESH
   `random.Random(20261208).shuffle(order)` (separate instance from rule 1). Walk in that order.
6. **Skip checks per walked name; any failure = skip (logged with reason). Checks may be run cheapest-first; since any failure is a
   skip, the order of checks does not change the subject:**
   a. **scoreability:** listed entity not scheduled to cease to exist before 2027-11-30 (no sanctioned/pending scheme that dissolves
      it, no open offer + delisting, no NCLT/IBC admission; a scheme where it survives as transferee is not a skip). Check = NSE
      announcements API (24 months), else BSE; plus a Q2 FY27 result in eps_history.csv or an NSE/BSE filing. Also: >= 1 annual
      report and >= 2 earnings-call transcripts listed on NSE (tools/nse_fetch.py annual_reports / transcripts).
   b. **governance / fraud flags (v3 hard):** forensic audit; SEBI/ED/SFIO action naming the company/promoters for fraud **in the last
      5 years or still unresolved and post-dating the current promoter** (dd10 ruling made explicit); search & seizure with unexplained
      outcome; rating default or INC in the last 2 years; qualified/adverse opinion or mid-term statutory-auditor resignation in the
      last 2 FYs. Cloud check = announcements subjects/text + memdb; anything the cloud cannot see is "Pi to confirm" (does not stop
      the walk; if the Pi later finds a failure, the next name in the order is taken).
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
   skipping sectors already used), build its eligible list under rules 2-4, shuffle it with a fresh `random.Random(20261208)`, and walk
   it the same way, appended after the walked names. Repeat until a subject is found or all 8 sectors are used; if all are used,
   stop and report (no hand pick).

## Frame and walk log
(appended 2026-12-02 ~21:05 UTC, after the frame and the draw; folder renamed DD11_selection -> CHENNPETRO_selection)
Prereg text above, up to and including the "## Frame and walk log" heading: sha256 161757443c3d1932c4b6246fc5cd000f97a27b77f1f94a7e68ef61e9d55a959d
(written ~21:00 UTC, before the frame). Draw script: kept in the session scratchpad (same logic as INDIACEM/c2 draw.py); full output in selection_order.json.
**Sector (rule 1):** random.Random(20261208).choice(sorted 8) -> **Oil, Gas & Consumable Fuels**. 16 eligible (>= 5), no second sector added.
**Bhavcopy (rule 2):** NSE reachable from the cloud. `sec_bhavdata_full_02122026.csv` -> HTTP 200 (3,565 lines), every row DATE1 = 02-Dec-2026 -> **frame close = 02-Dec-2026**.
Frame: 1,547 universe symbols, 1 unpriced; **813** in Rs 1,000-20,000 cr; 0 in-band names missing from industry_map.csv. Sector in band: 16; no Financial Services rows;
no excluded name present (GULFPETRO is not in band/sector). **Eligible = 16.** Fresh random.Random(20261208).shuffle -> full order:
SINDHUTRAD, DOLPHIN, CHENNPETRO, CASTROLIND, HINDOILEXP, CONFIPET, PANAMAPET, GANDHAR, ASIANENE, MGL, VEEDOL, SOTL, GULFOILLUB, ANTELOPUS, JINDRILL, DEEPINDS
(mcaps + closes in selection_order.json; rule-7 exhaustion queue for the other 7 sectors precomputed there, unused).
SUE = live_tracker.sue_for on eps_history.csv (split list empty), latest quarter Q2 FY27 (qe 2026-09-30); cutpoints sue_cutpoints.json.

| # | Symbol | Mcap Rs cr | Result | Reason |
|---|---|---|---|---|
| 1 | SINDHUTRAD | 2,933 | skip (d, unchecked) | SUE not computable: consolidated series lacks Q2 FY26 (no year-ago quarter for Q2 FY27), standalone series stops at Q1 FY26 -> "no EPS history" rule. (Also 1,542 -> 1,842 mn shares in Q2 FY27: dilution.) |
| 2 | DOLPHIN | 2,598 | skip (a, documents) | d: SUE +0.22 Q3 pass (event 31-Oct-2026). **a: 0 earnings-call transcripts on NSE** (89 announcements 02-Dec-2024 -> 02-Dec-2026, no analyst-call rows); 3 ARs exist. Not checked further. |
| 3 | **CHENNPETRO** (Chennai Petroleum Corporation Ltd; IOC subsidiary, Navratna PSU; map: Oil, Gas & Consumable Fuels / Petroleum Products / Refineries & Marketing; BSE 500110) | 18,925 (close Rs 1,270.90, 02-Dec-2026) | **SUBJECT** | see below |

CHENNPETRO checks: **a** pass - 125 NSE announcements (02-Dec-2024 -> 02-Dec-2026): no scheme, merger, delisting, open offer or NCLT item; Q2 FY27 filed (press release 22-Oct-2026;
in eps_history). FY26 annual report on NSE (01-Aug-2026, 13.0 MB, text-extractable) + **4 transcript rows** (Q4 calls only: May-2023, May-2024, May-2025, Apr-2026) -> meets >= 2, but thin (one call a year).
**b** pass - FY26 AR: standalone opinion unmodified with an **emphasis of matter on Note 44.1 (investment and funds deployed in the Cauvery Basin Refinery & Petrochemicals JV)**; consolidated
opinion unmodified; "other matters": one immaterial legacy JV (land resumed by GoTN, fully provided) has a qualified opinion from its own auditor. No auditor resignation (PSU, C&AG-appointed).
Soft flags for the dive (not hard-rule items): exchange fines under LODR Reg 17(1) for board composition (Rs 5.43 lakh each NSE/BSE, 28-Nov-2025, and earlier quarters; government
appoints the directors; waiver requested); TNPCB environmental damage demand Rs 73.68 cr (Ennore), NGT interim stay on 50% deposit (19-Mar-2025); NSE Reg 33 clarifications on Q4 FY26 and
Q2 FY27 results (16-Nov-2026) and a volume-spurt clarification (08-Oct-2026). Ratings: CRISIL AAA/Stable + A1+ reaffirmed (06-Nov-2026); ICRA A1+ CP Rs 7,500 cr reaffirmed (14-Sep-2026).
**c** pass - NSE pledge API (shp 30-Sep-2026): promoter holding 67.29% (100,198,100 sh), promoter shares pledged 0 (0.00%); the 2.54% "shares pledged" line is non-promoter.
**d** pass - Q2 FY27 SUE +1.44 (consolidated, 8 prior changes) -> quintile 5 (event 22-Oct-2026).
**e** pass - solvency_screen 02/03-Dec-2026, FY26 consolidated: 0 flags; ICR 35.1x (EBIT 4,209 / interest 120 cr), net worth Rs 11,109 cr, debt Rs 1,964 cr (FY25 3,117), CFO 2,945, FCF 2,045.
**Skips: 2** - 1 SUE uncomputable (SINDHUTRAD); 1 no earnings-call transcripts (DOLPHIN).
Comparability note (L53): no scheme/merger in 2 years -> own history comparable. BUT: (i) refining is a margin cycle (GRM) - the cyclicals rule (normalised 10-yr EPS, peak-cycle test)
applies, and Q2 FY27 SUE Q5 suggests a strong part of the cycle; (ii) captive-subsidiary pattern (L64): IOC (51.89%) is promoter, crude/product flows and pricing with IOC must be read
from IOC's own calls/AR; (iii) the 9 MMTPA Cauvery Basin (Nagapattinam) JV is a capex step change (EoM in the AR) - worksheet needs the capex input L64 asked for.
Pi to confirm (not blocking): nothing required; optional - BSE cross-check of transcripts (only 4 on NSE) and hand checks of NCLT/ICRA/CRISIL/CARE at dive time.

## Ruling (cloud lead, 03-Dec-2026, before any analysis)
Sector names "Oil Gas & Consumable Fuels" / "Media Entertainment & Publication" in the instruction = the map's comma spellings;
treated as the same sectors (spelling only). Draw stands.
