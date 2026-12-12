# US step 1 shortlist (2026-12): US-listed SEC filers through FEIN's tested checks + the quality gate

*Run 2026-12-12 by Claude (cloud subagent). Roadmap stages 1-2 (universe -> hard filters); feeds stage 4 (deep dives).*
*This is a READING LIST for later study, not buy advice and not SEBI- or SEC-registered advice. Passing these filters says the
company is not obviously broken by our tested rules; it says nothing about price or edge (L1, L73).*

Code: `tools/universe/us_step1_fetch.py` (data), `tools/universe/us_step1_filter.py` (rules), `tools/universe/us_step1_spotcheck.py`.
Files: `us_step1_shortlist_2026-12.csv`, `us_step1_excluded_2026-12.csv` (reason + every failed check), `us_step1_funnel_2026-12.json`,
`data_us/` (compact quarterly data + prices for audit/re-use). Mirrors the India step 1 (`step1_shortlist_2026-12.md`).

## 1. Data and how fresh it is

| Source | As of | Notes |
|---|---|---|
| Universe | SEC `company_tickers_exchange.json`, fetched 12-Dec-2026 | 10,338 tickers, 7,953 CIKs (NYSE 3,245, Nasdaq 4,336, OTC 2,550 tickers, other); one row per CIK, primary = first-listed ticker |
| Prefilter | Nasdaq screener (all NYSE/Nasdaq/AMEX listings, 7,324 rows), fetched 12-Dec-2026, snapshot date not stated; SEC frames dei/EntityPublicFloat CY2025Q3I-CY2026Q3I | 2,772 CIKs fetched |
| Quarterly results (revenue, net income, diluted EPS, diluted shares) | SEC companyfacts, fetched 12-Dec-2026 19:04-19:17 UTC; latest quarter on the shortlist: Sep-2026 342, Oct-2026 39, Aug 7, Jul 4, Nov 1, Jun 1 | first-filed value per period, derived Q4 = FY - 9M, unit fixes (quality_dip_us/s3_quarters.py plus the deviations in section 7) |
| Solvency (S1-S5, interest cover) | latest 10-K filed within 15 months (mostly FY2025) | solvency_us/s3_flags.py definitions; not computed for SIC 6000-6799 and 4900-4999 (untested there) |
| Restatements | SEC submissions, recent block (8-K item 4.02 since Dec-2021) | coverage starts 2019 or later for very active filers (`filings_from` column) |
| Prices | Yahoo daily, split-adjusted; last close 11-Dec-2026 for 2,769 of 2,772 | 575 files reused from the 12-Dec quality-dip cache, 2,198 fetched 12-Dec-2026 |
| P/E vs own history | daily close / TTM diluted EPS known before the day, 5 years to 11-Dec-2026 | needs >= 3 years of positive-TTM days; known for 359 of 394 |
| Channel z | 2,000 daily bars | known for 349 of 394 (the rest have < 2,000 bars, i.e. listed after ~Jan-2019) |

## 2. Rules used (only rules FEIN has already tested, unless marked)

| Step | Rule | Kind | Source (tested where?) |
|---|---|---|---|
| Universe | Every SEC filer in company_tickers_exchange.json (current ticker), one row per CIK, primary = first-listed ticker | universe | task definition |
| Prefilter | Fetched only if Nasdaq screener mcap >= $0.7bn on any ticker or latest cover-page public float >= $0.5bn | exclude (EX_MCAP_PRE) | impl, to avoid fetching ~5,000 small filers; a margin below the $1bn floor |
| Size | Market cap >= $1bn: Yahoo close 11-Dec-2026 x latest cover-page shares (split-adjusted to today); weighted diluted shares if cover is missing or outside 0.6-3x of them (quality_dip_us s4 rule); if the two disagree > 1.3x, the one closest to Nasdaq's market cap; 20-F/40-F filers use Nasdaq's market cap (ADR ratios) | exclude | task band; same share method as the US quality-dip backtest |
| Quality gate | 16 consecutive quarters with revenue and net income in SEC XBRL (first-filed values, derived Q4, unit fixes: quality_dip_us/s3_quarters.py) | exclude if missing (EX_QG_NODATA) | prereg_v1 s.2 needs 12 + 4 quarters |
| Quality gate | Latest quarter ends on/after 1-Jun-2026 | exclude | task ("latest quarter >= Jun-2026") |
| Quality gate | Net income > 0 in >= 10 of the last 12 quarters, and TTM net income > 0 | exclude | Quality dip prereg_v1 s.2 (tested in the US backtest) |
| Quality gate | TTM revenue >= 1.3x TTM revenue 3 years earlier (~9% CAGR) | exclude | Quality dip prereg_v1 s.2 |
| S1 | Negative equity, unless buyback-driven (FCF > 0 and treasury stock + 3 years of payouts >= the deficit); latest 10-K | flag: GRADED RED (look harder, size smaller) | solvency_flags_us.md: lift 2.31 [1.63, 3.11], 3.7% of winners; L24 |
| S5 | >= 2 of S1-S4 on the latest 10-K | flag: GRADED RED | solvency_flags_us.md: lift 2.37 [1.90, 2.86], 8.0% of winners; L24 |
| ICR<1.5 | EBIT / interest expense < 1.5x (S2) on the latest 10-K | flag: QUESTION / starter size | solvency_flags_us.md: lift 1.98 but cuts 27% of winners; L54: in the US blow-up model ICR<1.5 ranks risk (32-39% vs 9-12%) |
| CHEAP_VS_OWN | Trailing P/E / own 5-year median daily P/E <= 0.574 (needs >= 3 years of positive-TTM history) | flag: warning, needs a written reason | results_v3_predictable_earnings.md: US bottom tercile (cut 0.574) held earnings 30% vs 46% top |
| RESTATE | 8-K item 4.02 (non-reliance on earlier financials) in the last 5 years | flag: read why | H2b, hard_filters_test.md: graded on the Part A case set only (judgment-coded, not a systematic US test) |
| LENDER / FIN / UTIL | SIC 6000-6199 / 6200-6799 / 4900-4999 | flag: quality gate is crude; solvency flags not computed (the US solvency test excluded these sectors) | prereg_v1 and solvency_flags_us.md both excluded them; L41, L69 for lenders (India-tested) |
| FPI | Files 20-F / 40-F, no 10-Q | info (explains EX_QG_NODATA) | data availability |
| Channel z | Std-dev channel z, 2,000 daily bars, linear and log | **information only, never a filter** | user decision; tools/bench/sd_channel.py |

**Exclusions tested on US data: none qualified.** No US solvency flag met the HARD bar (lift >= 4) in solvency_flags_us.md, so all
of them are flags here, not exclusions. Insider-buying clusters (L14), 10-K text change / Lazy Prices (L29, L30) failed as signals and
are not used. **WAIT is omitted:** FEIN has no tested US earnings-miss (PEAD) rule (L34: the US avoid rule is uncalibrated); the India
WAIT rule is not transferred (L25: US and India rules do not transfer as-is). S3 (short-term funding gap, QUESTION) and S4 (no
signal) are computed in the CSV but not flagged.

## 3. Funnel

| Step | Companies left | Removed | Reason code |
|---|---|---|---|
| Universe: SEC filers with a current ticker (one row per CIK) | 7,953 |  |  |
| Prefilter: Nasdaq mcap >= $0.7bn or float >= $0.5bn (else not fetched) | 2,772 | 5,181 | EX_MCAP_PRE |
| Price and share count available | 2,770 | 2 | EX_NO_PRICE |
| Market cap >= $1bn | 2,439 | 331 | EX_MCAP_LT1BN |
| Quality gate: 16 quarters of data | 1,590 | 849 | EX_QG_NODATA |
| Quality gate: latest quarter ends >= Jun-2026 | 1,555 | 35 | EX_QG_STALE |
| Quality gate: profit in >= 10 of 12 quarters | 1,075 | 480 | EX_QG_PROFIT |
| Quality gate: TTM profit > 0 | 1,052 | 23 | EX_QG_TTM |
| Quality gate: TTM revenue >= 1.3x 3 years earlier | 394 | 658 | EX_QG_REV |

**Shortlist: 394 companies.**

### Market-cap bands (fetched and priced companies)

| Band | Priced universe | Shortlist |
|---|---|---|
| < $1bn | 331 | 0 |
| $1-5bn | 1,129 | 117 |
| $5-20bn | 725 | 146 |
| $20-100bn | 427 | 83 |
| $100bn+ | 158 | 48 |

### Every check each excluded company fails (a company can fail several; the funnel counts the first)

| Check | Companies failing |
|---|---|
| EX_MCAP_PRE | 5,181 |
| EX_QG_REV | 1,068 |
| EX_QG_NODATA | 1,016 |
| EX_QG_PROFIT | 591 |
| EX_QG_TTM | 334 |
| EX_MCAP_LT1BN | 331 |
| EX_QG_STALE | 35 |
| EX_NO_PRICE | 2 |

### Why data was missing (EX_QG_NODATA, not a failure)

| Sub-reason | Companies |
|---|---|
| 20-F/40-F filer (no quarterly SEC XBRL) | 380 |
| no quarterly revenue + net income tags (banks, trusts, custom tags) | 182 |
| fewer than 16 consecutive quarters (recent listing, spin-off, fiscal-year change, tag holes) | 176 |
| lender: revenue tags not usable | 45 |
| revenue tag missing in recent quarters (pre-revenue biotech, banks, custom revenue tags) | 33 |
| revenue tag incomplete: TTM net income > TTM revenue (banks, REITs) | 21 |
| SEC companyfacts lacks filed 10-Q/10-K periods (API gap) | 12 |

## 4. Shortlist by sector (Nasdaq screener sector) and cap band

| Sector | Companies | $1-5bn | $5-20bn | $20-100bn | $100bn+ |
|---|---|---|---|---|---|
| Finance | 81 | 27 | 28 | 17 | 9 |
| Technology | 76 | 10 | 28 | 18 | 20 |
| Consumer Discretionary | 73 | 29 | 26 | 11 | 7 |
| Industrials | 60 | 16 | 24 | 18 | 2 |
| Health Care | 42 | 16 | 14 | 6 | 6 |
| Real Estate | 23 | 10 | 8 | 4 | 1 |
| Utilities | 13 | 3 | 6 | 4 | 0 |
| Energy | 12 | 2 | 7 | 3 | 0 |
| Consumer Staples | 8 | 4 | 2 | 2 | 0 |
| Basic Materials | 3 | 0 | 1 | 0 | 2 |
| Telecommunications | 2 | 0 | 1 | 0 | 1 |
| Miscellaneous | 1 | 0 | 1 | 0 | 0 |

## 5. Flags on the shortlist

181 of 394 shortlisted companies carry at least one flag; 213 carry none.

| Flag | Companies | What it means |
|---|---|---|
| FIN | 91 | other financial (insurer, broker, REIT, asset manager): gate is crude, solvency flags not computed |
| CHEAP_VS_OWN | 66 | P/E <= 0.574x own 5-y median: say why the market is wrong (v3 US) |
| RESTATE | 18 | 8-K 4.02 restatement in 5 years: read why |
| UTIL | 11 | utility: solvency flags not computed (untested sector) |
| LENDER | 10 | bank/lender: use lender rules, gate is crude |
| S5 | 5 | >= 2 solvency flags: graded red |
| ICR<1.5 | 3 | interest cover < 1.5x: question, starter size only |
| FPI | 1 | foreign private issuer |

P/E vs own 5-year median is known for 359 of 394 (needs >= 3 years of positive-TTM history).

## 6. Shortlist (sorted by market cap)

Rev x3y = TTM revenue / TTM revenue 3 years earlier. Profit q = quarters with net income > 0 of the last 12. ICR = EBIT / interest
(latest 10-K; blank = no interest expense or not computed). P/E rel = trailing P/E / own 5-y median. z lin / z log = std-dev
channel (2,000 days), information only.

