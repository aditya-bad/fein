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
