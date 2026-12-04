# Live deep dive #13 — selection rules, written 2026-12-04 ~19:40 UTC (05-Dec ~01:10 IST) BEFORE the frame was built or any candidate name/ratio was seen

(This folder is renamed to `<TICKER>_selection/` after the draw; the text above the "Frame and walk log" heading is not edited
after it was written. Its sha256 is recorded in the walk log below that heading.) Stage 4 (deep dive), step 1 of 2. Template:
JKPAPER_selection/prereg_selection.md (dd12), same rules with a new seed, Forest Materials (JKPAPER) added to the covered sectors
and JKPAPER to the exclusions, and an NSE-unreachable fallback for rule 6a/6c written down in advance. Unlocks: step 2 (the full
dive: write-up, worksheet, card, promise ledger, dated calls) and the 13th live card for the stage-7 scoreboard.

Task rule (from caller, 04-Dec-2026): the Pi is down for 1–2 days; the whole dive is done in the cloud. New seed 20261216; sector set =
map sectors not yet dived live (Forest Materials now excluded too); same band/frame rules; frame = the latest NSE bhavcopy close
available from the cloud. **No workaround of any NSE block** (an earlier cookie workaround was denied by the permission system): only
the repo's own tools/nse_fetch.py and tools/detectors code as they are (plain "Mozilla/5.0" UA). Universe =
research_notes/Backtests/india_pead_live/universe.csv joined to industry_map.csv; India; mcap Rs 1,000-20,000 cr. Need >= 1 annual
report and >= 2 earnings-call transcripts.

Seen before writing (disclosed): JKPAPER_selection/ in full, incl. its selection_order.json — that file lists the 14-sector set, the
whole-map sector counts (Construction 55, Consumer Durables 90, Consumer Services 70, Diversified 5, Forest Materials 19, Information
Technology 86, Media 32, Metals & Mining 32, Power 22, Realty 53, Services 74, Telecommunication 15, Textiles 79, Utilities 7) and a
seed-20261209 rule-7 queue of in-band names for the other 13 sectors (I read the first lines of the IT, Media, Metals & Mining and Power
queues: e.g. MASTEK, SAKSOFT, DBCORP, IMFA, GIPCL, CESC, ...; no mcaps, ratios, PEAD values or filings of them). The seed-20261216
order cannot be inferred from that file. CHENNPETRO_selection/prereg_selection.md (first 60 lines). industry_map rows of prior live
subjects only. Nothing else about any name in a candidate sector was looked at for this draw.

## Operational definitions (fixed now)
1. **Sector set (mechanical, not hand-picked).** S = sorted(set of non-empty stripped industry_map `sector` values) MINUS the
   sectors of the prior India live subjects as the map records them: Capital Goods (SUNFLAG, HARSHA), Automobile and Auto
   Components (AUTOAXLES), Healthcare (INDRAMEDCO, VIYASH), Financial Services (UTKARSHBNK), Chemicals (SHK), Fast Moving Consumer
   Goods (UTTAMSUGAR), Construction Materials (INDIACEM), "Oil, Gas & Consumable Fuels" (CHENNPETRO), **Forest Materials (JKPAPER)**.
   Values whose map rows are all Financial Services by `macro` are also dropped. Expected: 13 sectors. Sector choice =
   `random.Random(20261216).choice(S)`. If the chosen sector has < 5 eligible names after rules 2-4, add the next sector in S
   (wrapping) until >= 5; log it.
2. **Latest bhavcopy close.** Fetch NSE `products/content/sec_bhavdata_full_DDMMYYYY.csv` from nsearchives.nseindia.com with the repo's
   tools/detectors/fein_common.http_get (as_text) for 04-Dec-2026, then 03-Dec, 02-Dec, 01-Dec; first file with > 500 data rows wins.
   **Frame close date = the DATE1 column** (L42), not the file name. Series EQ/BE/BZ, CLOSE_PRICE. Mcap = universe.csv shares x close /
   1e7 (Rs cr); keep 1,000 <= mcap <= 20,000. Unpriced symbols dropped (counted). If NSE refuses the cloud for all four, STOP and report
   (no other price source for the frame; no workaround).
3. **Sector join.** Keep rows whose industry_map `sector` (stripped) equals the chosen value exactly. In-band symbols absent from the
   map are dropped (counted).
