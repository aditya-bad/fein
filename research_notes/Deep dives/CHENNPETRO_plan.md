# CHENNPETRO — live deep dive #11: plan for step 2 (our own write-up), written 2026-12-02 before agy's outputs exist

Chennai Petroleum Corporation Ltd (NSE: CHENNPETRO). Stage 4 (deep dive). Unlocks: stage 5-6 card + dated calls for dd11, and the
second live test of L61's order (agy reads first, we write second) with agy's P(3x) scored as a parallel forecaster. Research, not
SEBI-registered advice.

**Step 1 (done 02-Dec-2026):** selection in `CHENNPETRO_selection/` (seed 20261208; sector "Oil, Gas & Consumable Fuels"; frame close
02-Dec-2026 from DATE1; close Rs 1,270.90, mcap ~Rs 18,925 cr - near the top of the band; 2 skips: SINDHUTRAD SUE uncomputable, DOLPHIN
no transcripts). Agy jobs queued (priority 58, Gemini; AR keep 1 + transcripts keep 6, only 4 exist):
`second-opinion-chennpetro-2026-12` (blind, L61 prompt v2: price + date, 21% base rate, fixed sweep list adapted to a refiner, no
"management avoids" unless asked on a call) and `promises-chennpetro-2026-12` (standard promises-* prompt). Results land in
`research_notes/Antigravity/queue/<id>/`.

## Step 2 starts only when both `.done.json` files exist
0. **Read agy's outputs first; do not edit them.** Spot-check 5 facts.csv rows and 5 promises.jsonl quotes against the PDFs (page refs)
   -> accuracy line; note model/effort recorded. The FY26 AR is 13 MB and text-extractable (checked 02-Dec), so no OCR expected.
   Promise ledger will be small (4 annual Q4 calls): credibility will be "under-powered" (L49) unless AR targets are added (AR mode).
1. **Protocol v1.5 checklist** (`deep_dive_protocol.md`): S2 rows; sector sensitivity for Oil, Gas & Consumable Fuels from
   `sector_sensitivity.md` + macro snapshot fields (crude, cracks/GRM, INR); consensus.py CHENNPETRO.NS (retry once); news.py +
   watchlist entry; NCLT/ICRA/CRISIL/CARE by hand; L50 table.
2. **What is special about this subject (each to a number or a dated row):**
   - **Cyclical earnings (cyclicals rule, L38).** Refining profit = GRM x throughput; Q2 FY27 SUE +1.44 (Q5). Build normalised 10-yr EPS
     (GRM per bbl by year, throughput MMT, inventory gains/losses split out), run the peak-cycle test; report trailing / core /
     normalised P/E side by side. Inventory gains are one-offs inside operating lines - separate them.
   - **Captive-subsidiary economics (L64).** IOC 51.89% (+ NIOC ~15.4%) as promoters; crude sourcing, product offtake and pricing run
     through IOC. Quantify RPT flows from the AR; read IOC's own calls/AR for how CPCL's margin is set (who keeps the spread).
     Count only promises about CPCL. Check how IOC has treated minorities in past group actions (memdb first).
   - **Capex step change: Cauvery Basin Refinery (Nagapattinam, 9 MMTPA JV).** Auditor's emphasis of matter on Note 44.1 (investment and
     funds deployed). Get project cost, CPCL's equity + funding share, timeline, debt path; worksheet capex step-change input (L64);
     ROIIC realism and payback two ways (L42).
   - **Administered/government inputs (L40, L45):** windfall/export duties, excise, retail-outlet rights (May-2025, Rs 400 cr plan),
     Navratna status (19-Jun-2026). Price calendar for any administered item.
   - **Governance (L5):** government-appointed board, recurring LODR Reg 17(1) fines; vote results net of promoter votes; NSE Reg 33
     clarifications (Q4 FY26, Q2 FY27 - read what was asked); TNPCB Rs 73.68 cr Ennore demand (NGT stay) and other contingents vs net worth.
   - **Solvency:** clean (ICR 35x FY26, debt Rs 1,964 cr) - but re-test with the JV funding added.
3. **Compare with agy (L61 scoring):** table of agy points | in our dive? | agreed / disputed / new-to-us | source page. Every agy number
   that enters a card needs our own page reference (L62/L65). Log "agy found, we missed" count.
4. **Layers L1-L7, then L8 valuation + card** (`tools/valuation/live/CHENNPETRO.json`, worksheet). Our P(3x in 5 yrs) vs 21% base rate
   AND vs agy's number, recorded as separate forecasts before any calls. State the survival-flag period (FY vs TTM).
5. **Promise ledger -> credibility:** score agy's past promises against reported numbers (hand-check a sample, L65); open promises ->
   candidate calls.
6. **Dated calls** (memdb thesis records, paper-call tags) only after steps 0-5; call horizons inside the scoreable window; then memdb
   records, session log, next_steps.