| # | Ticker | Name | Sector | Mcap $bn | Rev x3y | Profit q | ICR | Flags | P/E | P/E rel | z lin | z log |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | GOOGL | Alphabet Inc. | Technology | 3,325.1 | 1.59 | 12 |  | CHEAP_VS_OWN | 14.0 | 0.54 | -0.2 | -0.6 |
| 2 | MSFT | MICROSOFT CORP | Technology | 3,266.9 | 1.59 | 12 | 103.5 |  | 23.0 | 0.69 | -1.7 | -1.7 |
| 3 | NVDA | NVIDIA CORP | Technology | 3,060.7 | 8.06 | 12 |  | CHEAP_VS_OWN | 13.7 | 0.25 | -1.6 | -2.8 |
| 4 | AMZN | AMAZON COM INC | Consumer Discretionary | 2,729.1 | 1.44 | 12 |  | CHEAP_VS_OWN | 20.4 | 0.43 | +0.6 | +0.2 |
| 5 | META | Meta Platforms, Inc. | Technology | 1,768.5 | 1.90 | 12 | 76.4 |  | 23.4 | 0.88 | +0.3 | +0.0 |
| 6 | AVGO | Broadcom Inc. | Technology | 1,674.6 | 2.51 | 11 | 9.5 |  | 44.7 | 0.97 | +0.7 | -0.4 |
| 7 | LLY | ELI LILLY & Co | Health Care | 1,293.4 | 2.70 | 12 | 41.6 |  | 44.6 | 0.82 | +2.5 | -0.3 |
| 8 | MU | MICRON TECHNOLOGY INC | Technology | 856.2 | 8.57 | 11 | 504.3 | CHEAP_VS_OWN | 10.2 | 0.48 | +1.9 | +1.9 |
| 9 | JPM | JPMORGAN CHASE & CO | Finance | 804.4 | 1.32 | 12 | 1.8 | LENDER | 12.7 | 1.07 | +0.1 | -0.1 |
| 10 | V | VISA INC. | Consumer Discretionary | 775.7 | 1.41 | 12 | 39.0 |  |  |  | +2.9 | +1.7 |
| 11 | AMD | ADVANCED MICRO DEVICES INC | Technology | 689.3 | 2.05 | 12 | 28.2 |  | 91.4 | 0.84 | +1.6 | +0.8 |
| 12 | MA | Mastercard Inc | Consumer Discretionary | 579.3 | 2.44 | 12 | 27.8 |  | 34.6 | 0.94 | +2.2 | +0.9 |
| 13 | PLTR | Palantir Technologies Inc. | Technology | 462.9 | 3.43 | 12 |  | CHEAP_VS_OWN | 125.8 | 0.49 |  |  |
| 14 | PANW | Palo Alto Networks Inc | Technology | 361.1 | 1.73 | 10 |  |  | 879.6 | 7.39 | +4.8 | +2.1 |
| 15 | ORCL | ORACLE CORP | Technology | 293.8 | 1.41 | 12 | 4.5 | CHEAP_VS_OWN | 15.2 | 0.47 | -2.9 | -3.8 |
| 16 | RTX | RTX Corp | Industrials | 278.0 | 1.43 | 12 | 5.0 |  | 33.4 | 0.94 | +1.7 | +1.2 |
| 17 | AMGN | AMGEN INC | Health Care | 255.5 | 1.45 | 11 | 3.3 |  | 27.4 | 1.14 | +3.9 | +2.8 |
| 18 | NFLX | NETFLIX INC | Consumer Discretionary | 254.1 | 1.52 | 12 | 18.5 | CHEAP_VS_OWN | 17.9 | 0.44 | -1.4 | -1.0 |
| 19 | MS | MORGAN STANLEY | Finance | 253.5 | 1.48 | 12 | 1.5 | FIN | 12.9 | 0.83 | -0.4 | -0.8 |
| 20 | ANET | Arista Networks, Inc. | Telecommunications | 239.5 | 2.13 | 12 |  |  | 51.1 | 1.15 | +2.0 | +0.3 |
| 21 | GS | GOLDMAN SACHS GROUP INC | Finance | 228.6 | 1.53 | 12 | 1.3 | FIN | 11.4 | 0.74 | -0.2 | -0.5 |
| 22 | LRCX | LAM RESEARCH CORP | Technology | 227.5 | 1.65 | 12 | 52.6 |  | 27.1 | 1.10 | -0.1 | -0.4 |
| 23 | AXP | AMERICAN EXPRESS CO | Finance | 201.5 | 1.32 | 12 | 2.7 | LENDER | 16.9 | 0.90 | -0.8 | -1.0 |
| 24 | DELL | Dell Technologies Inc. | Technology | 193.4 | 1.97 | 12 | 6.0 |  | 12.7 | 0.64 | +1.0 | +0.9 |
| 25 | KLAC | KLA CORP | Technology | 185.2 | 1.43 | 12 | 20.8 |  | 35.6 | 1.20 | +0.3 | -0.8 |
| 26 | WELL | WELLTOWER INC. | Real Estate | 184.4 | 2.15 | 12 |  | FIN | 109.3 | 0.92 | +2.3 | +1.4 |
| 27 | APH | AMPHENOL CORP /DE/ | Technology | 184.1 | 2.65 | 12 | 20.4 |  | 32.4 | 0.89 | +1.3 | +0.7 |
| 28 | ARM | ARM HOLDINGS PLC /UK | Technology | 161.8 | 1.93 | 12 |  | FPI | 178.4 | 0.72 |  |  |
| 29 | SCHW | SCHWAB CHARLES CORP | Finance | 156.0 | 1.36 | 12 | 3.5 | FIN | 15.4 | 0.64 | -0.5 | -0.6 |
| 30 | APP | AppLovin Corp | Technology | 150.2 | 2.40 | 12 | 20.7 | CHEAP_VS_OWN | 30.2 | 0.46 |  |  |
| 31 | ISRG | INTUITIVE SURGICAL INC | Health Care | 139.6 | 1.69 | 12 |  |  | 48.8 | 0.69 | -1.7 | -1.6 |
| 32 | VRTX | VERTEX PHARMACEUTICALS INC / MA | Health Care | 132.2 | 1.34 | 11 | 336.6 |  | 33.6 | 1.19 | +0.3 | -0.4 |
| 33 | CRM | Salesforce, Inc. | Technology | 131.0 | 1.33 | 12 | 25.7 | CHEAP_VS_OWN | 14.6 | 0.25 | -2.0 | -2.1 |
| 34 | PGR | PROGRESSIVE CORP/OH/ | Finance | 129.3 | 1.56 | 12 | 52.2 | FIN CHEAP_VS_OWN | 11.2 | 0.55 | -1.1 | -1.6 |
| 35 | FTNT | Fortinet, Inc. | Technology | 127.2 | 1.52 | 12 | 103.7 |  | 56.4 | 1.18 | +3.2 | +0.7 |
| 36 | ETN | Eaton Corp plc | Technology | 124.5 | 1.41 | 12 | 15.1 |  | 32.0 | 0.97 | -2.2 | -2.8 |
| 37 | MCK | MCKESSON CORP | Health Care | 123.7 | 1.44 | 12 | 29.3 |  | 27.6 | 1.05 | +3.1 | +0.1 |
| 38 | UBER | Uber Technologies, Inc | Consumer Discretionary | 123.3 | 1.57 | 11 | 14.4 |  | 35.3 | 1.16 |  |  |
| 39 | SCCO | SOUTHERN COPPER CORP/ | Basic Materials | 122.6 | 1.64 | 12 | 18.0 |  | 19.2 | 0.80 | -0.1 | -0.5 |
| 40 | STX | Seagate Technology Holdings plc | Technology | 117.0 | 2.03 | 11 | 14.6 |  | 26.7 | 1.16 | +0.8 | +1.2 |
| 41 | BKNG | Booking Holdings Inc. | Consumer Discretionary | 115.6 | 1.36 | 12 | 8.0 | CHEAP_VS_OWN | 16.8 | 0.55 | -1.8 | -1.7 |
| 42 | SYK | STRYKER CORP | Health Care | 114.4 | 1.32 | 12 | 8.4 |  | 32.0 | 0.77 | -2.2 | -2.1 |
| 43 | CME | CME GROUP INC. | Finance | 113.4 | 1.30 | 12 | 24.4 | FIN | 25.8 | 1.02 | +1.9 | +1.5 |
| 44 | ABNB | Airbnb, Inc. | Consumer Discretionary | 113.2 | 1.45 | 11 | 1272.0 |  | 35.5 | 1.02 |  |  |
| 45 | NEM | NEWMONT Corp /DE/ | Basic Materials | 112.4 | 2.41 | 11 | 49.7 |  | 12.6 | 0.75 | +1.3 | +1.2 |
| 46 | COF | CAPITAL ONE FINANCIAL CORP | Finance | 102.1 | 1.73 | 11 | 1.2 | LENDER | 9.4 | 0.84 | -1.1 | -1.0 |
| 47 | ICE | Intercontinental Exchange, Inc. | Finance | 100.6 | 1.46 | 12 | 6.5 | FIN | 24.6 | 0.81 | +0.8 | +0.3 |
| 48 | GD | GENERAL DYNAMICS CORP | Industrials | 100.6 | 1.36 | 12 | 14.2 |  | 21.9 | 1.05 | +1.0 | +0.3 |
| 49 | HWM | Howmet Aerospace Inc. | Industrials | 93.2 | 1.52 | 12 | 11.6 |  | 45.8 | 1.03 | +1.0 | -0.0 |
| 50 | PWR | QUANTA SERVICES, INC. | Industrials | 89.8 | 1.91 | 12 | 7.4 |  | 54.0 | 0.89 | +1.2 | -1.1 |
| 51 | RCL | ROYAL CARIBBEAN CRUISES LTD | Consumer Discretionary | 88.5 | 1.45 | 12 | 5.7 |  | 19.6 | 0.99 | +1.2 | +0.6 |
| 52 | GLW | CORNING INC /NY | Industrials | 87.8 | 1.36 | 10 | 7.3 |  | 41.4 | 0.85 | +0.2 | +0.6 |
| 53 | TT | Trane Technologies plc | Industrials | 87.6 | 1.34 | 12 | 17.5 |  | 28.3 | 0.90 | -1.1 | -1.7 |
| 54 | BX | Blackstone Inc. | Finance | 85.1 | 1.91 | 12 | 15.1 | FIN | 25.2 | 0.62 | -2.1 | -2.0 |
| 55 | MNST | Monster Beverage Corp | Consumer Staples | 83.7 | 1.38 | 12 | 453.3 |  | 38.9 | 0.99 | +1.1 | +0.4 |
| 56 | SNPS | SYNOPSYS INC | Technology | 83.4 | 1.70 | 12 | 2.6 |  | 76.2 | 1.28 | -2.0 | -1.9 |
| 57 | CDNS | CADENCE DESIGN SYSTEMS INC | Technology | 82.4 | 1.56 | 12 | 12.8 |  | 59.7 | 0.83 | -2.5 | -2.3 |
| 58 | MCO | MOODYS CORP /DE/ | Finance | 81.9 | 1.43 | 12 | 14.3 |  | 29.0 | 0.72 | -0.8 | -1.0 |
| 59 | ADBE | ADOBE INC. | Technology | 80.9 | 1.38 | 12 | 35.4 | CHEAP_VS_OWN | 11.6 | 0.32 | -1.6 | -2.0 |
| 60 | KKR | KKR & Co. Inc. | Finance | 80.4 | 1.62 | 11 | 3.7 | FIN |  |  | -1.9 | -2.1 |
| 61 | NOW | ServiceNow, Inc. | Technology | 78.4 | 1.82 | 12 | 82.9 | CHEAP_VS_OWN | 54.3 | 0.44 | -3.0 | -3.2 |
| 62 | EPD | ENTERPRISE PRODUCTS PARTNERS L.P | Utilities | 77.7 | 1.32 | 12 | 5.4 | UTIL | 11.9 | 1.02 | +0.5 | +0.3 |
| 63 | MELI | MERCADOLIBRE INC | Consumer Discretionary | 73.8 | 2.92 | 12 | 5.2 | CHEAP_VS_OWN | 39.1 | 0.53 | -2.0 | -1.7 |
| 64 | INTU | INTUIT INC. | Technology | 73.3 | 1.49 | 11 | 23.0 | CHEAP_VS_OWN | 15.9 | 0.27 | -2.7 | -2.8 |
| 65 | AJG | Arthur J. Gallagher & Co. | Finance | 70.8 | 1.69 | 11 | 3.9 | FIN | 42.2 | 1.01 | -1.1 | -1.5 |
| 66 | TDG | TransDigm Group INC | Industrials | 70.2 | 1.60 | 12 | 2.5 |  | 36.2 | 0.74 | -0.8 | -1.1 |
| 67 | CI | Cigna Group | Health Care | 68.2 | 1.51 | 11 | 6.6 | FIN | 11.4 | 0.67 | -2.3 | -2.2 |
| 68 | AON | Aon plc | Finance | 68.2 | 1.35 | 12 | 5.5 | FIN | 17.6 | 0.66 | -2.0 | -1.9 |
| 69 | MPWR | MONOLITHIC POWER SYSTEMS, INC. | Technology | 66.4 | 2.05 | 12 |  | RESTATE | 74.7 | 1.11 | +1.6 | -0.0 |
| 70 | VRT | Vertiv Holdings Co | Technology | 66.3 | 1.97 | 11 | 21.3 | CHEAP_VS_OWN | 32.2 | 0.47 | -0.3 | -0.4 |
| 71 | BSX | BOSTON SCIENTIFIC CORP | Health Care | 63.7 | 1.53 | 12 | 10.4 | CHEAP_VS_OWN | 18.6 | 0.27 | -2.3 | -2.5 |
| 72 | DDOG | Datadog, Inc. | Technology | 62.0 | 2.13 | 12 |  |  | 229.7 | 0.60 |  |  |
| 73 | NDAQ | NASDAQ, INC. | Finance | 61.8 | 1.53 | 12 | 6.6 | FIN | 30.4 | 1.09 | +2.3 | +0.8 |
| 74 | HOOD | Robinhood Markets, Inc. | Finance | 61.2 | 2.86 | 12 | 69.0 | FIN | 31.1 |  |  |  |
| 75 | CVNA | CARVANA CO. | Consumer Discretionary | 57.7 | 2.45 | 11 | 5.6 |  |  |  | +1.0 | +0.6 |
| 76 | HPE | Hewlett Packard Enterprise Co | Technology | 55.9 | 1.41 | 11 | -0.4 | S5 ICR<1.5 | 21.7 | 1.42 | +1.6 | +1.6 |
| 77 | O | REALTY INCOME CORP | Real Estate | 55.9 | 1.59 | 12 | 2.1 | FIN | 40.5 | 0.77 | +0.4 | +0.4 |
| 78 | MET | METLIFE INC | Finance | 55.8 | 1.30 | 12 | 8.5 | FIN | 11.6 | 0.68 | -0.1 | -0.3 |
| 79 | OKE | ONEOK INC /NEW/ | Utilities | 55.0 | 2.47 | 12 | 3.3 | UTIL | 13.5 | 0.85 | -0.1 | -0.2 |
| 80 | GRMN | GARMIN LTD | Industrials | 53.1 | 1.56 | 12 |  |  | 26.5 | 1.14 | +1.3 | +0.7 |
| 81 | HEI | HEICO CORP | Industrials | 51.4 | 1.96 | 12 | 7.8 |  | 60.7 | 0.94 | +1.7 | +0.6 |
| 82 | CMG | CHIPOTLE MEXICAN GRILL INC | Consumer Discretionary | 50.6 | 1.33 | 12 |  |  | 37.4 | 0.72 | -1.2 | -1.2 |
| 83 | LHX | L3HARRIS TECHNOLOGIES, INC. /DE/ | Industrials | 49.5 | 2.12 | 12 | 3.5 |  | 24.8 | 0.80 | -0.3 | -0.2 |
| 84 | ADSK | Autodesk, Inc. | Technology | 47.7 | 1.51 | 12 | 19.7 | CHEAP_VS_OWN | 26.1 | 0.47 | -1.0 | -1.0 |
| 85 | FANG | Diamondback Energy, Inc. | Energy | 47.5 | 2.27 | 11 | 5.2 |  | 22.9 | 2.31 | -0.9 | -0.7 |
| 86 | VTR | Ventas, Inc. | Real Estate | 46.9 | 1.55 | 10 | 1.3 | FIN | 167.3 | 1.00 | +1.4 | +1.1 |
| 87 | DVN | DEVON ENERGY CORP/DE | Energy | 46.6 | 1.53 | 12 | 8.0 |  | 10.2 | 1.28 | -0.7 | -0.7 |
| 88 | ROP | ROPER TECHNOLOGIES INC | Industrials | 46.3 | 1.41 | 12 | 7.3 |  | 18.4 | 0.75 | -0.6 | -0.5 |
| 89 | MSCI | MSCI Inc. | Consumer Discretionary | 45.8 | 1.42 | 12 | 9.9 |  | 33.9 | 0.85 | -0.2 | -0.6 |
| 90 | WAT | WATERS CORP /DE/ | Industrials | 45.3 | 1.87 | 10 | 11.5 |  | 197.8 | 6.67 | +1.6 | +0.9 |
| 91 | KDP | Keurig Dr Pepper Inc. | Consumer Staples | 44.8 | 1.57 | 11 | 6.0 |  | 30.2 | 1.22 | -0.1 | -0.1 |
| 92 | UI | Ubiquiti Inc. | Technology | 44.1 | 1.87 | 12 | 233.4 |  | 41.2 | 1.07 | +1.6 | +1.0 |
| 93 | VEEV | VEEVA SYSTEMS INC | Technology | 43.3 | 1.57 | 12 |  |  | 40.5 | 0.68 | +0.5 | +0.4 |
| 94 | CBOE | Cboe Global Markets, Inc. | Finance | 39.1 | 1.39 | 12 | 28.1 | FIN | 26.6 | 0.95 | +3.5 | +2.0 |
| 95 | CBRE | CBRE GROUP, INC. | Finance | 38.9 | 1.44 | 12 | 3.9 | FIN | 29.0 | 0.94 | -0.7 | -0.9 |
| 96 | FIX | COMFORT SYSTEMS USA INC | Industrials | 38.4 | 2.53 | 12 | 145.9 |  | 23.7 | 0.86 | +0.3 | -0.2 |
| 97 | QSR | Restaurant Brands International  | Consumer Discretionary | 36.5 | 1.42 | 12 | 3.1 |  | 18.6 | 0.86 | +1.1 | +0.9 |
| 98 | WDAY | Workday, Inc. | Technology | 36.1 | 1.49 | 12 | 6.3 |  | 33.1 | 0.58 | -1.2 | -1.2 |
| 99 | OKTA | Okta, Inc. | Technology | 35.4 | 1.46 | 10 |  |  | 93.5 |  | +1.7 | +1.8 |
| 100 | TER | TERADYNE, INC | Industrials | 35.2 | 1.83 | 12 | 95.0 |  | 26.0 | 0.82 | -0.0 | +0.1 |
| 101 | P | Everpure, Inc. | Technology | 35.2 | 1.67 | 10 | 50.5 |  | 122.4 | 0.71 | +2.0 | +0.9 |
| 102 | IBKR | Interactive Brokers Group, Inc. | Finance | 35.0 | 1.71 | 12 | 2.1 | FIN | 6.8 | 1.37 | +0.9 | +0.4 |
| 103 | CIEN | CIENA CORP | Utilities | 34.4 | 1.47 | 11 | 16.2 |  | 54.2 | 1.11 | +0.2 | +0.8 |
| 104 | RMD | RESMED INC | Health Care | 33.4 | 1.31 | 12 | 69.7 |  | 21.6 | 0.70 | -0.5 | -0.5 |
| 105 | EXR | Extra Space Storage Inc. | Real Estate | 32.9 | 1.53 | 12 | 2.5 | FIN | 32.1 | 1.04 | -0.2 | -0.3 |
| 106 | ACGL | ARCH CAPITAL GROUP LTD. | Finance | 32.6 | 1.47 | 12 | 35.9 | FIN | 8.2 | 0.91 | -0.8 | -1.1 |
| 107 | AXON | AXON ENTERPRISE, INC. | Industrials | 32.1 | 2.33 | 11 | -1.1 | ICR<1.5 RESTATE | 126.7 | 0.85 | -1.6 | -2.1 |
| 108 | NTAP | NetApp, Inc. | Technology | 32.1 | 1.31 | 12 | 15.4 |  | 20.9 | 1.10 | +1.2 | +0.8 |
| 109 | IRM | IRON MOUNTAIN INC | Real Estate | 30.5 | 1.46 | 10 | 1.4 | FIN | 66.5 | 0.77 | -1.0 | -1.4 |
| 110 | RJF | RAYMOND JAMES FINANCIAL INC | Finance | 29.0 | 1.35 | 12 | 2.7 | FIN | 12.8 | 0.87 | -1.5 | -1.5 |
| 111 | DXCM | DEXCOM INC | Health Care | 29.0 | 1.50 | 12 | 63.8 | CHEAP_VS_OWN | 30.6 | 0.41 | -0.7 | -0.7 |
| 112 | EME | EMCOR Group, Inc. | Industrials | 28.0 | 1.64 | 12 | 142.5 |  | 18.5 | 0.87 | -0.1 | -0.8 |
| 113 | NTRS | NORTHERN TRUST CORP | Finance | 28.0 | 1.40 | 12 | 1.4 | LENDER | 11.9 | 0.78 | +1.0 | +1.0 |
| 114 | CPAY | CORPAY, INC. | Consumer Discretionary | 27.9 | 1.41 | 12 | 4.1 | RESTATE | 24.0 | 1.11 | +2.3 | +1.7 |
| 115 | CASY | CASEYS GENERAL STORES INC | Consumer Discretionary | 27.3 | 1.37 | 12 |  |  | 34.9 | 1.30 | +1.5 | +0.9 |
| 116 | CINF | CINCINNATI FINANCIAL CORP | Finance | 27.1 | 1.36 | 11 | 57.2 | FIN | 10.3 | 1.02 | +1.0 | +0.5 |
| 117 | VRSK | Verisk Analytics, Inc. | Technology | 27.1 | 1.42 | 12 | 8.9 |  | 32.0 | 0.74 | -1.3 | -1.3 |
| 118 | TW | Tradeweb Markets Inc. | Finance | 26.8 | 1.81 | 12 | 328.0 | FIN CHEAP_VS_OWN | 29.7 | 0.55 |  |  |
| 119 | OMC | OMNICOM GROUP INC. | Consumer Discretionary | 24.5 | 1.71 | 11 | 1.7 |  | 87.3 | 7.15 | +0.4 | +0.3 |
| 120 | BRO | BROWN & BROWN, INC. | Finance | 24.2 | 1.67 | 12 | 5.8 | FIN | 23.4 | 0.85 | -1.7 | -1.8 |
| 121 | RL | RALPH LAUREN CORP | Industrials | 23.8 | 1.31 | 12 | 21.8 |  | 22.4 | 1.18 | +1.5 | +0.9 |
| 122 | INCY | INCYTE CORP | Health Care | 23.8 | 1.67 | 10 |  |  | 62.0 | 2.94 | +2.1 | +1.9 |
| 123 | LVS | LAS VEGAS SANDS CORP | Consumer Discretionary | 23.7 | 1.59 | 12 | 3.8 |  | 15.5 | 0.68 | -0.9 | -1.0 |
| 124 | UTHR | UNITED THERAPEUTICS Corp | Health Care | 23.0 | 1.45 | 12 | 110.6 |  | 20.4 | 1.26 | +1.2 | -0.1 |
| 125 | FTI | TechnipFMC plc | Consumer Discretionary | 22.6 | 1.43 | 12 | 25.8 |  | 18.3 | 0.77 | +0.8 | +0.4 |
| 126 | RGLD | ROYAL GOLD INC | Industrials | 22.0 | 2.86 | 12 | 32.8 | FIN | 26.6 | 0.86 | +2.0 | +1.6 |
| 127 | XYL | Xylem Inc. | Industrials | 22.0 | 1.34 | 12 | 20.0 | CHEAP_VS_OWN | 21.3 | 0.56 | -2.4 | -2.3 |
| 128 | WWD | Woodward, Inc. | Energy | 21.4 | 1.49 | 12 | 15.0 |  | 38.7 | 1.05 | +1.6 | +1.1 |
| 129 | PTC | PTC INC. | Technology | 21.3 | 1.30 | 12 | 12.8 | CHEAP_VS_OWN | 22.0 | 0.47 | +0.3 | -0.1 |
| 130 | NI | NISOURCE INC. | Utilities | 20.2 | 2.01 | 12 | 3.3 | UTIL | 21.5 | 1.02 | +0.2 | +0.2 |
| 131 | ITT | ITT INC. | Industrials | 20.1 | 1.60 | 12 | 16.4 |  | 46.3 | 1.84 | +2.1 | +0.9 |
| 132 | AMCR | Amcor plc | Consumer Discretionary | 19.7 | 1.66 | 11 | 2.8 |  | 18.3 | 1.14 | -0.5 | -0.5 |
| 133 | LPLA | LPL Financial Holdings Inc. | Finance | 19.7 | 2.09 | 11 | 3.8 | FIN | 14.6 | 0.58 | -3.6 | -2.9 |
| 134 | TOST | Toast, Inc. | Technology | 19.6 | 1.99 | 10 |  |  | 35.7 |  |  |  |
| 135 | GEN | Gen Digital Inc. | Technology | 18.6 | 1.38 | 12 | 3.7 |  | 15.8 | 0.84 | +1.6 | +1.4 |
| 136 | FTAI | FTAI Aviation Ltd. | Industrials | 18.3 | 3.35 | 11 | 3.6 |  | 36.5 |  | +0.0 | -0.4 |
| 137 | NVT | nVent Electric plc | Industrials | 17.9 | 1.68 | 12 | 5.8 |  | 26.6 | 1.17 | -0.1 | -0.6 |
| 138 | ROL | ROLLINS INC | Consumer Discretionary | 17.8 | 1.34 | 12 | 36.0 |  | 34.2 | 0.66 | -2.8 | -2.7 |
| 139 | TPL | Texas Pacific Land Corp | Energy | 17.6 | 1.57 | 12 |  | FIN | 30.0 | 0.70 | -2.3 | -2.2 |
| 140 | MTSI | MACOM Technology Solutions Holdi | Technology | 17.5 | 2.05 | 11 | 204.1 |  | 53.0 | 0.79 | +0.5 | -0.4 |
| 141 | CW | CURTISS WRIGHT CORP | Technology | 17.4 | 1.33 | 12 | 15.1 |  | 32.1 | 1.13 | -0.5 | -0.7 |
| 142 | TPG | TPG Inc. | Finance | 17.2 | 3.13 | 10 | 7.5 | FIN CHEAP_VS_OWN | 40.7 | 0.24 |  |  |
| 143 | WES | Western Midstream Partners, LP | Utilities | 17.0 | 1.51 | 12 | 4.1 | UTIL |  |  | -0.3 | -0.3 |
| 144 | BG | Bunge Global SA | Consumer Staples | 16.9 | 1.53 | 12 | 2.8 | S5 | 14.8 |  | -1.7 | -1.5 |
| 145 | NBIX | NEUROCRINE BIOSCIENCES INC | Health Care | 16.9 | 2.08 | 12 |  |  | 24.7 | 0.58 | +1.5 | +1.1 |
| 146 | RBA | RB GLOBAL INC. | Consumer Discretionary | 16.8 | 1.63 | 12 | 3.8 |  | 35.7 | 0.77 | -1.2 | -1.3 |
| 147 | MEDP | Medpace Holdings, Inc. | Health Care | 16.8 | 1.59 | 12 |  |  | 33.3 | 1.03 | +1.3 | -0.4 |
| 148 | EXEL | EXELIXIS, INC. | Health Care | 16.5 | 1.41 | 12 |  |  | 20.2 | 0.93 | +3.1 | +2.1 |
| 149 | SOFI | SoFi Technologies, Inc. | Finance | 16.5 | 2.41 | 12 | 1.5 | LENDER | 22.7 |  |  |  |
| 150 | JLL | JONES LANG LASALLE INC | Finance | 16.5 | 1.38 | 12 | 9.3 | FIN | 15.6 | 0.79 | +1.3 | +0.7 |
| 151 | PR | Permian Resources Corp | Energy | 16.2 | 2.31 | 12 | 5.1 |  | 9.9 | 0.82 | +0.1 | -0.3 |
| 152 | RBC | RBC Bearings INC | Industrials | 16.1 | 1.33 | 12 |  | RESTATE | 45.5 | 0.91 | +0.8 | +0.3 |
| 153 | CACI | CACI INTERNATIONAL INC /DE/ | Technology | 16.1 | 1.40 | 12 | 4.3 |  | 29.7 | 1.42 | +3.3 | +2.0 |
| 154 | RGA | REINSURANCE GROUP OF AMERICA INC | Finance | 15.8 | 1.52 | 12 | 5.2 | FIN | 9.4 | 0.60 | +0.8 | +0.5 |
| 155 | FSLR | FIRST SOLAR, INC. | Technology | 15.5 | 1.59 | 12 | 46.2 | CHEAP_VS_OWN | 8.4 | 0.42 | -2.8 | -2.6 |
| 156 | SGI | SOMNIGROUP INTERNATIONAL INC. | Consumer Discretionary | 14.7 | 1.59 | 11 | 2.7 |  | 25.9 | 1.07 | -1.3 | -1.4 |
| 157 | OHI | OMEGA HEALTHCARE INVESTORS INC | Real Estate | 14.5 | 1.53 | 12 | 3.9 | FIN | 19.1 | 0.78 | +1.4 | +1.2 |
| 158 | SMCI | Super Micro Computer, Inc. | Technology | 14.2 | 7.30 | 12 | 25.3 | CHEAP_VS_OWN | 4.5 | 0.22 | -1.6 | -2.4 |
| 159 | MANH | MANHATTAN ASSOCIATES INC | Technology | 14.2 | 1.30 | 12 |  |  | 68.4 | 0.96 | +0.2 | -0.3 |
| 160 | TRU | TransUnion | Finance | 14.1 | 1.33 | 12 | 3.7 | RESTATE CHEAP_VS_OWN | 18.0 | 0.52 | -0.4 | -0.4 |
| 161 | DOC | HEALTHPEAK PROPERTIES, INC. | Real Estate | 13.8 | 1.42 | 11 | 1.9 | FIN | 37.1 | 0.85 | +1.0 | +1.1 |
| 162 | BURL | Burlington Stores, Inc. | Consumer Discretionary | 13.8 | 1.33 | 12 | 12.2 | CHEAP_VS_OWN | 19.7 | 0.53 | -1.0 | -0.8 |
| 163 | WTRG | Essential Utilities, Inc. | Utilities | 13.6 | 2.30 | 12 | 2.8 | UTIL | 24.0 | 1.20 | +2.0 | +2.0 |
| 164 | MTZ | MASTEC INC | Industrials | 13.5 | 1.48 | 11 | 3.9 | CHEAP_VS_OWN | 27.6 | 0.47 | -1.0 | -1.0 |
| 165 | MOD | MODEXUS SOLUTIONS, INC. | Consumer Discretionary | 13.5 | 1.50 | 11 | 11.3 |  | 111.8 | 3.84 | +2.4 | +0.3 |
| 166 | ARES | Ares Management Corp | Finance | 13.4 | 1.64 | 12 | 2.9 | FIN |  |  | -1.9 | -2.2 |
| 167 | DT | Dynatrace, Inc. | Technology | 13.2 | 1.68 | 12 | 306.7 |  | 85.1 | 0.89 |  |  |
| 168 | CSGP | COSTAR GROUP, INC. | Finance | 13.1 | 1.54 | 10 | -2.6 | S5 ICR<1.5 | 72.4 | 0.64 | -2.0 | -2.1 |
| 169 | FICO | FAIR ISAAC CORP | Consumer Discretionary | 13.1 | 1.67 | 12 | 5.6 | CHEAP_VS_OWN | 16.8 | 0.32 | -2.9 | -3.5 |
| 170 | EHC | Encompass Health Corp | Health Care | 13.0 | 1.35 | 12 | 8.2 |  | 20.6 | 0.95 | +1.6 | +0.9 |
| 171 | CDE | Coeur Mining, Inc. | Basic Materials | 12.9 | 4.68 | 10 | 22.3 |  | 13.3 |  | +0.1 | +0.5 |
| 172 | BSY | BENTLEY SYSTEMS INC | Technology | 12.8 | 1.37 | 12 | 47.8 |  | 39.8 | 0.63 |  |  |
| 173 | PEN | Penumbra Inc | Health Care | 12.7 | 1.57 | 11 |  | CHEAP_VS_OWN | 81.4 | 0.35 | +0.5 | +0.2 |
| 174 | CR | Crane Co | Industrials | 12.7 | 1.35 | 12 | 54.4 |  | 37.6 | 1.17 |  |  |
| 175 | TXRH | Texas Roadhouse, Inc. | Consumer Discretionary | 12.4 | 1.42 | 12 | 483.9 |  | 29.8 | 1.09 | -0.2 | -0.9 |
| 176 | ERIE | ERIE INDEMNITY CO | Finance | 12.4 | 1.31 | 12 |  | FIN |  |  | -1.2 | -1.2 |
| 177 | NTNX | Nutanix, Inc. | Technology | 12.2 | 1.52 | 10 |  |  | 8.2 |  | -1.3 | -1.0 |
| 178 | SEIC | SEI INVESTMENTS CO | Finance | 12.0 | 1.34 | 12 |  | FIN | 17.7 | 1.02 | +1.7 | +1.3 |
| 179 | FN | Fabrinet | Utilities | 11.9 | 1.92 | 12 |  |  | 25.1 | 0.95 | -0.8 | -1.6 |
| 180 | WTS | WATTS WATER TECHNOLOGIES INC | Industrials | 11.8 | 1.39 | 12 | 41.5 |  | 26.4 | 1.04 | +1.7 | +0.4 |
| 181 | FRHC | Freedom Holding Corp. | Finance | 11.8 | 2.43 | 11 | 1.5 | RESTATE FIN | 69455.0 | 3.03 | +1.6 | -0.8 |
| 182 | DTM | DT Midstream, Inc. | Utilities | 11.6 | 1.45 | 12 | 3.6 | UTIL | 24.9 | 1.37 |  |  |
| 183 | BWXT | BWX Technologies, Inc. | Industrials | 11.5 | 1.50 | 12 | 89.1 |  | 30.8 | 0.92 | -1.1 | -1.0 |
| 184 | DKS | DICK'S SPORTING GOODS, INC. | Consumer Discretionary | 11.5 | 1.74 | 12 | 17.1 |  | 13.3 | 0.89 | -3.4 | -2.8 |
| 185 | ENSG | ENSIGN GROUP, INC | Health Care | 11.4 | 1.59 | 12 | 61.6 |  | 29.2 | 1.07 | +1.2 | -0.3 |
| 186 | HALO | HALOZYME THERAPEUTICS, INC. | Health Care | 11.4 | 2.31 | 11 | 41.0 |  | 25.1 | 1.30 | +2.1 | +0.7 |
| 187 | EVR | Evercore Inc. | Finance | 11.3 | 1.96 | 12 | 33.7 | FIN | 15.1 | 0.78 | -0.7 | -0.8 |
| 188 | MLI | MUELLER INDUSTRIES INC | Industrials | 11.1 | 1.40 | 12 |  |  | 13.1 | 1.14 | -0.4 | -1.7 |
| 189 | FNF | Fidelity National Financial, Inc | Finance | 11.1 | 1.37 | 10 | 7.1 | FIN | 10.3 | 0.69 | -1.9 | -1.7 |
| 190 | PAYC | Paycom Software, Inc. | Technology | 11.0 | 1.34 | 12 | 166.8 |  | 23.4 | 0.75 | +0.5 | +0.8 |
| 191 | MOG-A | MOOG INC. | Industrials | 10.6 | 1.36 | 12 | 9.5 |  | 25.3 | 0.92 | +1.2 | +0.7 |
| 192 | NXT | Nextpower Inc. | Technology | 10.6 | 1.84 | 12 |  |  | 17.6 |  |  |  |
| 193 | UHS | UNIVERSAL HEALTH SERVICES INC | Health Care | 10.5 | 1.31 | 12 | 12.8 |  | 7.5 | 0.65 | -0.5 | -0.4 |
| 194 | GMED | GLOBUS MEDICAL INC | Health Care | 10.5 | 2.56 | 11 |  | CHEAP_VS_OWN | 19.3 | 0.50 | -0.0 | -0.0 |
| 195 | ALSN | Allison Transmission Holdings In | Consumer Discretionary | 10.4 | 1.76 | 12 | 7.3 |  | 18.2 | 1.80 | +1.2 | +0.7 |
| 196 | EGP | EASTGROUP PROPERTIES INC | Real Estate | 10.4 | 1.40 | 12 |  | FIN | 32.6 | 0.88 | -0.4 | -0.6 |
| 197 | FIVE | FIVE BELOW, INC | Consumer Discretionary | 10.3 | 1.67 | 12 | 962.9 | CHEAP_VS_OWN | 16.0 | 0.51 | +0.3 | +0.4 |
| 198 | LTH | Life Time Group Holdings, Inc. | Consumer Discretionary | 10.1 | 1.55 | 12 | 5.6 |  | 24.4 | 0.69 |  |  |
| 199 | DECK | DECKERS OUTDOOR CORP | Consumer Discretionary | 10.1 | 1.43 | 12 | 506.8 | CHEAP_VS_OWN | 10.1 | 0.48 | -2.2 | -2.5 |
| 200 | CTRE | CareTrust REIT, Inc. | Real Estate | 10.0 | 2.93 | 12 | 8.4 | FIN | 24.2 | 0.68 | +1.2 | +0.9 |
| 201 | DRS | Leonardo DRS, Inc. | Industrials | 9.8 | 1.43 | 12 |  |  | 27.0 | 0.85 | -0.9 | -2.0 |
| 202 | SF | STIFEL FINANCIAL CORP | Finance | 9.8 | 1.34 | 12 | 2.1 | FIN | 10.9 | 0.75 | -1.9 | -1.8 |
| 203 | TGTX | TG THERAPEUTICS, INC. | Health Care | 9.8 | 4.73 | 10 | 5.1 |  | 98.0 |  | +2.2 | +0.9 |
| 204 | RHP | Ryman Hospitality Properties, In | Real Estate | 9.7 | 1.34 | 12 | 2.2 | FIN | 33.9 | 1.38 | +1.7 | +0.7 |
| 205 | ADC | AGREE REALTY CORP | Real Estate | 9.4 | 1.59 | 12 | 2.6 | FIN | 37.4 | 0.95 | +0.2 | +0.2 |
| 206 | AA | Alcoa Corp | Industrials | 9.4 | 1.35 | 10 | 7.7 | CHEAP_VS_OWN | 6.2 | 0.55 | -0.9 | -0.9 |
| 207 | PCTY | Paylocity Holding Corp | Technology | 9.4 | 1.46 | 12 | 69.3 |  | 35.1 | 0.67 | -0.0 | -0.1 |
| 208 | PODD | INSULET CORP | Health Care | 9.4 | 2.05 | 12 | 9.3 | CHEAP_VS_OWN | 22.0 | 0.24 | -1.9 | -2.0 |
| 209 | EAT | BRINKER INTERNATIONAL, INC | Consumer Discretionary | 8.9 | 1.42 | 12 | 15.3 |  | 18.9 | 1.08 | +1.9 | +1.0 |
| 210 | CELH | Celsius Holdings, Inc. | Consumer Staples | 8.9 | 2.76 | 10 | 3.1 | RESTATE CHEAP_VS_OWN | 39.3 | 0.32 | -1.3 | -1.4 |
| 211 | KNSL | Kinsale Capital Group, Inc. | Finance | 8.9 | 1.76 | 12 | 60.6 | FIN | 17.2 | 0.59 | -1.5 | -1.6 |
| 212 | RMBS | RAMBUS INC | Technology | 8.9 | 1.73 | 12 |  |  | 34.0 | 0.97 | -0.8 | -1.9 |
| 213 | HLI | HOULIHAN LOKEY, INC. | Finance | 8.8 | 1.43 | 12 |  | FIN | 22.1 | 0.79 | -2.3 | -2.6 |
| 214 | STRL | STERLING INFRASTRUCTURE, INC. | Industrials | 8.7 | 2.43 | 12 | 22.8 |  | 16.1 | 0.77 | -0.6 | -1.2 |
| 215 | DOCN | DigitalOcean Holdings, Inc. | Technology | 8.7 | 1.63 | 11 | 17.2 | RESTATE | 246.7 |  |  |  |
| 216 | AEIS | ADVANCED ENERGY INDUSTRIES INC | Technology | 8.5 | 1.30 | 11 | 10.1 |  | 30.1 | 0.97 | -0.1 | -0.1 |
| 217 | MORN | Morningstar, Inc. | Finance | 8.5 | 1.33 | 12 | 14.1 | FIN CHEAP_VS_OWN | 20.1 | 0.36 | -0.9 | -0.9 |
| 218 | ONTO | ONTO INNOVATION INC. | Industrials | 8.5 | 1.54 | 10 |  |  | 636.1 | 10.73 |  |  |
| 219 | SANM | SANMINA CORP | Technology | 8.4 | 1.63 | 12 | 6.2 | RESTATE | 23.2 | 1.47 | +0.6 | +0.3 |
| 220 | DUOL | Duolingo, Inc. | Technology | 8.3 | 2.44 | 12 |  |  | 54.0 |  |  |  |
| 221 | CORT | CORCEPT THERAPEUTICS INC | Health Care | 8.2 | 2.14 | 11 |  |  | 58.7 | 1.73 | +0.3 | -0.0 |
| 222 | QLYS | QUALYS, INC. | Technology | 8.1 | 1.33 | 12 |  |  | 38.7 | 1.11 | +3.2 | +2.1 |
| 223 | HQY | HEALTHEQUITY, INC. | Consumer Discretionary | 7.9 | 1.43 | 12 | 6.2 | CHEAP_VS_OWN | 31.9 | 0.43 | +0.4 | +0.3 |
| 224 | JEF | Jefferies Financial Group Inc. | Finance | 7.9 | 1.68 | 12 | 1.3 | FIN |  |  | -2.7 | -2.7 |
| 225 | FCFS | FirstCash Holdings, Inc. | Consumer Discretionary | 7.7 | 1.41 | 12 | 4.3 |  | 19.6 | 0.89 | +0.6 | +0.5 |
| 226 | AWI | ARMSTRONG WORLD INDUSTRIES INC | Industrials | 7.5 | 1.36 | 12 | 13.1 |  | 24.0 | 1.05 | +0.7 | +0.5 |
| 227 | ANF | ABERCROMBIE & FITCH CO /DE/ | Consumer Discretionary | 7.5 | 1.36 | 12 |  |  | 13.7 | 1.07 | +1.8 | +0.4 |
| 228 | ESI | Element Solutions Inc | Industrials | 7.4 | 1.50 | 12 |  |  | 36.0 | 1.37 | -0.6 | -0.8 |
| 229 | VCTR | Victory Capital Holdings, Inc. | Finance | 7.4 | 1.95 | 12 | 7.5 | FIN | 22.0 | 1.60 | +3.4 | +1.6 |
| 230 | APPF | APPFOLIO INC | Technology | 7.3 | 1.90 | 12 |  |  | 43.2 | 0.87 | -0.8 | -0.8 |
| 231 | FSS | FEDERAL SIGNAL CORP /DE/ | Industrials | 7.3 | 1.53 | 12 | 24.2 |  | 24.7 | 0.90 | +0.2 | -0.8 |
| 232 | YOU | Clear Secure, Inc. | Technology | 7.2 | 1.86 | 12 |  |  |  |  |  |  |
| 233 | CAVA | CAVA GROUP, INC. | Consumer Discretionary | 7.2 | 2.11 | 12 | 337.1 |  | 111.3 |  |  |  |
| 234 | SPXC | SPX Technologies, Inc. | Industrials | 7.1 | 1.53 | 12 | 8.4 | CHEAP_VS_OWN | 23.9 | 0.54 | -2.1 | -2.5 |
| 235 | AAON | AAON, INC. | Industrials | 7.1 | 2.02 | 12 | 8.8 | RESTATE | 36.1 | 0.74 | -1.2 | -1.4 |
| 236 | IESC | IES Holdings, Inc. | Industrials | 7.0 | 1.88 | 12 | 175.7 |  | 13.3 | 0.62 | -0.5 | -0.7 |
| 237 | TRNO | Terreno Realty Corp | Finance | 7.0 | 1.66 | 12 |  | FIN | 18.9 | 0.66 | -0.4 | -0.5 |
| 238 | TTD | Trade Desk, Inc. | Technology | 7.0 | 1.63 | 12 | 593.5 | CHEAP_VS_OWN | 21.6 | 0.10 | -1.8 | -2.2 |
| 239 | CVLT | COMMVAULT SYSTEMS INC | Technology | 6.9 | 1.57 | 12 | 111.3 |  | 88.2 | 1.06 | +0.8 | +0.3 |
| 240 | ESE | ESCO TECHNOLOGIES INC | Telecommunications | 6.9 | 1.38 | 12 | 12.4 |  | 39.2 | 1.33 | +0.1 | +0.2 |
| 241 | ELF | e.l.f. Beauty, Inc. | Consumer Discretionary | 6.8 | 2.53 | 11 | 2.0 |  | 79.3 | 1.09 | -0.5 | -1.0 |
| 242 | IDCC | InterDigital, Inc. | Miscellaneous | 6.7 | 1.46 | 12 | 28.6 | FIN | 29.1 | 1.50 | -0.1 | -0.1 |
| 243 | EXLS | ExlService Holdings, Inc. | Consumer Discretionary | 6.7 | 1.47 | 12 | 18.5 |  | 26.3 | 0.81 | -0.0 | -0.6 |
| 244 | GATX | GATX CORP | Consumer Discretionary | 6.5 | 1.62 | 12 | 1.7 |  | 17.2 | 0.87 | +0.7 | -0.1 |
| 245 | TTMI | TTM TECHNOLOGIES INC | Technology | 6.5 | 1.68 | 12 | 5.7 |  | 24.5 | 0.74 | -0.4 | +0.2 |
| 246 | GXO | GXO Logistics, Inc. | Consumer Discretionary | 6.4 | 1.43 | 10 | 1.9 |  | 48.8 | 1.19 |  |  |
| 247 | SM | SM Energy Co | Energy | 6.4 | 2.81 | 11 | 5.8 |  | 6.6 | 1.21 | -1.2 | -0.9 |
| 248 | TEX | TEREX CORP | Industrials | 6.4 | 1.45 | 10 | 2.7 |  | 28.6 | 2.61 | -0.7 | -0.7 |
| 249 | JBTM | JBT MAREL Corp | Industrials | 6.3 | 2.17 | 10 | 1.7 |  | 32.6 | 1.23 | -0.2 | -0.1 |
| 250 | NXST | NEXSTAR MEDIA GROUP, INC. | Industrials | 6.3 | 1.33 | 11 | 2.3 |  | 18.4 | 1.90 | -0.1 | -0.4 |
| 251 | OWL | BLUE OWL CAPITAL INC. | Finance | 6.2 | 1.88 | 12 | 3.2 | FIN CHEAP_VS_OWN | 63.7 | 0.46 |  |  |
| 252 | EPRT | ESSENTIAL PROPERTIES REALTY TRUS | Real Estate | 6.2 | 1.90 | 12 | 3.6 | FIN | 22.8 | 0.93 | -1.1 | -1.0 |
| 253 | KTOS | KRATOS DEFENSE & SECURITY SOLUTI | Industrials | 6.1 | 1.63 | 11 | 2.7 |  | 272.5 | 0.81 | -1.1 | -0.6 |
| 254 | CHRD | Chord Energy Corp | Energy | 6.1 | 1.70 | 11 | 3.8 |  | 7.1 | 1.07 | -1.4 | -1.0 |
| 255 | URBN | URBAN OUTFITTERS INC | Consumer Discretionary | 6.1 | 1.31 | 12 | 123.2 |  | 10.6 | 0.78 | +0.4 | +0.2 |
| 256 | VICR | VICOR CORP | Technology | 6.1 | 1.34 | 10 |  | CHEAP_VS_OWN | 33.3 | 0.47 | +0.0 | +0.5 |
| 257 | FORM | FORMFACTOR INC | Technology | 6.0 | 1.48 | 12 | 109.5 |  | 35.0 | 0.81 | +0.1 | +0.2 |
| 258 | SIGI | SELECTIVE INSURANCE GROUP INC | Finance | 5.9 | 1.33 | 11 | 13.0 | FIN | 12.0 | 0.65 | +0.1 | -0.0 |
| 259 | OLLI | Ollie's Bargain Outlet Holdings, | Consumer Discretionary | 5.8 | 1.43 | 12 | 651.3 |  | 21.7 | 0.70 | +0.1 | +0.2 |
| 260 | RLI | RLI CORP | Finance | 5.7 | 1.35 | 12 | 95.4 | FIN | 14.6 | 0.82 | -1.5 | -1.5 |
| 261 | DOCS | Doximity, Inc. | Technology | 5.7 | 1.48 | 12 |  |  | 42.8 | 0.89 |  |  |
| 262 | SBRA | Sabra Health Care REIT, Inc. | Real Estate | 5.7 | 1.42 | 11 | 2.4 | FIN | 77.7 | 1.94 | +1.6 | +1.4 |
| 263 | MGY | Magnolia Oil & Gas Corp | Energy | 5.6 | 1.33 | 12 | 14.8 |  | 9.4 | 0.83 | -2.1 | -1.4 |
| 264 | PSMT | PRICESMART INC | Consumer Discretionary | 5.6 | 1.33 | 12 | 22.5 |  | 33.5 | 1.54 | +2.3 | +1.8 |
| 265 | ESNT | Essent Group Ltd. | Finance | 5.5 | 1.33 | 12 | 27.3 | FIN | 8.5 | 1.03 | +0.1 | +0.0 |
| 266 | NJR | NEW JERSEY RESOURCES CORP | Utilities | 5.5 | 1.40 | 10 | 3.8 | UTIL | 14.8 | 0.88 | +0.6 | +0.4 |
| 267 | LIVN | LivaNova PLC | Health Care | 5.4 | 1.35 | 10 | 6.4 | CHEAP_VS_OWN | 28.2 | 0.28 | +3.0 | +2.6 |
| 268 | POWL | POWELL INDUSTRIES INC | Energy | 5.4 | 1.80 | 12 |  |  | 24.7 | 0.94 | +0.3 | +0.1 |
| 269 | SKY | Champion Homes, Inc. | Consumer Discretionary | 5.3 | 1.36 | 12 | 33.4 |  | 29.6 | 1.47 | +0.3 | -0.5 |
| 270 | MMSI | MERIT MEDICAL SYSTEMS INC | Health Care | 5.3 | 1.31 | 12 | 8.8 |  | 33.4 | 0.71 | -0.5 | -0.6 |
| 271 | BGC | BGC Group, Inc. | Finance | 5.3 | 1.74 | 12 | 3.0 | FIN | 22.7 | 0.64 | +0.6 | +0.3 |
| 272 | MTDR | Matador Resources Co | Energy | 5.3 | 1.61 | 11 | 6.2 |  | 7.4 | 0.97 | -1.9 | -1.3 |
| 273 | VIRT | Virtu Financial, Inc. | Finance | 5.2 | 1.96 | 12 | 9.2 | FIN | 8.7 | 0.92 | +2.0 | +1.5 |
| 274 | RYAN | RYAN SPECIALTY HOLDINGS, INC. | Finance | 5.2 | 1.64 | 11 | 2.5 | FIN |  |  |  |  |
| 275 | DY | DYCOM INDUSTRIES INC | Industrials | 5.2 | 1.81 | 12 | 6.9 |  | 16.4 | 0.67 | -2.1 | -2.5 |
| 276 | SEZL | Sezzle Inc. | Finance | 5.1 | 3.91 | 12 | 11.5 | RESTATE | 29.1 | 1.05 |  |  |
| 277 | ORA | ORMAT TECHNOLOGIES, INC. | Utilities | 5.0 | 1.53 | 12 | 1.5 | UTIL | 37.7 | 0.76 | -1.1 | -1.1 |
| 278 | INSW | International Seaways, Inc. | Consumer Discretionary | 4.9 | 1.33 | 12 |  |  | 4.6 | 0.85 | +2.0 | +1.0 |
| 279 | VVV | VALVOLINE INC | Industrials | 4.9 | 1.43 | 11 | 3.1 |  | 57.3 | 3.48 | -0.6 | -0.7 |
| 280 | CUZ | COUSINS PROPERTIES INC | Real Estate | 4.9 | 1.31 | 10 | 4.2 | FIN | 327.4 | 6.81 | +1.1 | +1.2 |
| 281 | CHEF | Chefs' Warehouse, Inc. | Consumer Discretionary | 4.7 | 1.38 | 12 | 3.8 |  | 46.9 | 1.10 | +2.7 | +1.4 |
| 282 | OPCH | Option Care Health, Inc. | Health Care | 4.7 | 1.37 | 12 | 5.2 |  | 22.9 | 0.90 | -0.6 | -0.7 |
| 283 | BROS | Dutch Bros Inc. | Consumer Discretionary | 4.7 | 2.20 | 11 | 4.1 | CHEAP_VS_OWN | 43.4 | 0.31 |  |  |
| 284 | AROC | Archrock, Inc. | Utilities | 4.7 | 1.57 | 12 | 3.6 | UTIL CHEAP_VS_OWN | 13.7 | 0.51 | -0.5 | -0.4 |
| 285 | RITM | Rithm Capital Corp. | Real Estate | 4.6 | 1.56 | 11 | 1.5 | RESTATE FIN | 13.2 | 1.69 | -0.4 | -0.6 |
| 286 | CSW | CSW INDUSTRIALS, INC. | Industrials | 4.6 | 1.62 | 12 | 8.1 |  | 36.4 | 1.05 | -1.0 | -1.7 |
| 287 | RDN | RADIAN GROUP INC | Finance | 4.5 | 1.60 | 12 | 12.6 | FIN | 8.8 | 1.07 | -0.0 | -0.1 |
| 288 | BMI | BADGER METER INC | Industrials | 4.5 | 1.32 | 12 |  |  | 36.6 | 0.74 | -1.4 | -1.6 |
| 289 | SFM | Sprouts Farmers Market, Inc. | Consumer Staples | 4.5 | 1.36 | 12 | 379.3 |  | 9.4 | 0.59 | -2.1 | -2.6 |
| 290 | CRVL | CORVEL CORP | Finance | 4.5 | 1.35 | 12 |  | FIN | 37.6 | 0.76 | -0.5 | -0.8 |
| 291 | PAY | Paymentus Holdings, Inc. | Consumer Discretionary | 4.5 | 2.44 | 12 |  | CHEAP_VS_OWN | 46.9 | 0.48 |  |  |
| 292 | SNEX | StoneX Group Inc. | Finance | 4.4 | 2.67 | 12 | 1.4 | FIN | 8.8 | 0.78 | -1.4 | -2.4 |
| 293 | AIR | AAR CORP | Industrials | 4.4 | 1.67 | 10 | 4.4 |  | 22.4 | 0.78 | +0.9 | +0.3 |
| 294 | WHD | Cactus, Inc. | Consumer Discretionary | 4.3 | 1.52 | 12 | 360.4 |  |  |  | -0.3 | -0.4 |
| 295 | HLNE | Hamilton Lane INC | Finance | 4.3 | 1.77 | 12 | 40.1 | FIN |  |  | -2.3 | -2.5 |
| 296 | WING | Wingstop Inc. | Consumer Discretionary | 4.3 | 1.67 | 12 | 3.4 | CHEAP_VS_OWN | 37.0 | 0.43 | -1.7 | -1.7 |
| 297 | PLMR | Palomar Holdings, Inc. | Finance | 4.3 | 3.43 | 12 | 647.4 | FIN | 20.4 | 0.82 |  |  |
| 298 | ROAD | Construction Partners, Inc. | Industrials | 4.3 | 2.35 | 10 | 2.7 | CHEAP_VS_OWN | 30.1 | 0.45 | -1.6 | -2.0 |
| 299 | FIGS | FIGS, Inc. | Consumer Discretionary | 4.3 | 1.37 | 10 |  |  | 57.9 | 0.76 |  |  |
| 300 | MTRN | MATERION Corp | Industrials | 4.2 | 1.32 | 11 | 3.7 |  | 41.8 | 1.47 | +1.2 | +0.9 |
| 301 | OPLN | OPENLANE, Inc. | Consumer Discretionary | 4.2 | 1.31 | 12 | 10.9 |  | 22.0 | 0.72 | +1.6 | +1.4 |
| 302 | AGX | ARGAN INC | Consumer Discretionary | 4.2 | 2.56 | 12 |  |  | 20.7 | 0.80 | -0.0 | +0.4 |
| 303 | MCY | MERCURY GENERAL CORP | Finance | 4.1 | 1.39 | 10 | 24.6 | FIN | 6.4 | 0.62 | -0.0 | +0.2 |
| 304 | ENVA | Enova International, Inc. | Finance | 4.1 | 1.81 | 12 | 2.2 | LENDER | 11.5 | 1.03 | +0.8 | +0.0 |
| 305 | PLNT | Planet Fitness, Inc. | Consumer Discretionary | 4.0 | 1.35 | 12 | 3.9 |  |  |  | -1.9 | -1.9 |
| 306 | BOOT | Boot Barn Holdings, Inc. | Consumer Discretionary | 4.0 | 1.42 | 12 | 213.7 |  | 16.1 | 0.88 | -1.5 | -1.4 |
| 307 | PIPR | PIPER SANDLER COMPANIES | Finance | 4.0 | 1.63 | 12 | 77.4 | FIN CHEAP_VS_OWN | 13.2 | 0.55 | -2.5 | -2.5 |
| 308 | AVNT | AVIENT CORP | Industrials | 4.0 | 1.42 | 11 |  |  | 22.1 | 1.03 | +0.1 | +0.1 |
| 309 | LAZ | Lazard, Inc. | Finance | 3.8 | 1.35 | 12 | 4.1 | FIN | 21.1 | 1.24 | -1.7 | -1.6 |
| 310 | CVSA | Covista Inc. | Real Estate | 3.7 | 1.37 | 12 | 8.4 |  | 15.3 | 0.80 | +0.1 | +0.1 |
| 311 | HNI | HNI CORP | Consumer Discretionary | 3.6 | 2.28 | 10 | 5.0 |  | 167.7 | 8.19 | +0.8 | +0.7 |
| 312 | JOE | ST JOE Co | Real Estate | 3.6 | 1.49 | 12 | 4.9 | FIN | 30.4 | 0.86 | -0.4 | -0.8 |
| 313 | TDW | TIDEWATER INC | Consumer Discretionary | 3.5 | 1.53 | 11 | 4.3 |  | 13.3 | 0.71 | -0.6 | -0.6 |
| 314 | PRVA | Privia Health Group, Inc. | Health Care | 3.4 | 1.54 | 12 | 136.4 |  | 100.0 | 0.68 |  |  |
| 315 | LRN | Stride, Inc. | Real Estate | 3.4 | 1.34 | 12 | 43.2 |  | 11.2 | 0.69 | -1.1 | -1.2 |
| 316 | DAVE | Dave Inc./DE | Finance | 3.3 | 2.81 | 12 | 24.9 | RESTATE LENDER | 19.2 |  |  |  |
| 317 | CPK | CHESAPEAKE UTILITIES CORP | Utilities | 3.3 | 1.50 | 12 | 3.5 | UTIL | 21.4 | 0.90 | +0.1 | +0.0 |
| 318 | HGV | Hilton Grand Vacations Inc. | Consumer Discretionary | 3.3 | 1.50 | 10 | 1.6 | CHEAP_VS_OWN | 8.3 | 0.41 | -0.6 | -0.6 |
| 319 | PJT | PJT Partners Inc. | Finance | 3.2 | 1.66 | 12 |  | FIN |  |  | -1.8 | -2.1 |
| 320 | OSIS | OSI SYSTEMS INC | Technology | 3.2 | 1.40 | 12 | 10.7 |  | 22.1 | 0.89 | -0.4 | -0.3 |
| 321 | USLM | UNITED STATES LIME & MINERALS IN | Industrials | 3.2 | 1.39 | 12 | 1349.2 |  | 24.1 | 1.04 | -0.2 | -0.9 |
| 322 | PFSI | PennyMac Financial Services, Inc | Finance | 3.2 | 1.48 | 11 | 1.6 | LENDER | 13.8 | 1.03 | -3.0 | -2.7 |
| 323 | COCO | Vita Coco Company, Inc. | Consumer Staples | 3.2 | 1.60 | 12 |  |  | 27.9 | 0.75 |  |  |
| 324 | CWT | Watermark Utilities | Utilities | 3.2 | 1.32 | 12 | 2.8 | UTIL | 22.5 | 0.99 | +0.4 | +0.4 |
| 325 | OSW | ONESPAWORLD HOLDINGS Ltd | Consumer Discretionary | 3.2 | 1.34 | 11 | 13.4 |  | 37.5 | 1.13 | +2.5 | +1.3 |
| 326 | AGYS | AGILYSYS INC | Technology | 3.1 | 1.58 | 12 | 87.3 | CHEAP_VS_OWN | 70.9 | 0.53 | -0.4 | -1.0 |
| 327 | TMDX | TransMedics Group, Inc. | Health Care | 3.1 | 3.79 | 12 | 10.1 |  | 24.7 |  |  |  |
| 328 | ACAD | ACADIA PHARMACEUTICALS INC | Health Care | 3.1 | 1.90 | 12 |  |  | 8.5 |  | +0.1 | +0.0 |
| 329 | SKYW | SKYWEST INC | Consumer Discretionary | 3.1 | 1.49 | 12 | 5.8 |  | 7.8 | 0.59 | -0.5 | -0.1 |
| 330 | AAMI | Acadian Asset Management Inc. | Finance | 3.0 | 1.71 | 12 |  | FIN | 25.1 | 1.89 | +2.4 | +1.4 |
| 331 | FOUR | Shift4 Payments, Inc. | Consumer Discretionary | 3.0 | 2.05 | 12 | 23.4 | RESTATE |  |  |  |  |
| 332 | FRPT | Freshpet, Inc. | Consumer Staples | 2.9 | 1.68 | 10 | 6.6 |  | 23.4 |  | -0.7 | -0.8 |
| 333 | NHC | NATIONAL HEALTHCARE CORP | Health Care | 2.9 | 1.43 | 12 | 18.3 |  | 25.5 | 1.16 | +1.3 | +1.2 |
| 334 | HURN | Huron Consulting Group Inc. | Consumer Discretionary | 2.9 | 1.36 | 12 | 5.2 |  | 27.1 | 1.09 | +1.8 | +0.8 |
| 335 | SHAK | Shake Shack Inc. | Consumer Discretionary | 2.9 | 1.55 | 10 | 29.0 | RESTATE CHEAP_VS_OWN | 66.2 | 0.38 | -1.1 | -0.9 |
| 336 | ACMR | ACM Research, Inc. | Technology | 2.8 | 2.29 | 12 | 15.7 |  | 23.9 | 1.26 | -0.4 | -0.3 |
| 337 | ADMA | ADMA BIOLOGICS, INC. | Health Care | 2.8 | 2.22 | 11 | 21.1 |  | 16.4 |  | -0.5 | -0.2 |
| 338 | CENX | CENTURY ALUMINUM CO | Industrials | 2.8 | 1.36 | 10 | 4.3 | RESTATE CHEAP_VS_OWN | 3.3 | 0.33 | -0.6 | -0.3 |
| 339 | NMIH | NMI Holdings, Inc. | Finance | 2.7 | 1.32 | 12 | 16.9 | FIN | 7.2 | 0.91 | -0.4 | -0.3 |
| 340 | SPSC | SPS COMMERCE INC | Technology | 2.7 | 1.52 | 12 |  | CHEAP_VS_OWN | 33.9 | 0.36 | -1.6 | -1.6 |
| 341 | CXW | CoreCivic, Inc. | Real Estate | 2.7 | 1.41 | 12 | 3.5 | FIN CHEAP_VS_OWN | 2.0 | 0.10 | +1.9 | +1.4 |
| 342 | SKWD | Skyward Specialty Insurance Grou | Finance | 2.7 | 2.18 | 12 | 28.3 | FIN | 14.0 | 0.94 |  |  |
| 343 | NMRK | NEWMARK GROUP, INC. | Finance | 2.7 | 1.59 | 10 | 4.2 | FIN CHEAP_VS_OWN | 12.7 | 0.46 | -1.2 | -0.9 |
| 344 | GCMG | GCM Grosvenor Inc. | Finance | 2.6 | 1.36 | 12 | 4.7 | FIN CHEAP_VS_OWN | 21.5 | 0.30 |  |  |
| 345 | TGLS | Tecnoglass Holdings Inc. | Consumer Discretionary | 2.5 | 1.60 | 12 | 38.7 |  | 25.8 | 2.05 | -0.8 | -1.2 |
| 346 | UFPT | UFP TECHNOLOGIES INC | Health Care | 2.5 | 1.67 | 12 | 9.4 |  | 32.6 | 0.99 | +0.8 | -0.7 |
| 347 | FCPT | Four Corners Property Trust, Inc | Real Estate | 2.5 | 1.30 | 12 |  | FIN | 20.8 | 0.91 | -1.1 | -1.1 |
| 348 | PAYO | Payoneer Global Inc. | Consumer Discretionary | 2.5 | 1.38 | 11 |  |  | 51.4 | 1.71 |  |  |
| 349 | DXPE | DXP ENTERPRISES INC | Industrials | 2.4 | 1.32 | 12 | 3.3 |  | 25.8 | 1.39 | +1.3 | +0.8 |
| 350 | IVT | InvenTrust Properties Corp. | Real Estate | 2.4 | 1.30 | 11 | 1.9 | FIN CHEAP_VS_OWN | 84.8 | 0.55 | -0.6 | -0.4 |
| 351 | SHOO | STEVEN MADDEN, LTD. | Consumer Discretionary | 2.4 | 1.47 | 11 | 6.9 |  | 13.3 | 0.79 | -1.0 | -0.9 |
| 352 | HCI | HCI Group, Inc. | Finance | 2.3 | 1.93 | 12 | 47.9 | FIN | 7.4 | 0.66 | +0.8 | +0.3 |
| 353 | ADUS | Addus HomeCare Corp | Health Care | 2.2 | 1.46 | 12 | 10.2 |  | 20.0 | 0.74 | +0.3 | +0.2 |
| 354 | APAM | Artisan Partners Asset Managemen | Finance | 2.1 | 1.32 | 12 | 51.2 | FIN | 7.5 | 0.66 | -1.5 | -1.6 |
| 355 | ECPG | ENCORE CAPITAL GROUP INC | Finance | 2.1 | 1.68 | 10 | 2.4 | LENDER | 6.5 | 0.97 | +2.5 | +1.8 |
| 356 | EZPW | EZCORP INC | Consumer Discretionary | 2.1 | 1.62 | 12 | 7.7 |  | 11.9 | 0.80 | +0.8 | +0.6 |
| 357 | LPG | DORIAN LPG LTD. | Consumer Discretionary | 2.1 | 1.38 | 12 | 7.2 | CHEAP_VS_OWN | 4.3 | 0.51 | +1.1 | +0.1 |
| 358 | HRMY | Harmony Biosciences Holdings, In | Health Care | 2.0 | 1.83 | 12 | 14.2 |  | 11.4 | 0.85 |  |  |
| 359 | AUPH | Aurinia Pharmaceuticals Inc. | Health Care | 1.9 | 2.03 | 10 |  |  | 6.3 |  | +0.6 | +0.7 |
| 360 | BRBR | BELLRING BRANDS, INC. | Consumer Staples | 1.9 | 1.44 | 12 | 3.5 | CHEAP_VS_OWN | 13.3 | 0.41 |  |  |
| 361 | GTY | GETTY REALTY CORP /MD/ | Finance | 1.8 | 1.33 | 12 | 2.7 | FIN | 16.6 | 0.77 | -1.0 | -1.0 |
| 362 | EVTC | EVERTEC, Inc. | Technology | 1.7 | 1.59 | 12 | 2.9 |  | 19.2 | 1.11 | -0.8 | -0.8 |
| 363 | LMAT | LEMAITRE VASCULAR INC | Health Care | 1.7 | 1.45 | 12 | 13.1 |  | 27.0 | 0.58 | -2.3 | -2.3 |
| 364 | ASTH | Astrana Health, Inc. | Consumer Discretionary | 1.7 | 2.95 | 11 | 1.7 | RESTATE | 28.0 | 0.84 | -0.6 | -0.8 |
| 365 | KALU | KAISER ALUMINUM CORP | Industrials | 1.6 | 1.43 | 12 | 3.8 | CHEAP_VS_OWN | 7.6 | 0.31 | -0.1 | +0.1 |
| 366 | LEU | CENTRUS ENERGY CORP | Industrials | 1.6 | 1.33 | 10 | 4.0 |  | 22.5 | 1.51 | -1.9 | -2.8 |
| 367 | GSHD | Goosehead Insurance, Inc. | Finance | 1.5 | 1.66 | 12 | 3.4 | RESTATE FIN CHEAP_VS_OWN | 36.2 | 0.24 | -1.0 | -1.3 |
| 368 | SAFT | SAFETY INSURANCE GROUP INC | Finance | 1.5 | 1.43 | 11 | 89.3 | FIN | 21.7 | 1.21 | +2.8 | +2.7 |
| 369 | PRGS | PROGRESS SOFTWARE CORP /MA | Technology | 1.5 | 1.48 | 12 | 2.4 |  | 17.1 | 0.60 | -1.7 | -1.7 |
| 370 | CRAI | CRA INTERNATIONAL, INC. | Consumer Discretionary | 1.5 | 1.36 | 12 | 17.8 | S5 | 29.3 | 1.37 | +1.7 | -0.1 |
| 371 | USPH | U S PHYSICAL THERAPY INC /NV | Health Care | 1.4 | 1.42 | 12 | 9.2 |  | 60.4 | 1.51 | +1.3 | +1.3 |
| 372 | CDRE | Cadre Holdings, Inc. | Health Care | 1.4 | 1.52 | 12 | 3.8 |  | 36.6 | 1.05 |  |  |
| 373 | BL | BLACKLINE, INC. | Technology | 1.4 | 1.30 | 12 | 3.8 |  | 38.0 | 0.80 | -0.9 | -1.8 |
| 374 | STC | STEWART INFORMATION SERVICES COR | Finance | 1.4 | 1.45 | 12 | 10.3 | FIN | 11.4 | 0.61 | -2.3 | -2.2 |
| 375 | GLP | GLOBAL PARTNERS LP | Energy | 1.4 | 1.42 | 11 | 1.8 |  |  |  | -2.4 | -1.8 |
| 376 | PAHC | PHIBRO ANIMAL HEALTH CORP | Health Care | 1.4 | 1.58 | 12 | 4.6 |  | 13.3 | 0.64 | +0.6 | +0.8 |
| 377 | DMLP | DORCHESTER MINERALS, L.P. | Energy | 1.3 | 1.37 | 12 |  |  | 12.2 | 1.00 | -1.5 | -1.3 |
| 378 | BLBD | Blue Bird Corp | Consumer Discretionary | 1.2 | 1.59 | 12 | 29.1 | CHEAP_VS_OWN | 4.5 | 0.32 | -1.4 | -0.8 |
| 379 | UMH | UMH PROPERTIES, INC. | Real Estate | 1.2 | 1.31 | 11 |  | FIN | 62.4 | 1.04 | -0.9 | -1.0 |
| 380 | PNTG | Pennant Group, Inc. | Health Care | 1.2 | 2.24 | 12 | 10.6 |  | 35.0 | 0.82 |  |  |
| 381 | UFCS | UNITED FIRE GROUP INC | Finance | 1.2 | 1.39 | 11 | 14.1 | FIN | 9.1 | 0.84 | +1.7 | +1.7 |
| 382 | UTI | UNIVERSAL TECHNICAL INSTITUTE IN | Real Estate | 1.2 | 1.48 | 12 | 11.4 |  | 36.6 | 1.15 | -1.2 | -1.3 |
| 383 | ATLC | Atlanticus Holdings Corp | Finance | 1.2 | 2.63 | 12 | 1.5 | LENDER | 6.8 | 0.82 | +0.4 | -0.5 |
| 384 | GOLD | Gold.com, Inc. | Industrials | 1.2 | 2.54 | 10 | 2.8 |  | 12.9 | 1.24 | -0.4 | -0.8 |
| 385 | NPK | NATIONAL PRESTO INDUSTRIES INC | Industrials | 1.1 | 1.61 | 12 | 48.4 | S5 | 20.0 | 0.96 | +2.8 | +2.3 |
| 386 | WLDN | Willdan Group, Inc. | Consumer Discretionary | 1.1 | 1.66 | 12 | 8.2 | CHEAP_VS_OWN | 17.9 | 0.53 | +0.3 | +0.6 |
| 387 | RPC | Ridgepost Capital, Inc. | Finance | 1.1 | 1.38 | 11 | 2.4 | FIN CHEAP_VS_OWN | 30.4 | 0.50 |  |  |
| 388 | EVER | EverQuote, Inc. | Technology | 1.1 | 2.49 | 11 |  |  | 9.5 |  | +1.0 | +0.8 |
| 389 | XPEL | XPEL, Inc. | Industrials | 1.1 | 1.41 | 12 | 703.9 |  | 18.4 | 0.68 |  |  |
| 390 | RDVT | Red Violet, Inc. | Technology | 1.1 | 1.78 | 11 |  |  | 55.4 | 0.79 | +1.6 | +0.8 |
| 391 | IRMD | IRADIMED CORP | Health Care | 1.0 | 1.42 | 12 |  |  | 43.3 | 1.10 | +0.1 | -0.3 |
| 392 | LQDT | LIQUIDITY SERVICES INC | Consumer Discretionary | 1.0 | 1.52 | 12 |  |  | 28.6 | 0.95 | -0.3 | -0.7 |
| 393 | INOD | INNODATA INC | Technology | 1.0 | 4.38 | 11 | 174.1 | CHEAP_VS_OWN | 21.2 | 0.36 | -1.5 | -1.8 |
| 394 | TRNS | TRANSCAT INC | Industrials | 1.0 | 1.50 | 11 |  |  | 226.3 | 3.65 | -0.1 | -0.6 |

