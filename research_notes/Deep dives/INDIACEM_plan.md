# INDIACEM — live deep dive #10: plan for step 2 (our own write-up), written 2026-11-29 before agy's outputs exist

Stage 4 (deep dive), backlog #12. Unlocks: stage 5-6 card + dated calls for dd10, and the first live test of L61's order
(agy reads first, we write second) with agy's P(3x) scored as a parallel forecaster. Research, not SEBI-registered advice.

**Step 1 (done 29-Nov-2026):** selection in `INDIACEM_selection/` (seed 20261207, Construction Materials, frame close 27-Nov-2026,
close Rs 312.85, mcap ~Rs 9,695 cr; 12 skips logged; one judgment call on rule b - the 2015 PMLA attachment - flagged for the caller).
Agy jobs queued (priority 58, Gemini; AR keep 1 + transcripts keep 6):
`second-opinion-indiacem-2026-11` (blind, sweep list, 21% base rate, no "management avoids" unless asked on a call) and
`promises-indiacem-2026-11` (promise ledger, standard promises-* prompt). Results land in `research_notes/Antigravity/queue/<id>/`.

## Step 2 starts only when both `.done.json` files exist
0. **Read agy's outputs first; do not edit them.** Spot-check 5 facts.csv rows and 5 promises.jsonl quotes against the PDFs
   (page refs) -> accuracy line. Note the model/effort agy recorded. If the AR fetch was short or image-only (the FY26 file is 2.3 MB),
   ask the Pi for OCR before relying on AR claims (UTTAMSUGAR v4 precedent).
1. **Protocol v1.5 checklist** (`deep_dive_protocol.md`): S2 rows; sector sensitivity for cement copied from `sector_sensitivity.md`
   (+ macro snapshot fields); consensus.py INDIACEM.NS (retry once); news.py + watchlist entry; NCLT/ICRA/CRISIL/CARE by hand; L50 table.
2. **What is special about this subject (write these up, each to a number or a dated row):**
   - **Captive subsidiary economics.** Since FY26 all sales route through UltraTech (CARE 25-Jun-2026). Revenue, margin and cash now
     depend on transfer pricing set by the 75% parent. Quantify RPT sales/purchases/brand fees from the AR; ask: who captures the
     synergy, minority or parent?
   - **Merger optionality vs. scoreability.** Registered-office move TN -> Maharashtra (postal ballot result 27-Nov-2026). Base-rate
     the swap ratio question (how UltraTech has treated minorities in past mergers - memdb search first), and keep every call's resolution
     date inside what the entity will survive.
   - **Solvency flag:** ICR 0.97x FY26, US-definition S5 red; parent support is the case - test it (guarantees, ICDs, CP backing).
   - **Comparability:** pre-FY26 own history = different business model; peers (Construction Materials frame names) + UltraTech-era quarters only.
   - **Legacy legal tails:** PMLA attachment Rs 120.34 cr (2015), CCI penalty Rs 187.48 cr, GST and mining demands - sum vs net worth.
3. **Compare with agy (L61 scoring):** table of agy points | in our dive? | agreed / disputed / new-to-us | source page. Every agy number
   that enters a card needs our own page reference (L62). Log "agy found, we missed" count.
4. **Layers L1-L7, then L8 valuation + card** (`tools/valuation/live/INDIACEM.json`, worksheet). Our P(3x in 5 yrs) vs 21% base rate
   AND vs agy's number, both recorded as separate forecasts before any calls.
5. **Promise ledger -> credibility:** score agy's past promises against reported numbers (cohort method); open promises -> candidate calls.
6. **Dated calls** (memdb thesis records, paper-call tags) only after steps 0-5; then memdb records, session log, next_steps.
