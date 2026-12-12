# Step 1 universe filter — progress log (resume file)

*Claude (cloud subagent), 12-Dec-2026. Stage 1-2 (universe -> hard filters), feeds stage 4. Reading list, not advice.*

## Done
- Setup: rules and data sources read; script `tools/universe/step1_filter.py` written, `--selftest` passes.
- Quarterly results: NO new NSE fetching needed. The PEAD v2 cache (NSE XBRL, both bases, revenue + profit + EPS,
  quarters to Sep-2026, fetched 21-Nov-2026) covers all 1,547 universe symbols. Copied (minified) to
  `research_notes/Universe/data/nse_results/<SYM>.json` so it survives a container restart.

## Running
- Yahoo 1-month price refresh (to bring prices from 27-Nov to 11-Dec-2026):
  `scratchpad/step1/fetch_px.py`, output `scratchpad/step1/prices/`, log `scratchpad/step1/fetch_px.log` (resumable: skips files present).

## Resume commands
```bash
cd /home/user/fein
# (optional) price refresh, resumable:
python3 <scratch>/step1/fetch_px.py research_notes/Backtests/india_pead_live/universe.csv <scratch>/step1/prices
python3 tools/universe/step1_filter.py --asof 2026-12-12 --v2 research_notes/Universe/data \
    --px-fresh <scratch>/step1/prices --out-dir research_notes/Universe --tag 2026-12
```
(`--v2 DIR` reads `DIR/results/<SYM>.json`; the repo copy lives at `research_notes/Universe/data/nse_results/`, see note below.)

## Update 12-Dec-2026 ~18:15 UTC — first dry run and hole repair
- Dry run on 27-Nov prices: 1,547 -> 1,050 (mcap >= Rs 1,000 cr) -> 1,024 (pledge <= 50%) -> 762 with 16 quarters of data
  -> 409 pass the quality gate. 262 dropped for missing data: mostly ONE empty quarter in the v2 cache (the first filing of
  that quarter had only a half-year/full-year context or no profit tag; a later re-filing has it), plus banks (no XBRL rows)
  and companies listed < 3.5 years.
- `tools/universe/step1_repair.py` re-reads the NSE filings for those holes (later re-filing, else FY-9M / half-year minus
  the other quarter, with a plausibility check). Running in background over 282 symbols:
  log `scratchpad/step1/repair.log`, output `research_notes/Universe/data/nse_repair/<SYM>.json` (resumable).
  Resume: `python3 tools/universe/step1_repair.py --syms-file <scratch>/step1/repair_syms.txt`
- Prices: 1-month Yahoo refresh via curl (`scratchpad/step1/fetch_px2.sh`, log `fetch_px.log`), resumable.

## Update ~18:40 UTC — share-count fix, spot-check tool
- Bug found by the spot check: JSW Dulux market cap 10x low (10:1 split in Oct-2026 after the Sep-2026 shareholding count).
  Fix: share count = median of (NSE pledge snapshot, latest filing paid-up/face, universe.csv), each split-adjusted after
  its own date; where they disagree by > 1.3x (27 names) the candidate closest to screener's cached market cap is used.
- `tools/universe/step1_spotcheck.py` compares rows with screener's public page (cached 06-Dec-2026 by the solvency screen).
- Interim dry-run funnel (repair ~20% done): 1,547 -> 1,050 -> 1,026 -> 793 data -> 428 shortlist.