## 7. Spot checks

Second source: Nasdaq.com company financials (api.nasdaq.com/api/company/<T>/financials: last 4 quarters and last 4 fiscal
years of the income statement), fetched 12-Dec-2026; Nasdaq screener for market cap and last price (snapshot date not stated).
Sample: seeded random draw (seed 20261212, `tools/universe/us_step1_spotcheck.py`) of 5 shortlisted and 5 excluded companies
(size exclusions left out because they are mechanical). Raw responses: `data_us/spotcheck_nasdaq/`, table: `us_step1_spotcheck_2026-12.json`.

| Group | Ticker | Reason / flags | Ours (SEC): TTM rev $m / TTM NI $m / rev x3y (TTM vs TTM) / mcap $bn | Nasdaq: TTM rev / TTM NI / profitable q of 4 / FY rev x3y (FYs) / mcap $bn | Verdict |
|---|---|---|---|---|---|
| shortlist | TPL | SHORTLIST FIN | 968 / 588 / 1.57 / 17.6 | 968 / 588 / 4 / 1.2 (12/31/2022 -> 12/31/2025) / 18.5 | rev +0.0%; NI +0.1%; mcap -5% |
| shortlist | SGI | SHORTLIST  | 7,844 / 519 / 1.59 / 14.7 | 7,844 / 519 / 4 / 1.52 (12/31/2022 -> 12/31/2025) / 14.1 | rev -0.0%; NI -0.1%; mcap +4% |
| shortlist | RBA | SHORTLIST  | 5,030 / 529 / 1.63 / 16.8 | 5,030 / 529 / 4 / 2.65 (12/31/2022 -> 12/31/2025) / 16.7 | rev +0.0%; NI +0.0%; mcap +1% |
| shortlist | RCL | SHORTLIST  | 19,134 / 4,550 / 1.45 / 88.5 | 19,135 / 4,552 / 4 / 2.03 (12/31/2022 -> 12/31/2025) / 87.3 | rev -0.0%; NI -0.0%; mcap +1% |
| shortlist | HEI | SHORTLIST  | 5,177 / 848 / 1.96 / 51.4 | 5,177 / 848 / 4 / 2.03 (10/31/2022 -> 10/31/2025) / 49.4 | rev +0.0%; NI +0.0%; mcap +4% |
| excluded | TGT | EX_QG_REV  | 109,502 / 4,915 / 1.02 / 74.4 | 109,502 / 4,914 / 4 / 0.96 (1/28/2023 -> 1/31/2026) / 74.7 | rev +0.0%; NI +0.0%; mcap -0% |
| excluded | GNK | EX_QG_PROFIT S5;ICR<1.5 | 513 / 79 / 1.30 / 1.0 | 513 / 79 / 4 / 0.64 (12/31/2022 -> 12/31/2025) / 1.1 | rev +0.1%; NI -0.5%; mcap -4% |
| excluded | SPB | EX_QG_REV  | 2,852 / 50 / 0.98 / 1.7 | 2,852 / 50 / 3 / 0.98 (9/30/2023 -> 9/30/2026) / 1.7 | rev -0.0%; NI +1.0%; mcap +2% |
| excluded | GVA | EX_QG_PROFIT RESTATE | 5,300 / -265 / 1.58 / 5.7 | 5,300 / -265 / 2 / 1.34 (12/31/2022 -> 12/31/2025) / 5.6 | rev -0.0%; NI +0.1%; mcap +3% |
| excluded | HLIT | EX_QG_PROFIT  | 351 / -35 / 0.58 / 1.1 | 502 / -35 / 2 / 0.58 (12/31/2022 -> 12/31/2025) / 1.1 | rev -30.1%; NI -0.5%; mcap +1% |