4. **Exclusions.** Any `sector` or `macro` = `Financial Services`. Prior live subjects SUNFLAG, AUTOAXLES, INDRAMEDCO, UTKARSHBNK,
   HARSHA, SHK, UTTAMSUGAR, VIYASH, INDIACEM, CHENNPETRO, **JKPAPER**; practice/dry-run CUMMINSIND, VMM, FEDERALBNK, FIVE; promise
   forward-test cohort 1 (JASH, KIRLOSBROS, RISHABH, ANUP, NEOGEN, GALAXYSURF, YASHO, TATVA, KRSNAA, ORCHPHARMA, SYNGENE, SHILPAMED) and
   cohort 2 (SUPRAJIT, GREENLAM, LANDMARK, SFL, RATEGAIN, INTELLECT); promise-pilot ledger names KPIL, SKIPPER, KEC, UNIPARTS, SANSERA,
   SONACOMS, HAPPYFORGE, ENDURANCE, PERSISTENT, COFORGE, MPHASIS, KPITTECH; GULFPETRO, REPRO (c2 exclusion list).
5. **Draw.** Eligible list (all sectors added under rule 1 or rule 7, pooled) sorted alphabetically by symbol; order = copy; a FRESH
   `random.Random(20261216).shuffle(order)` (separate instance from rule 1). Walk in that order.
6. **Skip checks per walked name; any failure = skip (logged with reason). Checks may be run cheapest-first; since any failure is a
   skip, the order of checks does not change the subject:**
   a. **scoreability:** listed entity not scheduled to cease to exist before 2027-11-30 (no sanctioned/pending scheme that dissolves
      it, no open offer + delisting, no NCLT/IBC admission; a scheme where it survives as transferee is not a skip). Check = NSE
      announcements API (24 months) via tools/nse_fetch.py, else BSE announcements (tools/bse_fetch.py / api.bseindia.com); plus a
      Q2 FY27 result in eps_history.csv or an NSE/BSE filing. Also: >= 1 annual report and >= 2 earnings-call transcripts (not AGM
      transcripts) listed on NSE (tools/nse_fetch.py annual_reports / transcripts).
      **NSE-unreachable fallback (new, fixed now):** if tools/nse_fetch.py gets 403/HTML for a name after its own retries, count
      earnings-call transcripts from (i) BSE announcements (all available history) and (ii) the company website's investor section.
      Documents **pass** if either source shows >= 2 earnings-call transcripts and >= 1 AR. Documents **fail (skip)** only if BOTH
      sources were reachable and BOTH show < 2 (two independent zeros; BSE missed JKPAPER's transcripts, so a BSE zero alone never
      skips). If the website is unreachable or has no investor document list, the check is **"unverified"**: the name is NOT skipped
      on documents (it can still be skipped on b-e), and the unverified status is carried into the dive as a deviation.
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
   skipping sectors already used), build its eligible list under rules 2-4, shuffle it with a fresh `random.Random(20261216)`, and walk
   it the same way, appended after the walked names. Repeat until a subject is found or all sectors in S are used; if all are used,
   stop and report (no hand pick).
8. **Dive deviations fixed in advance (caller):** Pi down -> agy does not read first; L61 order broken; no agy job queued for dd13.
   Starting price for every dated call = the latest available close on the day the calls are written (two sources).

