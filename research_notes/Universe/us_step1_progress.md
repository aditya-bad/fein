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

## Update 19:18 UTC — SEC fetch DONE
- 2,772 / 2,772 CIKs fetched (submissions + reduced companyfacts), no errors, no blocks; 0.28 s/firm. ~530 MB raw in scratch
  (too big for the repo -> a compact derived quarterly CSV + price file will be committed under data_us/ at the end).
- Filter fixes found on partial data and committed: 12/16-week retail quarters (COST, KR, AZO), YTD gap fill (URI Q2),
  robust later-filing scale fix (ANET, SCHW FY2025 net income re-tagged in thousands), companyfacts-gap diagnosis
  (NEE, DUK, C, CAH: 10-Qs filed but missing from the SEC companyfacts API -> coded as data gap, not failure).
- Yahoo still running (~930 / 2,772 at 19:17 UTC; ETA ~19:50 UTC).
- 19:27 UTC: Yahoo 1,250 fetched + 374 reused (~1,624 / 2,773 incl. ^GSPC), no blocks; ETA ~19:47 UTC.

## Update 19:50 UTC — Yahoo DONE, first full run
- Yahoo: 2,198 fetched + 575 reused, 0 missing, no blocks.
- More filter fixes (committed): Nasdaq market cap where SEC has no non-dimensional share count (V, BRK) or for 20-F/40-F filers;
  API-gap test now means "no fact of any tag for a filed period"; revenue-tag-stopped and "TTM net income > TTM revenue"
  (bank/REIT partial revenue tags, e.g. CPT) coded EX_QG_NODATA, not pass/fail.
- Full funnel: 7,953 -> 2,772 fetched -> 2,770 priced -> 2,439 mcap >= $1bn -> 1,590 with 16 quarters -> 1,555 current
  -> 1,075 profit 10/12 -> 1,052 TTM profit -> **394 shortlist**.
- Compact data committed: `data_us/quarters.csv.gz` (derived quarterly rev/NI/EPS/shares from 2016), `data_us/prices.jsonl.gz`
  (last ~2,150 daily closes + splits per ticker), `data_us/candidates.csv.gz` (universe + Nasdaq/float prefilter fields).
- Next: spot check (5 + 5 vs Nasdaq.com financials), hand-written data/limits sections, final commit.
Re-run (needs the scratch fetch; ~10 s): `python3 tools/universe/us_step1_filter.py $W --compact-out research_notes/Universe/data_us`

## DONE ~20:00 UTC 12-Dec-2026 — final run
- Final funnel: 7,953 -> 2,772 (prefilter) -> 2,770 (price + shares) -> 2,439 (mcap >= $1bn) -> 1,590 (16 quarters of data)
  -> 1,555 (current) -> 1,075 (profit 10/12) -> 1,052 (TTM profit) -> **394 shortlist** (revenue >= 1.3x in 3 years).
- Spot check 10/10 vs Nasdaq.com financials: no rule decision changed (details in the .md, section 7).
- Outputs: `us_step1_shortlist_2026-12.md/.csv`, `us_step1_excluded_2026-12.csv`, `us_step1_funnel_2026-12.json`,
  `us_step1_spotcheck_2026-12.json`, `data_us/`.
- Re-run (with the scratch fetch present, ~10 s): `python3 tools/universe/us_step1_filter.py $W --compact-out research_notes/Universe/data_us`
  (hand-written sections 1, 7, 8 of the .md are preserved on re-runs). Without the scratch: re-run the three fetch commands above first.
