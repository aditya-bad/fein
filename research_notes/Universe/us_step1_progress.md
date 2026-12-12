# US step 1 universe filter — progress log (resume file)

*Claude (cloud subagent), 12-Dec-2026. Stage 1-2 (universe -> hard filters), feeds stage 4. Reading list, not advice.*
Scratch work dir: `$W = /tmp/claude-0/-home-user-fein/5b06430f-c120-564f-b9b0-6102d4d6d193/scratchpad/us1`

## Done
- 19:03 UTC: rules read (prereg_v1 quality gate, solvency_flags_us.md verdicts, results_v3 US tercile cut, lessons L14/L24/L29/L30/L54).
- 19:03 UTC: universe candidates built: `python3 tools/universe/us_step1_fetch.py cands $W`
  -> 7,953 CIKs with a current ticker (SEC company_tickers_exchange.json); 2,772 pass the prefilter
  (Nasdaq screener mcap >= $0.7bn on any ticker, or latest cover-page float >= $0.5bn); the rest = EX_MCAP_PRE.

## Running (started 19:04 UTC)
- SEC submissions + reduced companyfacts for 2,772 CIKs -> `$W/firms/<CIK>.json`, log `$W/sec.log` (3 threads, <= ~7 req/s).
- Yahoo daily closes from 2016 -> `$W/prices/<TICKER>.json`, log `$W/yahoo.log` (1.1 s/call; reuses qdip_us cache that ends 11-Dec).

## Resume commands (all resumable; cached files are skipped)
```bash
cd /home/user/fein; W=/tmp/claude-0/-home-user-fein/5b06430f-c120-564f-b9b0-6102d4d6d193/scratchpad/us1
python3 tools/universe/us_step1_fetch.py cands $W
nohup python3 tools/universe/us_step1_fetch.py sec $W --workers 3 > $W/sec.log 2>&1 &
nohup python3 tools/universe/us_step1_fetch.py yahoo $W --reuse <scratch>/qdip_us/prices > $W/yahoo.log 2>&1 &
```
If the scratchpad is gone: re-run all three (about 15 min SEC, about 45 min Yahoo).

## Update 19:12 UTC
- `tools/universe/us_step1_filter.py` written and committed; `--selftest` passes; trial run on partial data works (~5 s).
- `tools/universe/us_step1_spotcheck.py` written (second source = Nasdaq.com company financials API, quarterly + annual).
- SEC fetch ~1,100 / 2,772 (0.28 s/firm, no errors, no blocks). Yahoo ~300 / 2,772 (1.1 s/call).
- Observed: Nasdaq screener `lastsale` differs >5% from the Yahoo 11-Dec close for ~9% of names (screener snapshot date
  unknown, asOf null) -> Nasdaq is used only as a share-count tie-break and for 20-F/40-F filers' market cap.
