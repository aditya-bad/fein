# Live deep dive #14 — selection rules, written 2026-12-06 ~17:46 UTC (23:16 IST) BEFORE the frame was built or any candidate name/ratio was seen

(This folder is renamed to `<TICKER>_selection/` after the draw; the text above the "Frame and walk log" heading is not edited
after it was written. Its sha256 is recorded in the walk log below that heading.) Stage 4 (deep dive), step 1 of 2. Template:
SYMPHONY_selection/prereg_selection.md (dd13), same rules with a new seed, Consumer Durables (SYMPHONY) added to the covered sectors
and SYMPHONY to the exclusions, and 05-Dec-2026 added to the front of the bhavcopy date list. Unlocks: step 2 (the full dive:
write-up, worksheet, card, promise ledger, dated calls) and the 14th live card for the stage-7 scoreboard.

Task rule (from caller, 06-Dec-2026): the Pi is down; the whole dive is done in the cloud. New seed 20261223; sector set = map sectors
not yet dived live (Consumer Durables now excluded too); same band/frame rules; frame = the latest NSE bhavcopy close available from
the cloud (05-Dec, then 04-Dec back to 01-Dec). **No workaround of any NSE block** (an earlier cookie workaround was denied by the
permission system): only the repo's own tools/nse_fetch.py, tools/bse_fetch.py and tools/detectors code as they are. Universe =
research_notes/Backtests/india_pead_live/universe.csv joined to industry_map.csv; India; mcap Rs 1,000-20,000 cr. Need >= 1 annual
report and >= 2 earnings-call transcripts.

Seen before writing (disclosed): SYMPHONY_selection/prereg_selection.md in full (incl. its walk log: Consumer Durables order WEL,
SYMPHONY, TTKPRESTIG, CROMPTON, STOVEKRAFT, LAOPALA ...); the first ~1,500 characters of SYMPHONY_selection/selection_order.json (the
13-sector list, its `excluded_present` list and the first ~33 alphabetical Consumer Durables eligible symbols — that sector is now
excluded). I did NOT read that file's seed-20261216 rule-7 queue for the other 12 sectors. Earlier selection_order files (dd12) list
seed-20261209 queues whose first lines a previous session read (MASTEK, SAKSOFT, DBCORP, IMFA, GIPCL, CESC, ...); I have not opened
them this session. The seed-20261223 order cannot be inferred from any of these. memory/lessons.md and memory/next_steps.md (tail)
mention names in some candidate sectors only as news/screen items (e.g. SEPC, ORIENTPPR); no mcaps, ratios, PEAD values or filings of
any candidate were looked at. industry_map row of SYMPHONY only.

## Operational definitions (fixed now)
1. **Sector set (mechanical, not hand-picked).** S = sorted(set of non-empty stripped industry_map `sector` values) MINUS the
   sectors of the prior India live subjects as the map records them: Capital Goods (SUNFLAG, HARSHA), Automobile and Auto
   Components (AUTOAXLES), Healthcare (INDRAMEDCO, VIYASH), Financial Services (UTKARSHBNK), Chemicals (SHK), Fast Moving Consumer
   Goods (UTTAMSUGAR), Construction Materials (INDIACEM), "Oil, Gas & Consumable Fuels" (CHENNPETRO), Forest Materials (JKPAPER),
   **Consumer Durables (SYMPHONY)**. Values whose map rows are all Financial Services by `macro` are also dropped. Expected: 12
   sectors. Sector choice = `random.Random(20261223).choice(S)`. If the chosen sector has < 5 eligible names after rules 2-4, add the
   next sector in S (wrapping) until >= 5; log it.
2. **Latest bhavcopy close.** Fetch NSE `products/content/sec_bhavdata_full_DDMMYYYY.csv` from nsearchives.nseindia.com with the repo's
   tools/detectors/fein_common.http_get (as_text) for 05-Dec-2026, then 04-Dec, 03-Dec, 02-Dec, 01-Dec; first file with > 500 data
   rows wins. **Frame close date = the DATE1 column** (L42), not the file name. Series EQ/BE/BZ, CLOSE_PRICE. Mcap = universe.csv
   shares x close / 1e7 (Rs cr); keep 1,000 <= mcap <= 20,000. Unpriced symbols dropped (counted). If NSE refuses the cloud for all
   five, STOP and report (no other price source for the frame; no workaround).
