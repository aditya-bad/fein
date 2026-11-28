# Lender FY2016 data via Antigravity (task cloud-20261128-2040-12 / 2216-15; 28-29 Nov 2026, Pi)

For L58 (lender blow-up signals). Stage 2/3 data. Research, not SEBI-registered advice. **Blind:** neither agy nor the Pi
was shown outcomes; the 15 lenders are the cloud's seeded random draw (seed 20261128).

- **Documents:** FY2015-16 annual report of each lender (BSE annual-report list, Year=2016; URL in the CSV `source_url`),
  pdftotext -layout with `=== PAGE n ===` markers. All 15 found; none missing. ARs are not copied here (1-2 MB each).
- **Model:** Gemini 4 Neon (High) (`--model gemini-4-neon-high`), one run per lender, sandbox, grep-only allow
  (`run_lenders.sh`). The first pass ran in the wrong working directory (my bug), so agy reported "file not found" for every
  value and invented nothing. Re-run with the fix; Ujjivan and Sundaram Finance were finished after the Gemini reset (02:50).
- **Fields (as at 31-Mar-2016):** GNPA %, NNPA %, CRAR %, Tier-1 % (or CET1), credit cost % (with the raw numbers used),
  ALM liabilities < 1 yr, liquid assets / assets < 1 yr, CP share of borrowings, top-20 concentration, restructured %;
  each with page + snippet + note, or "not in document".
- **Result:** 137/150 values filled. Most gaps are CP share for banks (they mostly have none) and restructured % for 2 NBFCs.
- **Pi auto-check** (`*_check` column): snippet verbatim in the AR text 80/136; snippet on the cited page +-1 98/136.
  Misses are mostly pdftotext two-column interleaving and table cells re-flowed into prose. **Values themselves were NOT
  hand-verified**: the cloud verifies a sample (B2). Treat ratios that agy computed (credit cost, CP share) with extra care: the raw
  numbers it used are in each note.
- Files: `lenders_FY2016_agy.csv` (one row per lender), `raw/<lender>.json` (agy output), `_stats.txt`, `run_lenders.sh`.
