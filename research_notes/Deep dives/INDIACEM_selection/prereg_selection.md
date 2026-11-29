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
(appended 2026-11-29 ~04:00 UTC, after the frame and the draw; folder renamed DD10_selection -> INDIACEM_selection)
Prereg text above, up to and including the "## Frame and walk log" heading: sha256 d0180f264e35f126ef9b4e92a1243d36222ccd382e190a3877f184a6809923d3
(written ~03:25 UTC, before the frame).
**Sector (rule 1):** random.Random(20261207).choice(sorted 7) -> **Construction Materials**. 13 eligible (>= 5), so no second sector added.
**Bhavcopy (rule 2):** NSE reachable from the cloud. `sec_bhavdata_full_27112026.csv` -> HTTP 200, every row DATE1 = 27-Nov-2026 -> **frame close = 27-Nov-2026**.
Frame: 1,547 universe symbols, 1 unpriced; **807** in Rs 1,000-20,000 cr; 0 in-band names missing from industry_map.csv. Construction Materials in band: 13;
no Financial Services rows; no excluded name present. **Eligible = 13** (12 cement + RAMCOIND). Fresh random.Random(20261207).shuffle -> full order:
JKLAKSHMI, SAGCEM, NUVOCO, ORIENTCEM, PRSMJOHNSN, BIRLACORPN, RAMCOCEM, KCP, MANGLMCEM, RAMCOIND, STARCEMENT, HEIDELBERG, INDIACEM (mcaps in selection_order.json).
SUE = live_tracker.sue_for on eps_history.csv, latest quarter Q2 FY27 (qe 2026-09-30), cutpoints sue_cutpoints.json; all events within 63 trading days of 27-Nov.
Checks were run cheapest-first (d before a-c where d fails); any failure is a skip, so the order of checks does not change the subject.

| # | Symbol | Mcap Rs cr | Result | Reason |
|---|---|---|---|---|
| 1 | JKLAKSHMI | 6,562 | skip (d) | SUE -0.79 -> Q1, event 04-Nov-2026. |
| 2 | SAGCEM | 1,832 | skip (d) | SUE -0.09 -> Q2, event 30-Oct-2026. |
| 3 | NUVOCO | 12,851 | skip (b) | d: SUE +0.31 Q3 pass. **b: statutory auditor M S K A & Associates resigned mid-term 13-Jul-2026** (second term ran to the 28th AGM in 2027; reason given: their reading of the Sec 139 10-year rotation limit incl. a FY17 casual-vacancy year; Walker Chandiok appointed same day). Reason looks benign, but the written rule is mechanical -> skip. |
| 4 | ORIENTCEM | 2,628 | skip (d) | SUE -0.20 -> Q2, event 22-Oct-2026. |
| 5 | PRSMJOHNSN | 5,384 | skip (a, documents) | d: SUE +1.48 Q5 pass; b: pass (IT survey u/s 133A Oct-2025 concluded "no material impact" - a survey, not search & seizure; Ind-Ra upgrade to IND AA-/Positive 06-Aug-2026; "change in auditors" = secretarial auditor; FY26 AFR unmodified). **a: 0 earnings-call transcripts on NSE (company holds investor meets, no calls)** -> fails the L61 document rule. |
| 6 | BIRLACORPN | 6,347 | skip (d) | SUE -0.73 -> Q1, event 31-Oct-2026. |
| 7 | RAMCOCEM | 19,492 | skip (d) | SUE -0.36 -> Q2, event 05-Nov-2026. |
| 8 | KCP | 1,928 | skip (a, documents) | d: SUE +0.19 Q3 pass. **a: 0 transcripts, no analyst calls in 79 NSE announcements (27-Nov-2024 -> 28-Nov-2026).** |
| 9 | MANGLMCEM | 2,429 | skip (d) | SUE -0.63 -> Q1, event 03-Nov-2026. |
| 10 | RAMCOIND | 2,739 | skip (a, documents) | d: SUE +0.45 Q4 pass. **a: 0 transcripts / analyst-call rows in 117 announcements.** |
| 11 | STARCEMENT | 7,139 | skip (d) | SUE -0.61 -> Q2, event 06-Nov-2026. |
| 12 | HEIDELBERG | 2,697 | skip (d) | SUE -0.51 -> Q2, event 29-Oct-2026. |
| 13 | **INDIACEM** (The India Cements Ltd; subsidiary of UltraTech Cement; map: Construction Materials / Cement & Cement Products; BSE 530005) | 9,695 (close Rs 312.85, 27-Nov-2026) | **SUBJECT** | see below |