## Frame and walk log
(appended 2026-12-04 ~19:50 UTC, after the frame, the draw and the checks; folder renamed DD13_selection -> SYMPHONY_selection)
Prereg text above, up to and including the "## Frame and walk log" heading: sha256 d54a738030e825d7d2b1d148c3d66f7024f52392463468db7b0858dc5710c2c2
(committed and pushed as daad3aa BEFORE the frame was built; hash re-checked before this append). Draw script: session scratchpad `dd13/scripts/draw.py`
(full output in selection_order.json, incl. the unused rule-7 queue for the other 12 sectors).
**Sector set (rule 1):** 13 map sectors after removing the 9 covered ones: Construction, Consumer Durables, Consumer Services, Diversified, Information Technology,
"Media, Entertainment & Publication", Metals & Mining, Power, Realty, Services, Telecommunication, Textiles, Utilities. random.Random(20261216).choice -> **Consumer Durables**.
56 eligible (>= 5, no second sector).
**Bhavcopy (rule 2):** `sec_bhavdata_full_04122026.csv` fetched from the cloud with fein_common.http_get (3,563 rows); every row DATE1 = 04-Dec-2026 ->
**frame close = 04-Dec-2026**. Frame: 1,547 universe symbols, 1 unpriced; **811** in Rs 1,000-20,000 cr; 0 in-band names missing from the map; 34 excluded names
present in the band, of which 2 are Consumer Durables (GREENLAM, SFL - promise cohort 2; dropped by rule 4; list in selection_order.json `excluded_present`).
Fresh random.Random(20261216).shuffle -> order starts: WEL, SYMPHONY, TTKPRESTIG, CROMPTON, STOVEKRAFT, LAOPALA, ... (56 names).
**NSE access:** tools/nse_fetch.py (plain "Mozilla/5.0", unchanged) answered 200 from the cloud on 04-Dec-2026 ~19:40 UTC for transcripts, annual_reports,
announcements and pledge; the rule-6a NSE-unreachable fallback was therefore NOT needed. No workaround of any kind was used. Raw output in nse_checks/.

| # | Symbol | Mcap Rs cr | Result | Reason |
|---|---|---|---|---|
| 1 | WEL (Wonder Electricals Ltd) | 1,179 | skip (a, documents) | NSE transcript list: **1** earnings-call transcript (21-Nov-2024) < 2 (5 ARs on NSE). Not checked further. |
| 2 | **SYMPHONY** (Symphony Ltd; Bakeri family, Ahmedabad; map: Consumer Durables / Household Appliances; BSE 517385) | 3,597 (close Rs 523.95, 04-Dec-2026) | **SUBJECT** | see below |

SYMPHONY checks: **a** pass - 268 NSE announcements 04-Dec-2024 -> 04-Dec-2026: no scheme, merger, delisting, open offer or NCLT/IBC admission. The one NCLT item
(06-Dec-2025) is the company's own application to rectify its register of members after the 2015-16 Sharepro (former RTA) share-transfer fraud - dismissed
04-Dec-2025 (company = victim/applicant). Q2 FY27 in eps_history (event 29-Oct-2026). **FY26 AR on NSE (11-Jul-2026)**, 16 ARs; **20 earnings-call transcripts**
(May-2022 -> Q2 FY27, 03-Nov-2026).
**b** pass - no forensic audit, SEBI/ED/SFIO, search, default or INC item. "Change in Auditors" 07-May-2025 = statutory-auditor rotation (Deloitte Haskins & Sells
retiring -> B S R & Co. LLP for 5 years from the 38th AGM), not a mid-term resignation. Tax orders (Bihar VAT Rs 20,718 FY2011-12; GST/CE Daman valuation order
Nov-2025 under challenge; income-tax orders Feb-2025; GST UP Apr-2026; Gujarat HC GST interest) = soft items for the dive. Audit opinions FY25/FY26 to read in the dive.
**c** pass - NSE pledge API (shp 30-Sep-2026): promoter holding 73.43%, promoter shares pledged 0.00% (depository-wide "percSharesPledged" 4.02 not used, as in dd12).
**d** pass - Q2 FY27 SUE +0.16 (consolidated, 6 prior changes) -> quintile 3 (event 29-Oct-2026). (Q1 FY27 SUE -0.04 -> Q2, event 04-Aug-2026, outside the 63-day
window; Q4 FY26 SUE not computable - EPS -31.87, missing year-ago quarter in eps_history.)
**e** pass - solvency_screen 04-Dec-2026 (FY26 consolidated): India grade not red; **S3 fired** (short-term borrowings 144 > cash 52 + 0.5 x CFO -81) and **S4 fired**
(dividends 82 > FCF -96 while debt 142 -> 173); S1 0, S2 0 (ICR 5.89x). India S5 = >= 2 of S1/S2/S4 -> 0 (the US definition incl. S3 would fire S5 - noted for the dive).
**Skips: 1** - WEL (1 earnings-call transcript on NSE).
Comparability note (L53): no scheme in the last 2 years; the FY26 loss quarter (Q4 FY26 EPS -31.87) is to be decomposed in the dive (exceptional vs operating).
Unverified items: none at selection.
