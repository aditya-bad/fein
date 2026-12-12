# FEIN universe tools

| File | Job |
|---|---|
| `industry_map.py` | Cached NSE/BSE 4-level industry map (macro > sector > industry > basic industry) for every symbol in `research_notes/Backtests/india_pead_live/universe.csv` → `industry_map.csv` next to it (symbol, industry, sector, source, as_of, + macro, basic_industry, isin, bse_code). Source order: NSE quote-equity `industryInfo` (bot-protected; probed once per run, skipped when refused), BSE `ComHeadernew` (same classification), screener.in breadcrumb. Resumable (the CSV is the state), `--retry-misses`, `--limit N`, `--selftest` (offline). ~1.5 s per symbol per host; full universe ≈ 45–60 min. Built for sector frames (L40: NSE index lists left 60% of the band unclassified). |
| `step1_filter.py` | Step 1 screen (stages 1-2): the 1,547 universe through FEIN's tested warning signs (pledge >50% out, PEAD WAIT, pledge 25-50% / ICR<1.5 starter-size flags, cheap-vs-own-P/E warning) and the quality-dip quality gate; funnel + reason code per company. Output `research_notes/Universe/step1_*`. Offline; `--selftest`. |
| `step1_repair.py` | Fills holes in the NSE quarterly cache (later re-filings, FY-9M, H-Q) for the quality gate; polite NSE pacing, stops on blocks. |
| `step1_spotcheck.py` | Seeded sample of shortlisted/excluded rows compared with screener.in's public page. |
| `dead_companies.py` | One snapshot of Indian listed companies that failed or left the market: IBBI CIRP and liquidation public announcements (with CIN), IBBI's mirror of NCLT orders, NSE delisted/suspended archive CSVs, BSE delisted/suspended scrip lists (ISIN). IBBI rows are mapped to BSE code / ISIN / NSE symbol by normalised name. Output: `research_notes/Universe/india_dead_companies_<date>.csv`. |

Standard library plus system `curl`; BSE calls go through `tools/detectors/fein_common.py` (`curl --http2`).
About 12 requests plus one per NCLT page, at least 1.5 s apart.

```bash
python3 dead_companies.py                    # all sources, 5 pages of NCLT orders (~1 min)
python3 dead_companies.py --nclt-pages 0     # skip NCLT orders
python3 dead_companies.py --all-ibbi         # keep unlisted IBBI debtors too (12k+ rows)
```

What each source holds, what is missing (dates on BSE lists, CIRP outcomes, renamed companies) and how it feeds
the survivorship-free Indian solvency re-test: `research_notes/Universe/india_dead_companies_probe.md`.
Research data, not SEBI-registered advice.