**Result: no rule decision changed.**
- TTM revenue: 9 of 10 agree within 0.1%; TTM net income: 10 of 10 within 1%. The Nasdaq last quarter matches ours in all 10.
- HLIT (Harmonic) is the exception on revenue: ours $351m vs Nasdaq $502m (-30%). Ours uses the first-filed value of each quarter
  (point-in-time method of the backtest); a later re-presentation (discontinued operations / segment sale) is the likely cause. It
  does not matter for the decision: HLIT fails the profit test on both sources (Nasdaq: 2 of the last 4 quarters profitable).
- Market cap within -5% to +4% of Nasdaq's. The gaps come from price dates: Nasdaq's screener price differs from the Yahoo
  11-Dec close by 0-5% for these names (and by > 5% for about 9% of the universe), so its snapshot is from another day.
- 3-year growth is the looser check, as in India. Ours is TTM vs TTM 12 quarters earlier (prereg_v1); Nasdaq's is fiscal year vs
  fiscal year 3 years earlier. TPL 1.57 vs 1.20, RBA 1.63 vs 2.6 (RBA's FY2022 base predates the IAA acquisition, ours starts
  after it), RCL 1.45 vs 2.0 (2022 was a COVID-recovery base). GNK 1.30 vs 0.6 (excluded for profit anyway). Both figures are
  right for their windows; the rule follows the frozen prereg.
