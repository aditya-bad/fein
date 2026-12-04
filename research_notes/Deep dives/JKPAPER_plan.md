# JKPAPER — live deep dive #12: plan for step 2 (our own write-up), written 2026-12-04 before agy's outputs exist

JK Paper Ltd (NSE: JKPAPER, BSE 532162). Stage 4 (deep dive). Unlocks: stage 5-6 card + dated calls for dd12, a first live dive in
a new sector (Forest Materials / paper), and the third live test of L61's order (agy reads first, we write second) with agy's P(3x)
scored as a parallel forecaster. Research, not SEBI-registered advice.

**Step 1 (done 04-Dec-2026):** selection in `JKPAPER_selection/` (seed 20261209; sector set = 14 uncovered map sectors -> Forest
Materials; frame close 02-Dec-2026 from DATE1; close Rs 354.20, mcap ~Rs 6,422 cr; 2 skips: ANDHRAPAP and SESHAPAPER, no earnings-call
transcripts on NSE - SESHAPAPER's 3 rows are AGM transcripts). NSE API refused the cloud on 03-Dec; NSE checks were run on the Pi
(pi_nse_checks/). Agy jobs queued at priority 40 (the queue's current level; they run after/among the 46 pending promise jobs,
expected ~15-17 h at ~3 jobs/h): `second-opinion-jkpaper-2026-12` (blind, L61 prompt v2 + L68 "flag contradictions, don't judge
them" + "list anything filed after the AR"; sweep adapted to a paper maker) and `promises-jkpaper-2026-12` (prompt v2, L67).
Results land in `research_notes/Antigravity/queue/<id>/`.

## Step 2 starts only when both `.done.json` files exist
0. **Read agy's outputs first; do not edit them.** Spot-check 5 facts.csv rows and 5 promises.jsonl quotes against the PDFs (page
   refs) -> accuracy line; note model/effort. Which FY26 AR did agy get - New (06-Aug, 9.7 MB) or Revised (12-Aug, 4.0 MB)? Find
   what the revision changed. Transcripts stop at May-2024 (5 on NSE: Aug-2017, May/Aug-2022, May-2023, May-2024): the promise
   ledger covers FY22-FY24 guidance - good for scoring delivery (FY25-FY27 actuals exist), useless for current guidance. Find out why
   transcripts stopped (calls stopped, or only not filed?) - investor-presentation/results-release text is the fallback.
1. **Protocol v1.5 checklist** (`deep_dive_protocol.md`): S2 rows; no sector-sensitivity entry for paper yet -> write one in
   `sector_sensitivity.md` (pulp/wood/bamboo cost, coal/energy, imports + anti-dumping/safeguard duties, realisation per tonne, INR);
   consensus.py JKPAPER.NS (Yahoo fallback, L68); news.py + watchlist entry; NCLT/ICRA/CRISIL/CARE by hand; L50 table.
2. **What is special about this subject (each to a number or a dated row):**
   - **Cyclical prices (cyclicals rule, L38/L68).** Paper realisations peaked FY23 and fell after (check in our own data). Build
     normalised 10-yr EPS (realisation/t x volume, cost/t, wood/pulp cost), run the peak-cycle test; trailing / core / normalised P/E
     side by side; separate one-offs inside operating lines (L44/L68).
   - **The Mar-2026 composite scheme (L53).** JK Paper absorbed 3 packaging subsidiaries + Enviro Tech Ventures; 1.19 cr new shares
     (+7.0%) went to ETVL's shareholders. Who were they (promoter group?), what swap ratio, what did JK Paper get (ETVL net worth Rs 298 cr,
     turnover Rs 13 cr in H1 FY25), and was it fair to minorities? Consolidated history comparable; standalone not; per-share history
     must carry the 7% dilution.
   - **Capex and acquisitions (L64 capex step-change input).** Packaging acquisitions (Horizon, Securipax, Manipal), the 05-Feb-2026
     Reg 30 "project" disclosure, any new pulp/paper line: cost, funding, ROIIC realism, payback two ways (L42). Worksheet v1.4
     eps_path / capex_step.
   - **Solvency:** not red but S3 fired (short-term borrowings > cash + 0.5 x CFO) and ICR 2.62x FY26 - check debt maturities, the
     CP programme (Rs 250 cr), and whether ICR falls further at the cycle low.
   - **Governance (L5):** independent director resigned 27-Jul-2026 (read the reason letter), CS resigned Jun-2026, secretarial auditor
     resigned after 1 year of a 5-year term; revised AR; JK Organisation group cross-holdings and related-party flows; votes net of
     promoter votes; statutory audit opinions FY25/FY26.
3. **Compare with agy (L61 scoring):** table of agy points | in our dive? | agreed / disputed / new-to-us | source page. Every agy number
   that enters a card needs our own page reference (L62/L65). Log the "agy found, we missed" count. Agy is blind to anything filed after
   the AR - we cover Q1/Q2 FY27 results, the ID resignation and votes ourselves (L64).
4. **Layers L1-L7, then L8 valuation + card** (`tools/valuation/live/JKPAPER.json`, worksheet v1.4). Our P(3x in 5 yrs) vs the 21% base
   rate AND vs agy's number, recorded as separate forecasts before any calls. State the survival-flag period (FY vs TTM).
5. **Promise ledger -> credibility:** score agy's FY22-FY24 promises against reported FY23-FY26 numbers (hand-check a sample, L65).
6. **Dated calls** (memdb thesis records, paper-call tags) only after steps 0-5; horizons inside the scoreable window; then memdb
   records, session log, next_steps.