3. **Sector join.** Keep rows whose industry_map `sector` (stripped) equals the chosen value exactly. In-band symbols absent from the
   map are dropped (counted).
4. **Exclusions.** Any `sector` or `macro` = `Financial Services`. Prior live subjects SUNFLAG, AUTOAXLES, INDRAMEDCO, UTKARSHBNK,
   HARSHA, SHK, UTTAMSUGAR, VIYASH, INDIACEM, CHENNPETRO, JKPAPER, **SYMPHONY**; practice/dry-run CUMMINSIND, VMM, FEDERALBNK, FIVE;
   promise forward-test cohort 1 (JASH, KIRLOSBROS, RISHABH, ANUP, NEOGEN, GALAXYSURF, YASHO, TATVA, KRSNAA, ORCHPHARMA, SYNGENE,
   SHILPAMED) and cohort 2 (SUPRAJIT, GREENLAM, LANDMARK, SFL, RATEGAIN, INTELLECT); promise-pilot ledger names KPIL, SKIPPER, KEC,
   UNIPARTS, SANSERA, SONACOMS, HAPPYFORGE, ENDURANCE, PERSISTENT, COFORGE, MPHASIS, KPITTECH; GULFPETRO, REPRO (c2 exclusion list).
5. **Draw.** Eligible list (all sectors added under rule 1 or rule 7, pooled) sorted alphabetically by symbol; order = copy; a FRESH
   `random.Random(20261223).shuffle(order)` (separate instance from rule 1). Walk in that order.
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
   skipping sectors already used), build its eligible list under rules 2-4, shuffle it with a fresh `random.Random(20261223)`, and walk
   it the same way, appended after the walked names. Repeat until a subject is found or all sectors in S are used; if all are used,
   stop and report (no hand pick).
8. **Dive deviations fixed in advance (caller):** Pi down -> agy does not read first; L61 order broken; no agy job queued for dd14.
   Starting price for every dated call = the latest available close on the day the calls are written (two sources). Card v1.5 is
   run as coded (frozen), without --with-worksheet. L72/L74: contested approvals are a reading-habit note, not a score.

## Frame and walk log
(appended 2026-12-06 ~17:55 UTC, after the frame, the draw and the checks; folder renamed dd14_selection -> PGIL_selection)
Prereg text above, up to and including the "## Frame and walk log" heading: sha256 623f38c840b69f50815ff34be85e116757ffcb25130551696f690e150dc74bcd
(committed and pushed as 88f1671 at 17:46:26 UTC BEFORE the frame was built; hash re-checked before this append). Draw script: session scratchpad
`dd14/scripts/draw.py` (full output in selection_order.json, incl. the unused rule-7 queue for the other 11 sectors).
**Sector set (rule 1):** 12 map sectors after removing the 10 covered ones: Construction, Consumer Services, Diversified, Information Technology,
"Media, Entertainment & Publication", Metals & Mining, Power, Realty, Services, Telecommunication, Textiles, Utilities. random.Random(20261223).choice ->
**Textiles**. 35 eligible (>= 5, no second sector).
**Bhavcopy (rule 2):** `sec_bhavdata_full_05122026.csv` -> HTTP 404 (05-Dec-2026 is a Saturday, no session); `sec_bhavdata_full_04122026.csv` fetched from
the cloud with fein_common.http_get (3,563 rows); every row DATE1 = 04-Dec-2026 -> **frame close = 04-Dec-2026** (same file as dd13). Frame: 1,547 universe
symbols, 1 unpriced (LAL); **811** in Rs 1,000-20,000 cr; 0 in-band names missing from the map; 35 excluded names present in the band (none in Textiles;
list in selection_order.json `excluded_present`).
Fresh random.Random(20261223).shuffle -> order starts: PGIL, LUXIND, SPAL, KKCL, FAZE3Q, SPORTKING, GHCLTEXTIL, SBC, ... (35 names).
**NSE access:** tools/nse_fetch.py (unchanged) answered 200 from the cloud on 06-Dec-2026 ~17:47 UTC for transcripts, annual_reports, announcements,
pledge, shareholding and the SHP XBRL; the rule-6a NSE-unreachable fallback was NOT needed. No workaround of any kind was used. Raw output in nse_checks/.