- Bugs found and fixed before the final run (on the partial data): (1) a later SEC re-tag of ANET's and SCHW's FY2025 net income
  in thousands was taken as a correction by the backtest's unit fix, turning their Q4-2025 into a large loss; the fix now keeps
  whichever version matches the scale of the tag's other periods. (2) 12/16-week retail quarters (Costco, Kroger, AutoZone) were
  dropped by the 80-100 day window and two quarters collided in one key; windows widened and the key moved to period end - 10 days.
  (3) Q2 missing when only Q1, 9M and Q3 were tagged (URI): general year-to-date gap fill. (4) Partial revenue tags at banks and
  REITs (Camden: $15m 'revenue' vs $1.1bn net income) now count as missing data, not as a pass.

## 8. Limits and data gaps

- **Universe gap: foreign companies.** 380 of the 2,439 companies above $1bn file 20-F/40-F (TSM, ASML, Toyota, Shell, Novo...).
  SEC has no quarterly XBRL for them, so they are EX_QG_NODATA, not failures. A follow-up could test them on semi-annual data.
- **Missing data is large: 849 companies above $1bn dropped for missing data (EX_QG_NODATA) plus 35 STALE, not for failing.**
  Beyond the 380 foreign filers: 176 with fewer than 16 consecutive quarters (2023-26 IPOs and spin-offs such as RDDT, CRWV,
  SOLV, GEV, holding-company re-registrations like ExxonMobil's new CIK, fiscal-year changes); 182 + 45 + 33 + 21 banks, REITs,
  trusts, pre-revenue biotechs and companies with custom revenue tags (the gate's revenue tags miss bank interest income, utility
  regulated revenue and REIT lease income); 12 + 32 where **SEC's companyfacts API lacks 10-Qs that were filed** (NextEra, Duke,
  Southern, Citigroup, Cardinal Health, Digital Realty...: the 10-Q is on EDGAR, the XBRL facts are not in the API). The
  `nodata_why` and `companyfacts_missing_periods` columns say which. Fix later: read those filings' XBRL directly.