INDIACEM checks: **a** pass - 172 NSE announcements (27-Nov-2024 -> 28-Nov-2026): the only scheme is the amalgamation of 4 wholly owned subsidiaries INTO India Cements
(NCLT Chennai, effective 28-Mar-2026; listed entity survives); UltraTech open offer (Feb-2025) and OFS (Aug-2025, to reach 75% MPS) are done, no delisting or
pending scheme; Q2 FY27 integrated XBRL filed 17-Oct-2026; FY26 annual report (17-Jul-2026) + 16 transcript rows on NSE. Watch: postal ballot (result 27-Nov-2026)
to move the registered office from Tamil Nadu to Maharashtra - not a scheme, but a possible step toward a merger into UltraTech; a merger announced inside the horizon
would still take months to sanction (goes into the tails, and into scoreability for any call past mid-2027).
**b** pass, with ONE judgment call logged: (i) PMLA provisional attachment of Rs 120.34 cr of assets (25-Feb-2015, pre-UltraTech era, under appeal); auditors' FY26
report: "Without qualifying our opinion, we draw attention to..." = emphasis of matter, unmodified opinion (AFR 25-Apr-2026). The written rule names "ED action ...
for fraud" with no window; read here as NOT met (11 years old, before the current promoter, a money-laundering attachment in a third-party bribery case, not a fraud
finding on the company's accounts; the rule's other items use 2-year windows). If the caller reads it the other way, INDIACEM is struck and the frame is exhausted
(13/13 walked); the prereg has no exhaustion rule, so a dated addendum would be needed (suggest: next sector in sorted order, Power, same seed).
(ii) CCI penalty Rs 187.48 cr (2016, under appeal at NCLAT) and a 2025 CCI news item ("no finding at this stage") - competition, not fraud. GST/mining demand notices,
RBI FEMA compounding (delayed filing, 15-May-2026) - operating/legal items for the tails. CARE reaffirmed ratings 25-Jun-2026 (parent-backed). No auditor resignation.
**c** pass - NSE pledge API returned 0 rows (all companies) from the cloud; SHP XBRL 30-Sep-2026: promoter (UltraTech) 75.00%, 232,416,830 shares, pledged = false,
NDU = false, other encumbrance = false.
**d** pass - Q2 FY27 SUE +0.01 -> quintile 3 (event 17-Oct-2026).
**e** pass (India grade blank) - solvency_screen 29-Nov-2026, FY26 consolidated: S2 fired (ICR 0.97x, EBIT 96 / interest 99 cr) and S3 fired (ST borrowings 327 >
cash 61 + 0.5 x CFO -27); India S5 uses S1/S2/S4 only -> not red; the US definition (incl. S3) WOULD be red. Graded flag for the dive: parent support is the whole
solvency case. Net worth Rs 10,124 cr, debt Rs 1,305 cr.
**Skips: 12** - 8 PEAD avoid window (JKLAKSHMI, SAGCEM, ORIENTCEM, BIRLACORPN, RAMCOCEM, MANGLMCEM, STARCEMENT, HEIDELBERG); 1 mid-term auditor
resignation (NUVOCO); 3 no earnings-call transcripts (PRSMJOHNSN, KCP, RAMCOIND).
Comparability note (L53): no > 50%-of-revenue scheme (subsidiary amalgamation is small), so not "not comparable" by the rule; BUT control changed Dec-2024 and since
FY26 all sales route through UltraTech (CARE 25-Jun-2026: 100% brand migration) - own pre-FY26 margins, P/E band and PEAD history describe a different business
model. Treat own history as context only; peers + UltraTech-era quarters carry the dive.
Pi to confirm (not blocking): nothing required; optional - NSE pledge API retry; NCLT/ICRA/CRISIL hand checks per protocol line 6 at dive time.

## Ruling (cloud lead, 29-Nov-2026, before any analysis or agy output)
Governance check on the 2015 PMLA attachment (₹120.34 cr, under appeal): **not met** as a disqualifier. Reasons: 11 years old,
predates the current owner (UltraTech), no fraud finding on the accounts, auditors only draw attention (opinion unmodified).
It becomes a soft flag the dive must cover (status of the appeal, any exposure). Comparability: pre-FY26 own history = context only
(L53-style "not comparable"); dated calls must resolve before any possible merger into UltraTech (scoreability).