| # | Symbol | Mcap Rs cr | Result | Reason |
|---|---|---|---|---|
| 1 | **PGIL** (Pearl Global Industries Ltd; Seth family, Gurugram; map: Textiles / Garments & Apparels; BSE 532808) | 6,971 by rule 2 (universe shares 46,184,200 x close Rs 1,509.40, 04-Dec-2026) | **SUBJECT** | see below |

PGIL checks: **a** pass - 197 NSE announcements 04-Dec-2024 -> 04-Dec-2026: no scheme, merger, delisting, open offer or NCLT/IBC item. Corporate actions:
1:1 bonus (board 05-Aug-2026, postal ballot results 07-Sep-2026, Yahoo split event 11-Sep-2026, allotment committee 15-Sep-2026), ESOP allotments, new
subsidiaries (Singapore Mar-2026, Vietnam Oct-2026), +9.99% of PT Pinnacle Apparels bought from the minority (May-2026). Q2 FY27 in eps_history (event
05-Nov-2026). **FY26 AR on NSE (25-Jun-2026)**, 16 ARs; **20 transcript filings** (Aug-2022 -> Q2 FY27 16-Nov-2026; one of them, 01-Oct-2026, is an
analyst/investor meet, the rest earnings calls).
**b** pass - no forensic audit, SEBI/ED/SFIO, search, default or INC item. "Change in Auditors" 20-May-2025 = appointment of RSM & Co. as **secretarial**
auditor for 5 years (not a statutory-auditor resignation). Credit rating 28-Jan-2026 = **upgrade** ICRA A (Stable)/A1 -> A+ (Stable)/A1+. Soft items for
the dive: NSE clarification 05-Mar-2025 (Q3 FY25 results "not as per Schedule III format", company replied); Reg-32 deviation statement + monitoring-agency
reports (QIP proceeds); 3 independent-director exits (Dec-2024, Mar-2025, Jun-2026) and a whole-time director resignation (Jun-2026); exchange price/volume
queries (Feb-2026, Jun-2026). Audit opinions FY25/FY26 to read in the dive.
**c** pass - NSE pledge API returned 0 rows; SHP XBRL 30-Sep-2026: promoter & group 59.91%, all promoter encumbrance flags false (pledged / NDU / other).
**d** pass - Q2 FY27 SUE **+3.32** (consolidated, 8 prior changes, Yahoo split factors 2024-01-05 x2 and 2026-09-11 x2 applied by live_tracker.sue_for)
-> quintile 5 (event 05-Nov-2026). Q1 FY27 SUE +2.45 (Q5), Q4 FY26 +1.04 (Q4).
**e** pass - solvency_screen 06-Dec-2026 (FY26 consolidated, Rs cr): grade blank (not red), 0 flags; net worth 1,460, ICR 3.52x, short-term borrowings 584
< cash 747 + 0.5 x CFO 398; dividends 60 < FCF 208.
**Skips: 0.** Subject = first name walked.
Frame-data note (not a deviation; rule 2 was applied as written): universe.csv shares for PGIL (46,184,200) pre-date the Sep-2026 1:1 bonus while the
04-Dec close is post-bonus, so the rule-2 mcap (Rs 6,971 cr) is about half the true mcap (~92.38m shares -> ~Rs 13,944 cr). Both are inside the band, so
eligibility is unchanged. The dive uses the true post-bonus share count. Seen after the draw: memdb has PGIL only as a one-line rejection in the
19-Nov-2026 idea pipeline (weak-rupee exporters theme: "borrowings 463 -> 1,218").
Comparability note (L53): no scheme in the last 2 years; the bonus halves per-share history (adjust all EPS/DPS by 2, and by 4 before Jan-2024).
Unverified items: none at selection.