- **Financials and utilities pass the gate too easily or not at all.** 91 FIN + 10 LENDER + 11 UTIL shortlisted are flagged; US
  lender rules are not tested (L41/L69 are India). Use sector-specific checks, not this gate.
- **No US earnings-miss (WAIT) layer.** FEIN has no tested US PEAD rule; nothing here says "wait after a bad quarter".
- **Restatement flag coverage.** Item 4.02 comes from the submissions 'recent' block; for very active filers it may not reach back
  5 years (see `filings_from`). It is a graded flag from a judgment-coded case set, not a systematically tested rule.
- **Share count.** Cover-page shares (split-adjusted) x Yahoo close; weighted diluted shares when the cover count is missing or
  0.6-3x off (44 shortlisted); Nasdaq tie-break where the two disagree > 1.3x (10); Nasdaq market cap where SEC has no
  non-dimensional share count or for foreign filers (6: V, ARM, ERIE, YOU, HLNE, PLNT). Multi-class firms use one class's price.
- **CHEAP_VS_OWN reuses a cut point from dip events** (0.574 = the US v3 bottom tercile among Intact dips, not the general
  universe). It fires on 66 of 394; read it as "the market expects something worse", not as a bargain list.
- **Quality-gate data is first-filed SEC XBRL.** It matched Nasdaq within 1% on 9 of 10 spot checks; one re-presentation case
  (HLIT) differed. Verify every number before a deep dive (two dated sources, CLAUDE.md).
- **Prefilter.** Companies with Nasdaq market cap < $0.7bn and float < $0.5bn were not fetched (5,181, EX_MCAP_PRE); a company
  that rose above $1bn since those snapshots could be missed. OTC-only filers rarely pass (5 fetched).
- **Survivorship and snapshot.** A current snapshot judges only live companies; the rules themselves (quality gate, solvency flags)
  were tested on survivorship-aware US data (solvency_flags_us.md) or on survivors (quality dip, stated there).
- **Data files:** `data_us/quarters.csv.gz` (derived quarterly revenue, net income, EPS, diluted shares from 2016, with the date each
  became known), `data_us/prices.jsonl.gz` (last ~2,150 daily closes + splits), `data_us/candidates.csv.gz` (universe + prefilter
  fields), `data_us/spotcheck_nasdaq/` (second-source responses). The raw SEC files (~530 MB) stay in the scratch work dir; a full
  re-run re-fetches them with `tools/universe/us_step1_fetch.py` (about 15 min SEC + 45 min Yahoo).
