# Step 1 shortlist (2026-12): Indian universe through FEIN's tested warning signs + the quality gate

*Run 2026-12-12 by Claude (cloud subagent). Roadmap stages 1-2 (universe -> hard filters); feeds stage 4 (deep dives).*
*This is a READING LIST for later study, not buy advice and not SEBI-registered advice. Passing these filters says the
company is not obviously broken by our tested rules; it says nothing about price or edge (L1, L73).*

Code: `tools/universe/step1_filter.py` (+ `step1_repair.py` for cache holes). Files: `step1_shortlist_2026-12.csv`,
`step1_excluded_2026-12.csv` (reason code per company), `step1_funnel_2026-12.json`.

## 1. Data and how fresh it is

| Source | As of | Notes |
|---|---|---|
| Universe | PEAD v2 live list, 1,547 symbols | current NSE EQ/BE listed by end-2023 whose market cap touched Rs 400-60,000 cr in 2021-26; companies that stayed above Rs 60,000 cr throughout (most mega-caps) are NOT in it |
| Quarterly results (revenue, net profit, EPS) | latest quarter Sep-2026 (Q2 FY27), fetched 21-Nov-2026 | NSE XBRL, consolidated + standalone; holes re-read from NSE 12-Dec-2026 |
| Promoter pledge + share count | NSE snapshot 2026-12-04 | shareholding dates: {'2026-09-30': 1405, '2026-06-30': 33, '2026-03-31': 7} |
| Solvency (interest cover, S1, S5) | screener weekly run 2026-12-06 | latest fiscal year mostly FY26 (Mar-2026) |
| Detector alerts (governance events) | 2026-12-03 to 2026-12-05 only | this cloud copy of fein.sqlite holds 3 days; the Pi's copy is longer (gap) |
| Prices | last close 2026-12-11 ({'2026-12-11': 1547}) | Yahoo daily, split-adjusted; history from 2017 |
| IBBI insolvency list | 22-Nov-2026 snapshot | name-matched to NSE symbols |
| SUE window | entry days on/after 2026-09-09 (63 trading days to 2026-12-11) | quarters with a SUE in the run: {'2025-03-31': 3, '2025-06-30': 1, '2025-09-30': 1, '2026-03-31': 445, '2026-06-30': 1533, '2026-09-30': 1367} |

## 2. Rules used (only rules FEIN has already tested, unless marked)

| Step | Rule | Kind | Source (tested where?) |
|---|---|---|---|
| Size | Market cap >= Rs 1,000 cr (split-adjusted share count x 11-Dec close; no upper cap) | exclude | task band; L36 base rates use Rs 1,000-20,000 cr; no lesson argues for a different floor |
| Pledge | Promoter pledge > 50% of promoter holding **or** of total equity | exclude | decision:adopt-disqualifiers-v3 (lift 2.43, 5.19x for liquidation); L28; bases per L6 |
| Governance | Detector alert `rating_not_cooperating` (H3), `insolvency_new`, `default_delay` | exclude | disqualifiers v2/v3 hard-at-entry list (judgment rules; not mechanically tested) |
| Insolvency | IBBI CIRP public announcement in the last 3 years | exclude | judgment rule, **not tested**; L25 says admission != death, so older CIRPs are only flagged |
| Quality gate | 16 consecutive quarters on one basis (consolidated preferred if current) | exclude if missing | prereg_v1 s.2 needs 12 + 4 quarters |
| Quality gate | Net profit > 0 in >= 10 of the last 12 quarters, and TTM net profit > 0 | exclude | Quality dip prereg_v1 s.2 |
| Quality gate | TTM revenue >= 1.3x TTM revenue 3 years earlier (~9% CAGR) | exclude | Quality dip prereg_v1 s.2 |
| PLEDGE25 | Pledge > 25% and <= 50% (either basis) | flag: starter size only | adopt-disqualifiers-v3 (lift 2.13); L39 card v1.3 |
| ICR<1.5 | Interest cover < 1.5x (screener, latest FY) | flag: starter size only | L27 (India lift 1.69; 2.87 for liquidation), L39 |
| S1 / S5 | Negative net worth / >= 2 of S1, S2, S4 | flag: balance-sheet question | solvency_flags_india.md: both QUESTION, not graded red; L39 says alone ~1.0-1.2x |
| WAIT | A results filing whose entry day is in the last 63 trading days had SUE in the bottom two quintiles | flag: wait, no new money | L17, L19 (bottom quintile -2.73% vs controls at 63d, replicated); L35 |
| CHEAP_VS_OWN | Trailing P/E / own 5-year median P/E <= 0.73 | flag: warning, needs a written reason | Quality dip v3 (India bottom tercile held 19% vs 49% top) |
| AUDITOR | Auditor resignation alert | flag: read why (H2 is hard only if over disagreement) | disqualifiers v2/v3; L20 (exit trigger, not entry screen) |
| LENDER | Bank / NBFC / insurer (solvency screen status financial_alm) | flag: use lender rules | L41, L69 (thin capital is the only lender sign that held) |
| Channel z | Std-dev channel z, 2,000 daily bars, linear and log | **information only, never a filter** | user decision; tools/bench/sd_channel.py |

Not used as filters (tested and rejected, or untested): CFO/PAT and negative FCF (L20: hit winners as often as traps), S3 short-term
funding gap (decision:india-solvency-s3-excluded), S4 alone (no signal), P/E > 50 (belongs in valuation, L20), any mechanical
"any-flag" gate (would cut 47% of later multibaggers, disqualifiers v3), promise credibility (L71), minority dissent (L74).

## 3. Funnel

| Step | Companies left | Removed | Reason code |
|---|---|---|---|
| Universe (PEAD v2 live list) | 1547 |  |  |
| Price and share count available | 1547 | 0 | EX_NO_PRICE |
| Market cap >= Rs 1,000 cr | 1055 | 492 | EX_MCAP_LT1000 |
| Promoter pledge <= 50% (both bases) | 1030 | 25 | EX_PLEDGE50 |
| No hard governance event alert (H3 / insolvency / default) | 1030 | 0 | EX_GOV_EVENT |
| No CIRP announcement in 3 years | 1030 | 0 | EX_CIRP_RECENT |
| Quality gate: 16 quarters of data | 876 | 154 | EX_QG_NODATA |
| Quality gate: latest quarter >= Jun-2026 | 875 | 1 | EX_QG_STALE |
| Quality gate: profit in >= 10 of 12 quarters | 757 | 118 | EX_QG_PROFIT |
| Quality gate: TTM profit > 0 | 743 | 14 | EX_QG_TTM |
| Quality gate: TTM revenue >= 1.3x 3 years earlier | 477 | 266 | EX_QG_REV |

**Shortlist: 477 companies.**

### Market-cap bands

| Band | Universe | Shortlist |
|---|---|---|
| Rs 0-500 cr | 314 | 0 |
| Rs 500-1,000 cr | 178 | 0 |
| Rs 1,000-5,000 cr | 469 | 183 |
| Rs 5,000-20,000 cr | 341 | 152 |
| Rs 20,000-100,000 cr | 195 | 110 |
| Rs 100,000+ cr | 50 | 32 |

### Every check each excluded company fails (a company can fail several; the funnel counts the first)

| Check | Companies failing |
|---|---|
| EX_QG_REV | 570 |
| EX_MCAP_LT1000 | 492 |
| EX_QG_NODATA | 316 |
| EX_QG_PROFIT | 264 |
| EX_QG_TTM | 138 |
| EX_PLEDGE50 | 44 |
| EX_CIRP_RECENT | 7 |
| EX_QG_STALE | 3 |

## 4. Shortlist by sector

| Macro sector | Sector | Companies |
|---|---|---|
| Industrials | Capital Goods | 89 |
| Financial Services | Financial Services | 59 |
| Healthcare | Healthcare | 52 |
| Consumer Discretionary | Automobile and Auto Components | 45 |
| Commodities | Chemicals | 33 |
| Consumer Discretionary | Consumer Durables | 31 |
| Information Technology | Information Technology | 28 |
| Fast Moving Consumer Goods | Fast Moving Consumer Goods | 27 |
| Services | Services | 17 |
| Consumer Discretionary | Consumer Services | 15 |
| Consumer Discretionary | Realty | 15 |
| Consumer Discretionary | Textiles | 14 |
| Energy | Oil, Gas & Consumable Fuels | 12 |
| Industrials | Construction | 10 |
| Commodities | Metals & Mining | 9 |
| Telecommunication | Telecommunication | 5 |
| Commodities | Construction Materials | 4 |
| Utilities | Power | 4 |
| Consumer Discretionary | Media, Entertainment & Publication | 3 |
| Diversified | Diversified | 2 |
| Utilities | Utilities | 2 |
| Commodities | Forest Materials | 1 |

## 5. Flags on the shortlist

266 of 477 shortlisted companies carry at least one flag; 211 carry none.

| Flag | Companies | What it means |
|---|---|---|
| CHEAP_VS_OWN | 141 | P/E <= 0.73x own 5-y median: say why the market is wrong (v3) |
| WAIT | 123 | big earnings miss in the last 63 trading days: wait (L19) |
| LENDER | 47 | lender: quality gate is crude, use lender rules (L41/L69) |
| PLEDGE25 | 13 | pledge 25-50%: starter size only (L39) |
| CIRP_OLD | 6 | old insolvency admission: history question |
| ICR<1.5 | 5 | interest cover < 1.5x: starter size only (L39) |
| S5 | 3 | >= 2 solvency flags: balance-sheet question |

P/E vs own 5-year median is known for 460 of 477 (needs >= 3 years of positive-TTM history).

## 6. Shortlist (sorted by market cap)

Rev x3y = TTM revenue / TTM revenue 3 years earlier. Profit q = quarters with net profit > 0 of the last 12. Pledge = max of the
two bases, % (blank = not in the NSE pledge snapshot). P/E rel = trailing P/E / own 5-y median. z lin / z log = std-dev channel
(2,000 days), information only.

| # | Symbol | Name | Industry | Mcap Rs cr | Rev x3y | Profit q | Pledge % | Flags | P/E | P/E rel | z lin | z log |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | ETERNAL | ETERNAL LIMITED | Retailing | 375,768 | 8.41 | 12 |  |  | 755.6 |  |  |  |
| 2 | TVSMOTOR | TVS Motor Company Limited | Automobiles | 212,845 | 1.87 | 12 | 0.0 |  | 55.6 | 0.98 | +2.0 | -0.0 |
| 3 | HINDALCO | Hindalco Industries Limited | Non - Ferrous Metals | 201,010 | 1.49 | 12 | 0.0 |  | 10.5 | 0.96 | +0.0 | -0.7 |
| 4 | TORNTPHARM | Torrent Pharmaceuticals Limited | Pharmaceuticals & Biotechnology | 189,724 | 1.70 | 12 | 0.0 | WAIT | 84.3 | 1.39 | +2.0 | +0.5 |
| 5 | SOLARINDS | Solar Industries India Limited | Chemicals & Petrochemicals | 181,226 | 1.89 | 12 | 3.0 |  | 80.1 | 0.87 | +1.9 | -0.5 |
| 6 | TRENT | Trent Limited | Retailing | 171,957 | 2.18 | 12 | 0.0 | CHEAP_VS_OWN | 90.7 | 0.47 | -1.3 | -1.9 |
| 7 | BOSCHLTD | Bosch Limited | Auto Components | 167,855 | 1.50 | 12 | 0.0 |  | 63.3 | 1.60 | +3.4 | +1.7 |
| 8 | BSE | BSE Limited | Capital Markets | 166,627 | 6.04 | 12 |  |  | 54.6 | 1.09 | +2.3 | +0.0 |
| 9 | ADANIENSOL | Adani Energy Solutions Limited | Power | 161,919 | 2.38 | 11 | 0.0 | CHEAP_VS_OWN | 41.1 | 0.41 | -0.2 | -0.5 |
| 10 | ABB | ABB India Limited | Electrical Equipment | 155,598 | 1.39 | 12 | 0.0 | WAIT CHEAP_VS_OWN | 51.5 | 0.62 | +0.0 | -0.9 |
| 11 | CHOLAFIN | Cholamandalam Investment and Finan | Finance | 152,868 | 2.19 | 12 | 0.0 | LENDER | 24.4 | 0.83 | -0.1 | -1.2 |
| 12 | LAURUSLABS | Laurus Labs Limited | Pharmaceuticals & Biotechnology | 147,178 | 1.47 | 12 | 2.2 |  | 109.8 | 1.72 | +5.3 | +1.3 |
| 13 | POWERINDIA | Hitachi Energy India Limited | Electrical Equipment | 135,807 | 2.23 | 12 |  | CHEAP_VS_OWN | 112.7 | 0.69 |  |  |
| 14 | BAJAJHLDNG | Bajaj Holdings & Investment Limite | Finance | 135,500 | 1.80 | 12 | 0.0 | LENDER | 14.6 | 0.97 | -0.2 | -0.9 |
| 15 | APOLLOHOSP | Apollo Hospitals Enterprise Limite | Healthcare Services | 134,597 | 1.56 | 12 | 2.9 |  | 60.0 | 0.82 | +1.3 | -0.9 |
| 16 | INDHOTEL | The Indian Hotels Company Limited | Leisure Services | 130,988 | 1.68 | 12 | 0.0 |  | 59.3 | 1.01 | +1.2 | -0.4 |
| 17 | ZYDUSLIFE | Zydus Lifesciences Limited | Pharmaceuticals & Biotechnology | 125,239 | 1.61 | 12 | 0.0 | WAIT | 30.1 | 1.35 | +1.1 | +0.1 |
| 18 | MARICO | Marico Limited | Agricultural Food & other Products | 123,864 | 1.52 | 12 | 2.0 |  | 61.1 | 1.12 | +3.1 | +1.4 |
| 19 | LODHA | Lodha Developers Limited | Realty | 120,496 | 2.25 | 12 | 0.0 | CHEAP_VS_OWN | 27.7 | 0.60 |  |  |
| 20 | CUMMINSIND | Cummins India Limited | Industrial Products | 117,838 | 1.55 | 12 | 0.0 | WAIT | 52.3 | 1.18 | -0.4 | -1.0 |
| 21 | TATACONSUM | TATA CONSUMER PRODUCTS LIMITED | Agricultural Food & other Products | 113,429 | 1.48 | 12 | 0.0 |  | 66.7 | 0.86 | -1.2 | -1.3 |
| 22 | ABCAPITAL | Aditya Birla Capital Limited | Finance | 113,345 | 1.74 | 12 | 0.0 | LENDER | 24.2 | 1.41 | +2.1 | +0.8 |
| 23 | POLYCAB | Polycab India Limited | Industrial Products | 111,934 | 2.14 | 12 | 0.0 |  | 35.3 | 0.78 |  |  |
| 24 | HEROMOTOCO | Hero MotoCorp Limited | Automobiles | 110,128 | 1.53 | 12 | 0.0 |  | 18.3 | 0.89 | +0.4 | +0.2 |
| 25 | AUROPHARMA | Aurobindo Pharma Limited | Pharmaceuticals & Biotechnology | 109,395 | 1.37 | 12 | 12.0 |  | 27.6 | 1.36 | +2.4 | +1.3 |
| 26 | NYKAA | FSN E-Commerce Ventures Limited | Retailing | 107,841 | 1.99 | 12 |  | CHEAP_VS_OWN | 336.2 | 0.35 |  |  |
| 27 | GVT&D | GE Vernova T&D India Limited | Electrical Equipment | 106,414 | 2.49 | 12 | 0.0 |  | 74.1 | 0.73 | +1.4 | +0.4 |
| 28 | MAXHEALTH | Max Healthcare Institute Limited | Healthcare Services | 105,302 | 1.83 | 12 | 0.0 | WAIT | 76.2 | 1.05 |  |  |
| 29 | PFC | Power Finance Corporation Limited | Finance | 104,630 | 1.39 | 12 | 0.0 | LENDER | 4.0 | 0.77 | -1.6 | -1.4 |
| 30 | COFORGE | Coforge Limited | IT - Software | 100,517 | 2.33 | 12 |  |  | 46.1 | 1.06 | +2.3 | -0.1 |
| 31 | PERSISTENT | Persistent Systems Limited | IT - Software | 100,345 | 1.83 | 12 | 0.0 | WAIT | 55.2 | 1.04 | +0.3 | -1.5 |
| 32 | MUTHOOTFIN | Muthoot Finance Limited | Finance | 100,006 | 2.71 | 12 | 0.0 | LENDER CHEAP_VS_OWN | 8.2 | 0.57 | -0.9 | -1.1 |
| 33 | LUPIN | Lupin Limited | Pharmaceuticals & Biotechnology | 95,116 | 1.65 | 12 | 0.0 | WAIT CHEAP_VS_OWN | 18.3 | 0.58 | -0.2 | -0.2 |
| 34 | JSWENERGY | JSW Energy Limited | Power | 90,505 | 1.81 | 12 | 14.5 | ICR<1.5 S5 | 38.2 | 0.84 | -1.6 | -1.6 |
| 35 | ASHOKLEY | Ashok Leyland Limited | Agricultural, Commercial & Construction Vehicles | 89,459 | 1.39 | 12 | 39.5 | PLEDGE25 | 25.1 | 0.97 | -0.1 | -0.7 |
| 36 | UNOMINDA | UNO Minda Limited | Auto Components | 82,929 | 1.80 | 12 | 0.0 |  | 62.9 | 1.05 | +1.7 | -0.7 |
| 37 | OFSS | Oracle Financial Services Software | IT - Software | 82,263 | 1.56 | 12 | 0.0 |  | 23.0 | 0.79 | -0.2 | -0.2 |
| 38 | PHOENIXLTD | The Phoenix Mills Limited | Realty | 82,116 | 1.48 | 12 | 0.0 |  | 63.1 | 1.20 | +1.8 | -0.1 |
| 39 | SRF | SRF Limited | Chemicals & Petrochemicals | 79,441 | 1.33 | 12 | 0.0 |  | 34.8 | 0.75 | -1.5 | -1.5 |
| 40 | MOTILALOFS | Motilal Oswal Financial Services L | Capital Markets | 78,110 | 2.15 | 10 | 0.0 | LENDER | 28.9 | 1.03 | +2.7 | +2.0 |
| 41 | MAZDOCK | Mazagon Dock Shipbuilders Limited | Industrial Manufacturing | 77,368 | 1.63 | 12 |  | WAIT | 31.5 | 0.96 |  |  |
| 42 | DIXON | Dixon Technologies (India) Limited | Consumer Durables | 75,954 | 4.28 | 12 | 0.0 | WAIT CHEAP_VS_OWN | 43.2 | 0.40 | -1.0 | -1.6 |
| 43 | RECLTD | REC Limited | Finance | 75,889 | 1.38 | 12 | 0.0 | LENDER WAIT | 5.0 | 0.90 | -1.5 | -1.4 |
| 44 | PRESTIGE | Prestige Estates Projects Limited | Realty | 75,760 | 1.43 | 12 | 0.0 | WAIT | 81.2 | 1.66 | +0.2 | -0.6 |
| 45 | KALYANKJIL | Kalyan Jewellers India Limited | Consumer Durables | 71,198 | 2.59 | 12 | 24.9 |  | 44.4 | 0.74 |  |  |
| 46 | HAVELLS | Havells India Limited | Consumer Durables | 69,032 | 1.42 | 12 | 0.0 | CHEAP_VS_OWN | 41.5 | 0.61 | -2.3 | -2.2 |
| 47 | OBEROIRLTY | Oberoi Realty Limited | Realty | 68,648 | 1.32 | 12 | 0.0 |  | 26.1 | 0.89 | -0.2 | -0.9 |
| 48 | LTF | L&T Finance Limited | Finance | 67,198 | 1.53 | 12 | 0.0 | LENDER | 19.6 | 1.06 | +0.7 | +0.4 |
| 49 | FORTIS | Fortis Healthcare Limited | Healthcare Services | 65,576 | 1.49 | 12 | 0.0 | WAIT | 63.1 | 1.07 | +0.2 | -0.9 |
| 50 | NAM-INDIA | Nippon Life India Asset Management | Capital Markets | 64,964 | 2.07 | 12 | 0.0 | WAIT | 40.1 | 1.24 | +0.9 | +0.4 |
| 51 | CUPID | Cupid Limited | Personal Products | 62,554 | 3.67 | 12 | 7.6 |  | 368.0 | 28.92 | +6.0 | +2.6 |
| 52 | RADICO | Radico Khaitan Limited | Beverages | 62,308 | 1.54 | 12 | 0.0 |  | 78.2 | 0.94 | +3.0 | +0.4 |
| 53 | APARINDS | Apar Industries Limited | Electrical Equipment | 61,675 | 1.63 | 12 | 0.0 |  | 43.1 | 1.39 | +1.5 | -0.4 |
| 54 | SONACOMS | Sona BLW Precision Forgings Limite | Auto Components | 61,327 | 1.81 | 12 | 0.0 |  | 81.9 | 1.15 |  |  |
| 55 | ATGL | Adani Total Gas Limited | Gas | 59,180 | 1.56 | 12 |  | CHEAP_VS_OWN | 92.1 | 0.72 | -0.7 | -1.0 |
| 56 | NMDC | NMDC Limited | Minerals & Mining | 58,703 | 1.69 | 12 | 0.0 | WAIT | 7.9 | 0.87 | -1.7 | -1.6 |
| 57 | NAVINFLUOR | Navin Fluorine International Limit | Chemicals & Petrochemicals | 58,513 | 1.83 | 12 | 0.0 |  | 64.2 | 0.97 | +4.8 | +0.8 |
| 58 | SCHAEFFLER | Schaeffler India Limited | Auto Components | 57,442 | 1.51 | 12 | 0.0 |  |  |  | -1.8 | -1.6 |
| 59 | POLICYBZR | PB Fintech Limited | Financial Technology (Fintech) | 56,997 | 2.67 | 12 |  |  | 70.6 |  |  |  |
| 60 | GODREJPROP | Godrej Properties Limited | Realty | 55,731 | 2.05 | 12 | 0.0 | WAIT CHEAP_VS_OWN | 41.3 | 0.61 | -1.3 | -1.4 |
| 61 | MRF | MRF Limited | Auto Components | 54,923 | 1.37 | 12 | 0.1 | WAIT | 24.1 | 0.76 | -1.4 | -1.5 |
| 62 | GLAND | Gland Pharma Limited | Pharmaceuticals & Biotechnology | 54,792 | 1.64 | 12 |  |  | 44.3 | 1.11 |  |  |
| 63 | NATIONALUM | National Aluminium Company Limited | Non - Ferrous Metals | 54,420 | 1.55 | 12 | 0.0 |  |  |  | +0.1 | -0.4 |
| 64 | SBICARD | SBI Cards and Payment Services Lim | Finance | 53,473 | 1.33 | 12 |  | LENDER CHEAP_VS_OWN | 20.5 | 0.59 |  |  |
| 65 | 360ONE | 360 ONE WAM LIMITED | Capital Markets | 51,395 | 2.21 | 12 | 0.0 | LENDER WAIT | 41.0 | 1.15 |  |  |
| 66 | TATACOMM | Tata Communications Limited | Telecom - Services | 49,445 | 1.39 | 12 | 0.0 |  | 44.8 | 1.32 | -1.4 | -1.3 |
| 67 | MFSL | Max Financial Services Limited | Insurance | 47,259 | 1.35 | 10 | 43.7 | PLEDGE25 LENDER | 254.4 | 2.16 | -0.9 | -1.1 |
| 68 | LTTS | L&T Technology Services Limited | IT - Services | 47,164 | 1.33 | 12 |  |  |  |  | -0.7 | -0.9 |
| 69 | SUZLON | Suzlon Energy Limited | Electrical Equipment | 46,760 | 3.11 | 12 | 0.0 | WAIT CHEAP_VS_OWN | 20.7 | 0.56 | -2.0 | -1.9 |
| 70 | SUNDARMFIN | Sundaram Finance Limited | Finance | 46,752 | 1.69 | 12 | 0.0 | LENDER | 20.8 | 0.82 | -1.5 | -1.6 |
| 71 | IPCALAB | IPCA Laboratories Limited | Pharmaceuticals & Biotechnology | 46,016 | 1.57 | 12 | 0.0 |  | 32.8 | 0.76 | +0.9 | +0.0 |
| 72 | BALKRISIND | Balkrishna Industries Limited | Auto Components | 45,561 | 1.42 | 12 | 0.0 |  | 32.0 | 0.99 | -1.4 | -1.4 |
| 73 | POONAWALLA | Poonawalla Fincorp Limited | Finance | 44,743 | 3.29 | 11 | 0.0 | LENDER | 39.6 | 0.90 | -0.1 | -0.7 |
| 74 | APLAPOLLO | APL Apollo Tubes Limited | Industrial Products | 44,351 | 1.38 | 12 | 0.0 | CHEAP_VS_OWN | 34.0 | 0.64 | -3.7 | -2.0 |
| 75 | NH | Narayana Hrudayalaya Ltd. | Healthcare Services | 42,985 | 2.10 | 12 |  |  | 49.7 | 1.31 | +1.3 | -1.5 |
| 76 | BDL | Bharat Dynamics Limited | Aerospace & Defense | 41,891 | 1.51 | 12 |  |  | 85.7 | 1.19 | -1.4 | -2.0 |
| 77 | TIINDIA | Tube Investments of India Limited | Auto Components | 41,471 | 1.63 | 12 | 0.0 |  | 62.0 | 0.98 | -2.6 | -2.4 |
| 78 | AJANTPHARM | Ajanta Pharma Limited | Pharmaceuticals & Biotechnology | 41,442 | 1.59 | 12 | 20.6 |  | 32.7 | 0.93 | +0.5 | -0.6 |
| 79 | VOLTAS | Voltas Limited | Consumer Durables | 40,817 | 1.44 | 11 | 0.0 |  | 87.3 | 1.00 | -1.1 | -1.1 |
| 80 | ANANDRATHI | Anand Rathi Wealth Limited | Capital Markets | 40,514 | 1.95 | 12 | 14.0 | WAIT | 88.8 | 1.30 |  |  |
| 81 | MEDANTA | Global Health Limited | Healthcare Services | 39,807 | 1.68 | 12 |  |  | 64.4 | 1.01 |  |  |
| 82 | JKCEMENT | JK Cement Limited | Cement & Cement Products | 38,878 | 1.41 | 12 | 0.0 |  | 40.6 | 0.96 | -1.7 | -1.8 |
| 83 | ENDURANCE | Endurance Technologies Limited | Auto Components | 38,791 | 1.80 | 12 |  |  | 38.1 | 0.92 | +0.4 | -0.1 |
| 84 | HINDCOPPER | Hindustan Copper Limited | Non - Ferrous Metals | 38,444 | 2.12 | 12 | 0.0 | CHEAP_VS_OWN | 26.1 | 0.50 | -0.3 | -1.0 |
| 85 | M&MFIN | Mahindra & Mahindra Financial Serv | Finance | 38,293 | 1.59 | 12 | 0.0 | LENDER CHEAP_VS_OWN | 10.6 | 0.68 | -0.9 | -0.7 |
| 86 | PATANJALI | Patanjali Foods Limited | Agricultural Food & other Products | 36,281 | 1.33 | 12 | 0.0 | CHEAP_VS_OWN | 18.4 | 0.39 | -2.8 | -1.6 |
| 87 | BLUESTARCO | Blue Star Limited | Consumer Durables | 36,083 | 1.56 | 12 | 0.0 |  | 67.5 | 1.10 | -0.5 | -1.1 |
| 88 | KEI | KEI Industries Limited | Industrial Products | 35,993 | 1.79 | 12 | 0.0 | CHEAP_VS_OWN | 34.1 | 0.71 | -1.9 | -2.3 |
| 89 | CRAFTSMAN | Craftsman Automation Limited | Auto Components | 35,593 | 2.45 | 12 |  |  | 63.4 | 1.41 |  |  |
| 90 | GODREJIND | Godrej Industries Limited | Diversified | 35,518 | 1.49 | 11 | 0.0 | CHEAP_VS_OWN | 23.8 | 0.68 | -0.3 | -0.3 |
| 91 | ANGELONE | Angel One Limited | Capital Markets | 35,459 | 1.66 | 12 |  | LENDER | 30.6 | 1.52 |  |  |
| 92 | IRCTC | Indian Railway Catering And Touris | Leisure Services | 35,312 | 1.45 | 12 |  | WAIT CHEAP_VS_OWN | 26.9 | 0.53 |  |  |
| 93 | DELHIVERY | Delhivery Limited | Transport Services | 34,992 | 1.54 | 10 |  |  | 189.1 |  |  |  |
| 94 | ACUTAAS | Acutaas Chemicals Limited | Pharmaceuticals & Biotechnology | 34,795 | 2.44 | 12 |  |  | 79.2 | 1.22 |  |  |
| 95 | SANSERA | Sansera Engineering Limited | Auto Components | 33,732 | 1.59 | 12 |  |  |  |  |  |  |
| 96 | LALPATHLAB | Dr. Lal Path Labs Ltd. | Healthcare Services | 33,552 | 1.43 | 12 |  |  | 57.2 | 0.95 | +1.0 | +0.2 |
| 97 | ASTRAL | Astral Limited | Industrial Products | 32,850 | 1.33 | 12 | 0.0 | WAIT CHEAP_VS_OWN | 57.8 | 0.68 | -2.0 | -1.9 |
| 98 | KIMS | Krishna Institute of Medical Scien | Healthcare Services | 31,550 | 1.92 | 12 | 11.7 |  | 143.9 | 2.62 |  |  |
| 99 | SYRMA | Syrma SGS Technology Limited | Industrial Manufacturing | 31,540 | 2.52 | 12 |  |  |  |  |  |  |
| 100 | 3MINDIA | 3M India Limited | Diversified | 31,291 | 1.42 | 11 | 0.0 | WAIT | 57.4 | 0.82 | -1.9 | -1.8 |
| 101 | ASAHIINDIA | Asahi India Glass Limited | Auto Components | 31,151 | 1.31 | 12 | 3.4 |  | 56.8 | 1.15 | +3.5 | +0.6 |
| 102 | HSCL | Himadri Speciality Chemical Limite | Chemicals & Petrochemicals | 30,269 | 1.39 | 12 | 0.0 |  | 35.4 | 0.90 | +0.4 | -0.1 |
| 103 | HUDCO | Housing & Urban Development Corpor | Finance | 30,024 | 2.03 | 12 |  | LENDER CHEAP_VS_OWN | 6.7 | 0.65 | -1.5 | -1.3 |
| 104 | COCHINSHIP | Cochin Shipyard Limited | Industrial Manufacturing | 29,583 | 1.90 | 12 |  | WAIT | 47.2 | 1.21 | -1.4 | -1.2 |
| 105 | CDSL | Central Depository Services (India | Capital Markets | 29,076 | 2.01 | 12 |  |  | 57.6 | 0.99 | -0.9 | -1.6 |
| 106 | ESCORTS | Escorts Kubota Limited | Agricultural, Commercial & Construction Vehicles | 28,798 | 1.42 | 12 | 0.0 | WAIT | 21.5 | 0.73 | -2.9 | -2.7 |
| 107 | NEULANDLAB | Neuland Laboratories Limited | Pharmaceuticals & Biotechnology | 28,362 | 1.58 | 12 | 2.3 | WAIT | 62.3 | 2.00 | +2.0 | -0.2 |
| 108 | CRISIL | Crisil Limited | Finance | 28,321 | 1.42 | 12 | 0.0 | LENDER CHEAP_VS_OWN | 31.6 | 0.66 | -2.9 | -2.7 |
| 109 | GABRIEL | Gabriel India Limited | Auto Components | 27,995 | 1.56 | 12 | 0.0 |  | 86.4 | 2.32 | +2.2 | +0.9 |
| 110 | HFCL | HFCL Limited | Telecom - Services | 27,937 | 1.62 | 10 | 2.1 | CHEAP_VS_OWN | 31.8 | 0.70 | +1.3 | +0.0 |
| 111 | JUBLFOOD | Jubilant Foodworks Limited | Leisure Services | 27,384 | 1.91 | 12 | 1.3 | WAIT | 77.0 | 0.82 | -1.7 | -1.7 |
| 112 | MSUMI | Motherson Sumi Wiring India Limite | Auto Components | 27,270 | 1.82 | 12 | 0.0 |  | 39.5 | 0.84 |  |  |
| 113 | GODFRYPHLP | Godfrey Phillips India Limited | Cigarettes & Tobacco Products | 27,153 | 2.91 | 12 | 0.2 | WAIT | 21.7 | 1.02 | -1.1 | -1.2 |
| 114 | CHOLAHLDNG | Cholamandalam Financial Holdings L | Finance | 26,705 | 1.96 | 12 | 0.0 | LENDER | 9.7 | 0.74 | -1.4 | -1.4 |
| 115 | SCHNEIDER | Schneider Electric Infrastructure  | Electrical Equipment | 26,655 | 1.54 | 12 | 0.0 | WAIT | 165.4 | 1.93 | +0.7 | -0.3 |
| 116 | ABSLAMC | Aditya Birla Sun Life AMC Limited | Capital Markets | 25,911 | 1.50 | 12 |  | WAIT | 26.2 | 1.19 |  |  |
| 117 | AETHER | Aether Industries Limited | Chemicals & Petrochemicals | 25,562 | 1.92 | 11 |  |  | 102.3 | 1.12 |  |  |
| 118 | GRSE | Garden Reach Shipbuilders & Engine | Aerospace & Defense | 25,465 | 2.59 | 12 |  |  | 31.1 | 0.86 | -0.3 | -1.5 |
| 119 | HATSUN | Hatsun Agro Product Limited | Food Products | 25,078 | 1.44 | 12 | 0.0 | WAIT | 68.3 | 0.85 | -0.3 | -0.5 |
| 120 | MANAPPURAM | Manappuram Finance Limited | Finance | 24,912 | 1.48 | 11 | 0.4 | LENDER | 10.2 | 1.29 | +0.0 | +0.1 |
| 121 | TVSHLTD | TVS Holdings Limited | Finance | 24,798 | 1.77 | 12 | 15.7 | LENDER CHEAP_VS_OWN | 12.6 | 0.69 | -0.7 | -1.0 |
| 122 | REDINGTON | Redington Limited | Commercial Services & Supplies | 24,297 | 1.63 | 12 |  |  | 13.1 | 1.06 | +0.3 | -0.9 |
| 123 | KIRLOSENG | Kirloskar Oil Engines Limited | Industrial Products | 23,822 | 1.52 | 12 | 0.0 | WAIT | 46.2 | 1.78 | +0.7 | -0.1 |
| 124 | CGCL | Capri Global Capital Limited | Finance | 23,789 | 3.15 | 12 | 0.0 | LENDER CHEAP_VS_OWN | 18.2 | 0.42 | -0.5 | -0.3 |
| 125 | IIFL | IIFL Finance Limited | Finance | 23,024 | 1.68 | 11 | 0.0 | LENDER CHEAP_VS_OWN | 9.2 | 0.72 | -0.6 | -0.7 |
| 126 | GRANULES | Granules India Limited | Pharmaceuticals & Biotechnology | 22,549 | 1.31 | 12 | 0.0 |  | 28.6 | 1.15 | +1.7 | -0.0 |
| 127 | TIMKEN | Timken India Limited | Industrial Products | 22,482 | 1.33 | 12 | 0.0 |  | 51.6 | 0.87 | -1.9 | -1.9 |
| 128 | ACC | ACC Limited | Cement & Cement Products | 22,295 | 1.32 | 12 | 0.0 | WAIT | 25.2 | 1.21 | -2.0 | -2.2 |
| 129 | KPIL | Kalpataru Projects International L | Construction | 22,262 | 1.58 | 12 | 24.6 |  | 18.8 | 0.85 | +0.1 | -0.3 |
| 130 | METROBRAND | Metro Brands Limited | Consumer Durables | 22,195 | 1.33 | 12 |  | CHEAP_VS_OWN | 53.5 | 0.65 |  |  |
| 131 | GUJENERGY | GUJARAT ENERGY LIMITED | Gas | 21,984 | 1.87 | 12 |  | CHEAP_VS_OWN | 9.9 | 0.39 | -1.9 | -2.1 |
| 132 | AFFLE | Affle 3i Limited | IT - Services | 21,920 | 1.89 | 12 |  |  | 44.0 | 0.81 |  |  |
| 133 | DEEPAKNTR | Deepak Nitrite Limited | Chemicals & Petrochemicals | 21,913 | 1.30 | 12 | 0.0 | CHEAP_VS_OWN | 20.6 | 0.56 | -1.5 | -1.5 |
| 134 | MTARTECH | Mtar Technologies Limited | Electrical Equipment | 21,896 | 1.70 | 12 | 3.9 |  | 164.1 | 1.82 |  |  |
| 135 | CEMPRO | Cemindia Projects Limited | Construction | 21,484 | 1.68 | 12 | 0.0 |  | 34.4 | 1.32 | +2.1 | +0.5 |
| 136 | AWL | AWL Agri Business Limited | Agricultural Food & other Products | 20,940 | 1.51 | 12 |  | WAIT CHEAP_VS_OWN | 18.2 | 0.61 |  |  |
| 137 | SJVN | SJVN Limited | Power | 20,820 | 2.38 | 10 | 0.0 | CHEAP_VS_OWN | 21.0 | 0.57 | -1.9 | -2.1 |
| 138 | HBLENGINE | HBL Engineering Limited | Industrial Products | 20,660 | 1.70 | 12 | 0.0 | CHEAP_VS_OWN | 35.2 | 0.73 | -0.1 | -1.5 |
| 139 | FSL | Firstsource Solutions Limited | Commercial Services & Supplies | 20,586 | 1.73 | 12 | 0.0 |  | 28.2 | 1.04 | -0.7 | -1.1 |
| 140 | TDPOWERSYS | TD Power Systems Limited | Electrical Equipment | 20,531 | 2.65 | 12 | 0.0 |  | 60.4 | 1.47 | +2.3 | +0.1 |
| 141 | APLLTD | Alembic Pharmaceuticals Limited | Pharmaceuticals & Biotechnology | 20,170 | 1.41 | 12 | 0.0 |  | 23.9 | 0.81 | +0.6 | +0.4 |
| 142 | SHRIPISTON | SPR Auto Technologies Limited | Auto Components | 20,128 | 2.00 | 12 |  |  | 33.0 | 1.70 | +2.1 | +0.5 |
| 143 | BRIGADE | Brigade Enterprises Limited | Realty | 19,355 | 1.45 | 12 | 0.0 | CHEAP_VS_OWN | 26.6 | 0.59 | -1.6 | -1.9 |
| 144 | CHALET | Chalet Hotels Limited | Leisure Services | 19,223 | 1.72 | 11 | 31.9 | PLEDGE25 CHEAP_VS_OWN | 32.6 | 0.57 |  |  |
| 145 | CASTROLIND | Castrol India Limited | Petroleum Products | 19,138 | 1.32 | 12 | 0.0 | WAIT | 19.0 | 0.99 | -0.2 | -0.2 |
| 146 | KAYNES | Kaynes Technology India Limited | Industrial Manufacturing | 18,127 | 2.46 | 12 |  | WAIT CHEAP_VS_OWN | 67.7 | 0.62 |  |  |
| 147 | CAMS | Computer Age Management Services L | Capital Markets | 18,090 | 1.55 | 12 |  |  | 35.3 | 0.87 |  |  |
| 148 | ZENTEC | Zen Technologies Limited | Aerospace & Defense | 18,003 | 2.43 | 12 | 0.0 |  | 85.2 | 1.12 | +0.8 | -0.9 |
| 149 | ELGIEQUIP | Elgi Equipments Limited | Industrial Products | 17,844 | 1.37 | 12 | 0.9 |  | 39.0 | 0.91 | -1.2 | -1.3 |
| 150 | JUBLPHARMA | Jubilant Pharmova Limited | Pharmaceuticals & Biotechnology | 17,588 | 1.39 | 11 | 6.5 | WAIT | 67.0 | 2.11 | +0.7 | +0.5 |
| 151 | SHILPAMED | Shilpa Medicare Limited | Pharmaceuticals & Biotechnology | 17,524 | 1.68 | 12 | 4.9 |  | 52.5 | 0.75 | +3.2 | +2.1 |
| 152 | MINDACORP | Minda Corporation Limited | Auto Components | 17,306 | 1.65 | 12 |  |  | 30.5 | 0.74 | +1.4 | -0.3 |
| 153 | ERIS | Eris Lifesciences Limited | Pharmaceuticals & Biotechnology | 17,249 | 1.85 | 12 | 21.2 |  | 24.2 | 0.75 | -1.1 | -1.1 |
| 154 | CHOICEIN | Choice International Limited | Finance | 17,140 | 2.31 | 12 | 11.4 | LENDER | 64.2 | 1.00 |  |  |
| 155 | KFINTECH | Kfin Technologies Limited | Capital Markets | 17,061 | 1.94 | 12 |  |  | 48.9 | 1.00 |  |  |
| 156 | ASTRAMICRO | Astra Microwave Products Limited | Aerospace & Defense | 16,942 | 1.48 | 12 | 0.0 |  | 78.4 | 1.31 | +2.9 | +0.2 |
| 157 | GRWRHITECH | Garware Hi-Tech Films Limited | Industrial Products | 16,666 | 1.64 | 12 |  |  | 39.1 | 1.40 |  |  |
| 158 | LUMAXTECH | Lumax Auto Technologies Limited | Auto Components | 16,355 | 2.47 | 12 | 0.0 |  | 45.1 | 1.65 | +3.5 | +1.4 |
| 159 | ANURAS | Anupam Rasayan India Limited | Chemicals & Petrochemicals | 16,228 | 1.59 | 12 | 32.9 | PLEDGE25 | 90.0 | 1.39 |  |  |
| 160 | SHAILY | Shaily Engineering Plastics Limite | Consumer Durables | 16,219 | 1.86 | 12 |  |  | 86.8 | 1.25 |  |  |
| 161 | ANANTRAJ | Anant Raj Limited | Realty | 16,138 | 2.16 | 12 | 0.0 | CHEAP_VS_OWN | 26.6 | 0.67 | -1.4 | -2.3 |
| 162 | APOLLO | Apollo Micro Systems Limited | Aerospace & Defense | 16,116 | 3.55 | 12 | 35.6 | PLEDGE25 | 112.6 | 1.48 | +2.6 | +0.5 |
| 163 | AARTIIND | Aarti Industries Limited | Chemicals & Petrochemicals | 16,088 | 1.71 | 12 | 3.6 | CHEAP_VS_OWN | 30.3 | 0.67 | -0.5 | -0.6 |
| 164 | ACE | Action Construction Equipment Limi | Agricultural, Commercial & Construction Vehicles | 15,831 | 1.43 | 12 | 0.0 |  | 31.0 | 0.99 | +0.1 | -1.1 |
| 165 | CAPLIPOINT | Caplin Point Laboratories Limited | Pharmaceuticals & Biotechnology | 15,778 | 1.52 | 12 | 0.0 |  | 22.9 | 0.98 | -0.5 | -1.2 |
| 166 | PGEL | PG Electroplast Limited | Consumer Durables | 15,777 | 2.51 | 12 | 0.0 |  | 72.5 | 1.26 | -0.6 | -1.9 |
| 167 | POLYMED | Poly Medicure Limited | Healthcare Equipment & Supplies | 15,700 | 1.71 | 12 | 0.0 |  | 49.3 | 0.85 | -1.9 | -2.0 |
| 168 | SARDAEN | Sarda Energy & Minerals Limited | Ferrous Metals | 15,696 | 1.38 | 12 | 0.0 | WAIT | 14.1 | 0.88 | -0.9 | -2.1 |
| 169 | RKFORGE | Ramkrishna Forgings Limited | Auto Components | 15,545 | 1.39 | 11 | 16.1 | ICR<1.5 S5 | 81.5 | 2.61 | +0.2 | -0.7 |
| 170 | CREDITACC | CREDITACCESS GRAMEEN LIMITED | Finance | 15,432 | 1.54 | 11 |  | LENDER CHEAP_VS_OWN | 9.7 | 0.43 | -2.5 | -2.3 |
| 171 | ASTRAZEN | AstraZeneca Pharma India Limited | Pharmaceuticals & Biotechnology | 15,246 | 2.28 | 11 | 0.0 |  | 85.8 | 0.80 | -2.0 | -1.9 |
| 172 | KPITTECH | KPIT Technologies Limited | IT - Software | 15,222 | 1.58 | 12 | 0.0 | WAIT CHEAP_VS_OWN | 28.5 | 0.51 |  |  |
| 173 | PRIVISCL | Privi Speciality Chemicals Limited | Chemicals & Petrochemicals | 15,144 | 1.64 | 12 | 0.0 |  | 40.6 | 0.76 | +2.2 | +0.2 |
| 174 | CEATLTD | CEAT Limited | Auto Components | 14,862 | 1.51 | 12 | 0.0 | WAIT | 29.1 | 1.12 | +0.3 | -0.4 |
| 175 | TRITURBINE | Triveni Turbine Limited | Electrical Equipment | 14,630 | 1.53 | 12 | 0.0 | WAIT | 49.0 | 0.90 | -2.1 | -2.0 |
| 176 | PGIL | Pearl Global Industries Limited | Textiles & Apparels | 14,461 | 1.76 | 12 | 0.0 |  | 39.8 | 2.24 | +4.3 | +0.9 |
| 177 | ECLERX | eClerx Services Limited | Commercial Services & Supplies | 14,359 | 1.62 | 12 | 0.0 | WAIT | 19.9 | 0.89 | -1.5 | -1.5 |
| 178 | PARADEEP | Paradeep Phosphates Limited | Fertilizers & Agrochemicals | 14,322 | 1.62 | 12 | 10.3 | WAIT | 16.8 | 0.80 |  |  |
| 179 | SOBHA | Sobha Limited | Realty | 13,908 | 1.39 | 12 | 0.0 | WAIT | 72.8 | 0.87 | -1.0 | -0.9 |
| 180 | SKYGOLD | SKY GOLD AND DIAMONDS LIMITED | Consumer Durables | 13,734 | 6.17 | 12 |  |  | 34.7 | 1.08 |  |  |
| 181 | ZYDUSWELL | Zydus Wellness Limited | Food Products | 13,676 | 2.21 | 10 | 0.0 |  | 55.6 | 1.43 | -0.3 | -0.2 |
| 182 | PCJEWELLER | PC Jeweller Limited | Consumer Durables | 13,594 | 2.42 | 10 | 0.0 | WAIT | 13.5 | 1.19 | +0.7 | +0.3 |
| 183 | CENTURYPLY | Century Plyboards (India) Limited | Consumer Durables | 13,537 | 1.65 | 12 | 0.0 |  | 41.9 | 0.77 | -2.8 | -2.0 |
| 184 | ICIL | Indo Count Industries Limited | Textiles & Apparels | 13,536 | 1.56 | 12 | 0.0 |  | 55.5 | 2.88 | +4.4 | +0.6 |
| 185 | RAINBOW | Rainbow Childrens Medicare Limited | Healthcare Services | 13,308 | 1.55 | 12 |  |  | 45.5 | 0.85 |  |  |
| 186 | MARKSANS | Marksans Pharma Limited | Pharmaceuticals & Biotechnology | 13,108 | 1.70 | 12 | 0.0 |  | 23.4 | 1.04 | +0.8 | -0.6 |
| 187 | ARE&M | Amara Raja Energy & Mobility Limit | Auto Components | 13,106 | 1.41 | 12 | 0.0 | WAIT | 16.4 | 0.93 | -1.2 | -1.2 |
| 188 | CCL | CCL Products (India) Limited | Agricultural Food & other Products | 13,070 | 2.02 | 12 | 0.0 |  | 28.2 | 0.89 | -0.1 | -0.9 |
| 189 | VGUARD | V-Guard Industries Limited | Consumer Durables | 12,906 | 1.53 | 12 |  | CHEAP_VS_OWN | 31.5 | 0.60 | -1.7 | -1.6 |
| 190 | VARROC | Varroc Engineering Limited | Auto Components | 12,635 | 1.44 | 10 |  | WAIT | 74.6 | 1.36 | +1.8 | +1.1 |
| 191 | METROPOLIS | Metropolis Healthcare Limited | Healthcare Services | 12,562 | 1.54 | 12 | 1.2 |  | 55.9 | 0.96 |  |  |
| 192 | BIKAJI | Bikaji Foods International Limited | Food Products | 12,502 | 1.54 | 12 |  | WAIT CHEAP_VS_OWN | 50.1 | 0.71 |  |  |
| 193 | CARTRADE | Cartrade Tech Limited | Retailing | 12,477 | 1.39 | 11 |  | WAIT | 53.3 | 0.78 |  |  |
| 194 | LLOYDSENGG | LLOYDS ENGINEERING WORKS LIMITED | Industrial Manufacturing | 12,371 | 2.89 | 12 | 10.6 | WAIT | 72.6 | 0.89 | +0.1 | -1.5 |
| 195 | PARAS | Paras Defence and Space Technologi | Aerospace & Defense | 12,334 | 2.36 | 12 |  |  | 118.5 | 1.11 |  |  |
| 196 | JSWHL | JSW Holdings Limited | Finance | 11,995 | 1.61 | 12 | 0.0 | LENDER | 59.6 | 1.05 | -1.2 | -1.3 |
| 197 | VINATIORGA | Vinati Organics Limited | Chemicals & Petrochemicals | 11,922 | 1.33 | 12 | 0.0 | WAIT CHEAP_VS_OWN | 28.9 | 0.65 | -2.0 | -2.0 |
| 198 | PRUDENT | Prudent Corporate Advisory Service | Capital Markets | 11,805 | 2.08 | 12 |  |  | 44.8 | 0.87 |  |  |
| 199 | WABAG | VA Tech Wabag Limited | Other Utilities | 11,582 | 1.52 | 12 | 0.0 | CIRP_OLD | 26.4 | 1.62 | +0.9 | +0.0 |
| 200 | MANORAMA | Manorama Industries Limited | Food Products | 11,426 | 3.76 | 12 |  | CHEAP_VS_OWN | 37.2 | 0.59 |  |  |
| 201 | BANCOINDIA | Banco Products (I) Limited | Auto Components | 11,417 | 1.67 | 12 | 0.0 |  | 21.9 | 1.30 | +1.9 | +0.2 |
| 202 | SCI | Shipping Corporation Of India Limi | Transport Services | 11,407 | 1.39 | 12 | 0.0 |  | 10.5 | 1.00 | -0.9 | -1.4 |
| 203 | THANGAMAYL | Thangamayil Jewellery Limited | Consumer Durables | 11,359 | 2.97 | 11 | 0.0 | WAIT CHEAP_VS_OWN | 29.0 | 0.71 | +0.4 | -1.0 |
| 204 | SAREGAMA | Saregama India Limited | Entertainment | 11,122 | 1.55 | 12 | 0.0 |  | 45.8 | 1.05 | -0.0 | -0.8 |
| 205 | KSB | Ksb Limited | Industrial Products | 11,071 | 1.31 | 12 | 0.0 | WAIT | 46.4 | 0.86 | -2.4 | -2.3 |
| 206 | JBMA | JBM Auto Limited | Auto Components | 11,030 | 1.59 | 12 | 0.0 | WAIT CHEAP_VS_OWN | 47.9 | 0.70 | -2.1 | -2.2 |
| 207 | GRAVITA | Gravita India Limited | Minerals & Mining | 11,029 | 1.65 | 12 | 0.0 |  | 27.4 | 0.92 | -1.2 | -2.0 |
| 208 | TECHNOE | Techno Electric & Engineering Comp | Construction | 10,972 | 2.93 | 12 |  |  | 22.6 | 0.82 | -1.2 | -1.2 |
| 209 | MGL | Mahanagar Gas Limited | Gas | 10,659 | 1.41 | 12 |  | WAIT | 16.0 | 1.44 | -1.1 | -1.0 |
| 210 | PCBL | PCBL Chemical Limited | Chemicals & Petrochemicals | 10,605 | 1.59 | 12 | 0.0 |  | 39.1 | 1.26 | -1.6 | -1.7 |
| 211 | FIVESTAR | Five-Star Business Finance Limited | Finance | 10,505 | 1.82 | 12 | 0.0 | LENDER CHEAP_VS_OWN | 9.4 | 0.49 |  |  |
| 212 | VIYASH | Viyash Scientific Limited | Pharmaceuticals & Biotechnology | 10,318 | 2.61 | 12 | 0.0 | CHEAP_VS_OWN | 43.8 | 0.38 | +0.5 | +0.3 |
| 213 | CANFINHOME | Can Fin Homes Limited | Finance | 10,177 | 1.38 | 12 | 0.0 | LENDER CHEAP_VS_OWN | 8.8 | 0.67 | -1.8 | -1.7 |
| 214 | IIFLCAPS | IIFL Capital Services Limited | Capital Markets | 10,001 | 1.55 | 12 |  | LENDER | 16.1 | 1.40 |  |  |
| 215 | TSFINV | TSF INVESTMENTS LIMITED | Finance | 9,996 | 11.40 | 12 |  | LENDER | 18.6 | 1.47 | +0.4 | -0.1 |
| 216 | TIMETECHNO | Time Technoplast Limited | Industrial Products | 9,949 | 1.51 | 12 | 0.0 |  | 18.8 | 1.07 | -0.0 | -0.4 |
| 217 | IEX | Indian Energy Exchange Limited | Capital Markets | 9,853 | 1.54 | 12 |  | CHEAP_VS_OWN | 18.8 | 0.48 | -1.5 | -1.6 |
| 218 | LEMONTREE | Lemon Tree Hotels Limited | Leisure Services | 9,828 | 1.63 | 12 | 0.0 | CHEAP_VS_OWN | 38.2 | 0.62 | -0.9 | -0.7 |
| 219 | ELECON | Elecon Engineering Company Limited | Electrical Equipment | 9,825 | 1.43 | 12 | 0.0 | WAIT | 40.1 | 1.22 | -1.7 | -1.8 |
| 220 | TIPSMUSIC | Tips Music Limited | Entertainment | 9,761 | 1.96 | 12 | 0.0 |  | 43.1 | 0.99 | +0.4 | -1.6 |
| 221 | BLS | BLS International Services Limited | Leisure Services | 9,757 | 2.04 | 12 | 0.0 | CHEAP_VS_OWN | 13.6 | 0.36 | -2.0 | -1.9 |
| 222 | HOMEFIRST | Home First Finance Company India L | Finance | 9,717 | 2.17 | 12 |  | LENDER CHEAP_VS_OWN | 15.6 | 0.52 |  |  |
| 223 | VOLTAMP | Voltamp Transformers Limited | Electrical Equipment | 9,715 | 1.65 | 12 | 0.0 |  | 30.1 | 1.24 | -0.5 | -1.2 |
| 224 | WELENT | Welspun Enterprises Limited | Construction | 9,169 | 1.32 | 12 | 0.0 |  | 18.1 | 0.89 | +1.0 | -0.0 |
| 225 | INDIAMART | Indiamart Intermesh Limited | Retailing | 9,097 | 1.50 | 12 |  | WAIT CHEAP_VS_OWN | 18.1 | 0.39 |  |  |
| 226 | HCG | Healthcare Global Enterprises Limi | Healthcare Services | 8,975 | 1.50 | 11 | 5.2 | ICR<1.5 WAIT | 846.7 | 5.85 | -0.4 | -0.9 |
| 227 | STAR | Strides Pharma Science Limited | Pharmaceuticals & Biotechnology | 8,938 | 1.38 | 12 | 33.8 | PLEDGE25 WAIT | 14.5 |  | +0.1 | +0.1 |
| 228 | MBAPL | Madhya Bharat Agro Products Limite | Fertilizers & Agrochemicals | 8,873 | 2.26 | 12 | 0.0 |  | 42.1 | 1.06 | +4.1 | -0.2 |
| 229 | SUDARSCHEM | Sudarshan Chemical Industries Limi | Chemicals & Petrochemicals | 8,776 | 4.23 | 11 | 0.0 |  | 51.2 | 1.17 | +0.1 | -0.0 |
| 230 | AAVAS | Aavas Financiers Limited | Finance | 8,771 | 1.55 | 12 |  | LENDER CHEAP_VS_OWN | 12.4 | 0.52 | -1.2 | -1.5 |
| 231 | INOXWIND | Inox Wind Limited | Electrical Equipment | 8,712 | 4.06 | 12 | 9.4 | CIRP_OLD WAIT | 24.6 |  | -2.2 | -2.5 |
| 232 | TARIL | Transformers And Rectifiers (India | Electrical Equipment | 8,703 | 2.41 | 12 | 21.8 |  | 28.4 | 0.74 | -1.0 | -1.7 |
| 233 | NEOGEN | Neogen Chemicals Limited | Chemicals & Petrochemicals | 8,668 | 1.41 | 12 | 23.0 |  | 192.9 | 1.85 |  |  |
| 234 | TANLA | Tanla Platforms Limited | IT - Software | 8,520 | 1.35 | 12 | 0.0 |  | 15.3 | 0.81 | -0.7 | -0.9 |
| 235 | APTUS | Aptus Value Housing Finance India  | Finance | 8,507 | 1.95 | 12 |  | LENDER CHEAP_VS_OWN | 8.3 | 0.38 |  |  |
| 236 | KINGFA | Kingfa Science & Technology (India | Industrial Products | 8,332 | 1.78 | 12 |  |  | 36.0 | 1.14 | +2.3 | +0.4 |
| 237 | OLECTRA | Olectra Greentech Limited | Automobiles | 8,286 | 2.22 | 12 | 0.0 | CHEAP_VS_OWN | 45.8 | 0.47 | -1.9 | -1.5 |
| 238 | GPPL | Gujarat Pipavav Port Limited | Transport Infrastructure | 8,187 | 1.34 | 12 | 0.0 | WAIT | 14.9 | 0.75 | -0.5 | -0.5 |
| 239 | GALAXYSURF | Galaxy Surfactants Limited | Chemicals & Petrochemicals | 8,075 | 1.57 | 12 | 0.0 |  | 19.8 | 0.73 | -0.8 | -0.8 |
| 240 | ESABINDIA | Esab India Limited | Industrial Products | 7,941 | 1.38 | 12 | 0.0 | WAIT | 41.4 | 0.84 | -2.3 | -2.3 |
| 241 | THYROCARE | Thyrocare Technologies Limited | Healthcare Services | 7,931 | 1.70 | 12 | 0.0 | WAIT | 55.4 | 1.15 | +1.0 | +0.8 |
| 242 | NESCO | Nesco Limited | Commercial Services & Supplies | 7,926 | 1.54 | 12 | 0.0 | WAIT | 19.7 | 1.06 | -0.1 | -0.3 |
| 243 | RAILTEL | Railtel Corporation Of India Limit | Telecom - Services | 7,798 | 2.09 | 12 |  | CHEAP_VS_OWN | 23.0 | 0.52 |  |  |
| 244 | SAFARI | Safari Industries (India) Limited | Consumer Durables | 7,783 | 1.54 | 12 |  | WAIT | 50.2 | 0.79 |  |  |
| 245 | POWERMECH | Power Mech Projects Limited | Construction | 7,777 | 1.74 | 12 |  |  | 19.4 | 0.86 | -1.0 | -1.1 |
| 246 | INTELLECT | Intellect Design Arena Limited | IT - Software | 7,741 | 1.35 | 12 |  | CHEAP_VS_OWN | 21.6 | 0.64 | -2.3 | -1.8 |
| 247 | PRICOLLTD | Pricol Limited | Auto Components | 7,708 | 2.18 | 12 |  |  | 26.7 | 0.81 | +0.1 | -1.9 |
| 248 | KRISHANA | Krishana Phoschem Limited | Fertilizers & Agrochemicals | 7,675 | 4.26 | 12 | 0.0 |  | 31.8 | 1.10 | +4.7 | +1.0 |
| 249 | RATEGAIN | Rategain Travel Technologies Limit | IT - Software | 7,670 | 3.62 | 12 |  | CHEAP_VS_OWN | 28.8 | 0.56 |  |  |
| 250 | TFCILTD | Tourism Finance Corporation of Ind | Finance | 7,669 | 1.34 | 12 | 0.0 | LENDER | 46.9 | 2.75 | +4.1 | +1.9 |
| 251 | SBCL | Shivalik Bimetal Controls Limited | Industrial Products | 7,277 | 1.36 | 12 |  |  | 63.3 | 1.70 |  |  |
| 252 | PRECWIRE | Precision Wires India Limited | Industrial Products | 7,183 | 2.18 | 12 | 0.0 |  | 40.9 | 1.17 | +1.8 | +0.1 |
| 253 | MIDHANI | Mishra Dhatu Nigam Limited | Aerospace & Defense | 7,182 | 1.38 | 12 |  |  | 48.8 | 0.89 | -0.7 | -0.9 |
| 254 | EPL | EPL Limited | Industrial Products | 7,093 | 1.41 | 12 |  | CHEAP_VS_OWN | 18.0 | 0.71 | -0.4 | -0.5 |
| 255 | GENUSPOWER | Genus Power Infrastructures Limite | Electrical Equipment | 6,973 | 5.59 | 11 | 10.0 | CHEAP_VS_OWN | 10.4 | 0.30 | -1.8 | -2.2 |
| 256 | SSWL | Steel Strips Wheels Limited | Auto Components | 6,913 | 1.51 | 12 | 0.0 |  | 22.7 | 1.40 | +2.9 | +0.8 |
| 257 | SJS | S.J.S. Enterprises Limited | Auto Components | 6,884 | 2.12 | 12 | 4.5 |  | 30.3 | 0.96 |  |  |
| 258 | GARFIBRES | Garware Technical Fibres Limited | Textiles & Apparels | 6,815 | 1.35 | 12 |  |  | 29.1 | 0.82 | -1.8 | -1.6 |
| 259 | PAISALO | Paisalo Digital Limited | Finance | 6,730 | 1.99 | 12 | 16.6 | LENDER | 25.2 | 1.18 | +1.2 | +0.4 |
| 260 | BECTORFOOD | Mrs. Bectors Food Specialities Lim | Food Products | 6,703 | 1.46 | 12 |  |  | 42.5 | 0.84 |  |  |
| 261 | ORCHPHARMA | Orchid Pharma Limited | Pharmaceuticals & Biotechnology | 6,675 | 1.45 | 10 | 0.0 | CIRP_OLD | 148.4 | 2.52 | +0.0 | -1.0 |
| 262 | OPTIEMUS | Optiemus Infracom Limited | Telecom -  Equipment & Accessories | 6,664 | 2.27 | 12 | 7.2 |  | 84.4 | 1.26 | +1.2 | -0.3 |
| 263 | SHARDAMOTR | Sharda Motor Industries Limited | Auto Components | 6,608 | 1.46 | 12 |  |  | 18.5 | 0.88 | -0.6 | -0.9 |
| 264 | STARCEMENT | Star Cement Limited | Cement & Cement Products | 6,548 | 1.37 | 12 | 1.3 | WAIT | 19.4 | 0.82 | -2.2 | -2.0 |
| 265 | TIIL | Technocraft Industries (India) Lim | Industrial Products | 6,514 | 1.52 | 12 | 0.0 |  | 17.3 | 0.90 | -0.4 | -1.0 |
| 266 | PDSL | PDS Limited | Textiles & Apparels | 6,500 | 1.47 | 12 | 0.0 |  | 50.0 | 1.32 | -0.5 | -1.0 |
| 267 | DODLA | Dodla Dairy Limited | Food Products | 6,475 | 1.50 | 12 |  | WAIT | 30.0 | 1.06 |  |  |
| 268 | SUPRAJIT | Suprajit Engineering Limited | Auto Components | 6,471 | 1.52 | 12 | 0.0 | WAIT | 34.2 | 0.92 | -0.9 | -1.0 |
| 269 | MARINE | Marine Electricals (India) Limited | Industrial Manufacturing | 6,461 | 2.27 | 12 |  |  | 81.3 | 1.39 | +3.5 | +1.0 |
| 270 | SMLMAH | SML Mahindra Limited | Agricultural, Commercial & Construction Vehicles | 6,364 | 1.50 | 12 | 0.0 | WAIT | 43.2 | 1.30 | +1.1 | +0.5 |
| 271 | CAMPUS | Campus Activewear Limited | Consumer Durables | 6,281 | 1.32 | 12 |  | CHEAP_VS_OWN | 39.7 | 0.53 |  |  |
| 272 | MAHLIFE | Mahindra Lifespace Developers Limi | Realty | 6,269 | 3.80 | 10 | 0.0 | WAIT CHEAP_VS_OWN | 20.1 | 0.34 | -1.9 | -1.8 |
| 273 | SONATSOFTW | Sonata Software Limited | IT - Software | 6,244 | 1.40 | 11 | 0.0 | WAIT CHEAP_VS_OWN | 13.6 | 0.56 | -1.9 | -2.2 |
| 274 | SKIPPER | Skipper Limited | Electrical Equipment | 6,171 | 2.36 | 12 |  | CHEAP_VS_OWN | 23.5 | 0.67 | -0.0 | -0.6 |
| 275 | GREENLAM | Greenlam Industries Limited | Consumer Durables | 6,049 | 1.50 | 10 |  | WAIT | 70.6 | 1.37 | -1.5 | -1.5 |
| 276 | TCI | Transport Corporation of India Lim | Transport Services | 6,033 | 1.34 | 12 | 0.0 | CHEAP_VS_OWN | 13.1 | 0.69 | -2.9 | -2.1 |
| 277 | SHARDACROP | Sharda Cropchem Limited | Fertilizers & Agrochemicals | 6,028 | 1.47 | 12 | 0.0 | CHEAP_VS_OWN | 9.4 | 0.54 | -1.2 | -1.0 |
| 278 | JUSTDIAL | Just Dial Limited | Retailing | 5,994 | 1.33 | 12 | 0.0 | WAIT | 11.7 | 0.89 | -0.9 | -0.8 |
| 279 | KPIGREEN | KPI Green Energy Limited | Power | 5,901 | 3.76 | 12 | 44.7 | PLEDGE25 WAIT CHEAP_VS_OWN | 13.7 | 0.63 |  |  |
| 280 | NEWGEN | Newgen Software Technologies Limit | IT - Software | 5,876 | 1.48 | 12 |  | CHEAP_VS_OWN | 18.4 | 0.61 | -1.9 | -2.0 |
| 281 | GOKULAGRO | Gokul Agro Resources Limited | Agricultural Food & other Products | 5,866 | 2.11 | 12 | 13.7 | WAIT | 12.6 | 0.95 | +0.4 | -1.6 |
| 282 | SFL | Sheela Foam Limited | Consumer Durables | 5,770 | 1.50 | 12 | 0.0 | CHEAP_VS_OWN | 23.0 | 0.40 | -1.1 | -1.4 |
| 283 | SUPRIYA | Supriya Lifescience Limited | Pharmaceuticals & Biotechnology | 5,727 | 1.69 | 12 |  | WAIT | 32.3 | 1.12 |  |  |
| 284 | STYLAMIND | Stylam Industries Limited | Consumer Durables | 5,590 | 1.31 | 12 |  |  | 32.1 | 1.20 |  |  |
| 285 | FIEMIND | Fiem Industries Limited | Auto Components | 5,546 | 1.69 | 12 | 0.0 |  | 19.6 | 1.00 | +0.1 | -1.4 |
| 286 | GULFOILLUB | Gulf Oil Lubricants India Limited | Petroleum Products | 5,519 | 1.51 | 12 | 0.0 |  | 13.6 | 0.86 | +0.2 | +0.3 |
| 287 | KDDL | KDDL Limited | Consumer Durables | 5,453 | 1.94 | 12 | 0.0 |  | 48.9 | 1.41 | +2.1 | -0.2 |
| 288 | ARTEMISMED | Artemis Medicare Services Limited | Healthcare Services | 5,398 | 1.41 | 12 | 0.0 |  | 47.0 | 1.08 |  |  |
| 289 | FCL | Fineotex Chemical Limited | Chemicals & Petrochemicals | 5,303 | 2.41 | 12 |  | WAIT | 31.8 | 4.56 | +0.5 | -0.7 |
| 290 | VADILALIND | Vadilal Industries Limited | Food Products | 5,151 | 1.63 | 11 | 7.5 |  | 21.4 | 1.05 | +1.7 | -0.7 |
| 291 | EMIL | Electronics Mart India Limited | Retailing | 5,135 | 1.41 | 12 |  | CHEAP_VS_OWN | 22.3 | 0.55 |  |  |
| 292 | V2RETAIL | V2 Retail Limited | Retailing | 5,134 | 3.91 | 11 | 1.8 | CIRP_OLD CHEAP_VS_OWN | 27.8 | 0.29 | -0.8 | -0.3 |
| 293 | GOODLUCK | Goodluck India Limited | Industrial Products | 5,104 | 1.49 | 12 | 0.0 |  | 23.7 | 1.22 | +1.3 | -1.0 |
| 294 | LUMAXIND | Lumax Industries Limited | Auto Components | 5,059 | 1.97 | 12 | 0.0 |  | 27.1 | 0.84 | +1.2 | +0.8 |
| 295 | CARERATING | CARE Ratings Limited | Capital Markets | 4,986 | 1.71 | 12 |  |  | 25.8 | 0.87 | +0.6 | +0.3 |
| 296 | IFBIND | IFB Industries Limited | Consumer Durables | 4,964 | 1.45 | 12 | 0.0 | WAIT CHEAP_VS_OWN | 32.9 | 0.46 | -1.1 | -0.9 |
| 297 | MANINDS | Man Industries (India) Limited | Industrial Products | 4,944 | 1.54 | 12 | 20.1 |  | 19.5 | 1.20 | +1.5 | +0.2 |
| 298 | TEXRAIL | Texmaco Rail & Engineering Limited | Industrial Manufacturing | 4,912 | 1.31 | 12 | 0.0 | CHEAP_VS_OWN | 18.7 | 0.47 | -1.0 | -0.8 |
| 299 | LGBBROSLTD | LG Balakrishnan & Bros Limited | Auto Components | 4,878 | 1.51 | 12 | 0.0 | WAIT | 15.3 | 1.09 | -1.0 | -1.2 |
| 300 | NRBBEARING | NRB Bearing Limited | Auto Components | 4,872 | 1.31 | 11 | 3.3 | WAIT | 34.3 | 1.63 | +2.4 | +0.9 |
| 301 | MASTEK | Mastek Limited | IT - Software | 4,831 | 1.35 | 12 | 0.0 | CHEAP_VS_OWN | 11.3 | 0.56 | -1.7 | -1.6 |
| 302 | BAJAJCON | Bajaj Consumer Care Limited | Personal Products | 4,794 | 1.33 | 12 | 0.0 |  | 19.3 | 0.91 | +0.7 | +0.9 |
| 303 | RUSTOMJEE | Keystone Realtors Limited | Realty | 4,779 | 2.78 | 12 |  | CHEAP_VS_OWN | 39.5 | 0.71 |  |  |
| 304 | MASFIN | MAS Financial Services Limited | Finance | 4,719 | 1.92 | 12 |  | LENDER CHEAP_VS_OWN | 11.3 | 0.65 | -1.2 | -1.2 |
| 305 | PARAGMILK | Parag Milk Foods Limited | Food Products | 4,702 | 1.34 | 12 | 0.0 | WAIT | 37.3 | 1.58 | +2.5 | +1.5 |
| 306 | DATAPATTNS | Data Patterns (India) Limited | Aerospace & Defense | 4,693 | 1.55 | 12 |  |  | 109.2 | 1.52 |  |  |
| 307 | DPABHUSHAN | D. P. Abhushan Limited | Consumer Durables | 4,681 | 2.01 | 12 |  | WAIT | 20.5 | 0.92 | +1.7 | -0.9 |
| 308 | SMSPHARMA | SMS Pharmaceuticals Limited | Pharmaceuticals & Biotechnology | 4,586 | 1.62 | 12 | 18.0 |  | 38.7 | 1.16 | +2.5 | +0.8 |
| 309 | EMUDHRA | eMudhra Limited | IT - Services | 4,584 | 2.48 | 12 |  | CHEAP_VS_OWN | 37.4 | 0.65 |  |  |
| 310 | MOREPENLAB | Morepen Laboratories Limited | Pharmaceuticals & Biotechnology | 4,543 | 1.49 | 12 | 0.0 |  | 24.2 | 0.86 | +0.8 | +0.3 |
| 311 | FOSECOIND | Foseco India Limited | Chemicals & Petrochemicals | 4,520 | 1.50 | 12 | 0.0 |  | 46.7 | 1.28 | +1.0 | -0.1 |
| 312 | HAPPSTMNDS | Happiest Minds Technologies Limite | IT - Software | 4,492 | 1.60 | 12 | 0.0 | CHEAP_VS_OWN | 19.4 | 0.39 |  |  |
| 313 | RAMRAT | Ram Ratna Wires Limited | Electrical Equipment | 4,483 | 2.43 | 12 | 0.0 |  | 31.9 | 0.89 |  |  |
| 314 | SHAKTIPUMP | Shakti Pumps (India) Limited | Industrial Products | 4,381 | 3.95 | 12 | 0.0 | WAIT | 27.3 | 1.05 | -1.7 | -1.5 |
| 315 | MAPMYINDIA | C.E. Info Systems Limited | IT - Software | 4,350 | 1.59 | 12 |  | CHEAP_VS_OWN | 28.1 | 0.41 |  |  |
| 316 | RPGLIFE | RPG Life Sciences Limited | Pharmaceuticals & Biotechnology | 4,267 | 1.36 | 12 | 0.0 | WAIT | 40.3 | 1.40 | +0.1 | -1.7 |
| 317 | SWARAJENG | Swaraj Engines Limited | Industrial Products | 4,247 | 1.57 | 12 | 0.0 |  | 20.0 | 0.94 | -0.6 | -0.8 |
| 318 | EPIGRAL | Epigral Limited | Chemicals & Petrochemicals | 4,216 | 1.37 | 12 | 0.0 |  | 14.8 | 0.81 |  |  |
| 319 | SUBROS | Subros Limited | Industrial Products | 4,214 | 1.45 | 12 | 0.0 | CHEAP_VS_OWN | 24.7 | 0.59 | -1.4 | -1.4 |
| 320 | GOLDIAM | Goldiam International Limited | Consumer Durables | 4,198 | 2.04 | 12 | 0.0 |  | 15.5 | 0.73 | -0.7 | -1.5 |
| 321 | DATAMATICS | Datamatics Global Services Limited | IT - Services | 4,170 | 1.34 | 12 | 0.0 |  | 18.4 | 1.04 | -1.6 | -1.6 |
| 322 | NITINSPIN | Nitin Spinners Limited | Textiles & Apparels | 4,139 | 1.38 | 12 | 0.0 |  | 15.6 | 1.28 | +3.7 | +0.2 |
| 323 | CCAVENUE | AvenuesAI Limited | Financial Technology (Fintech) | 4,128 | 4.01 | 12 | 0.0 | WAIT CHEAP_VS_OWN | 12.0 | 0.39 | -1.8 | -2.0 |
| 324 | LATENTVIEW | Latent View Analytics Limited | IT - Software | 4,118 | 1.95 | 12 |  | CHEAP_VS_OWN | 20.6 | 0.41 |  |  |
| 325 | GUFICBIO | Gufic Biosciences Limited | Pharmaceuticals & Biotechnology | 4,087 | 1.36 | 12 | 0.0 |  | 49.8 | 1.24 | -0.5 | -1.1 |
| 326 | TCPLPACK | TCPL Packaging Limited | Industrial Products | 3,960 | 1.30 | 12 | 0.0 |  | 30.0 | 1.46 | +1.2 | -0.7 |
| 327 | DEEPINDS | Deep Industries Limited | Oil | 3,931 | 2.58 | 10 |  | WAIT |  |  |  |  |
| 328 | HARSHA | Harsha Engineers International Lim | Industrial Products | 3,907 | 1.34 | 11 |  |  | 23.9 | 0.78 |  |  |
| 329 | SOTL | Savita Oil Technologies Limited | Petroleum Products | 3,905 | 1.49 | 12 | 0.0 | CHEAP_VS_OWN | 6.7 | 0.40 | +0.4 | +0.0 |
| 330 | TATVA | Tatva Chintan Pharma Chem Limited | Chemicals & Petrochemicals | 3,898 | 1.42 | 11 |  |  | 61.9 | 0.75 |  |  |
| 331 | ASHAPURMIN | Ashapura Minechem Limited | Minerals & Mining | 3,838 | 2.00 | 12 | 0.0 | CIRP_OLD WAIT | 10.6 | 0.80 | -1.7 | -2.2 |
| 332 | ORIENTELEC | Orient Electric Limited | Consumer Durables | 3,755 | 1.38 | 12 | 0.0 | CHEAP_VS_OWN | 30.0 | 0.60 | -0.9 | -1.1 |
| 333 | UNIVCABLES | Universal Cables Limited | Industrial Products | 3,739 | 1.66 | 12 | 0.0 |  | 17.3 | 0.99 | +0.8 | +0.1 |
| 334 | VISHNU | Vishnu Chemicals Limited | Chemicals & Petrochemicals | 3,735 | 1.36 | 12 | 0.0 |  | 24.5 | 1.00 | -0.9 | -1.5 |
| 335 | SWSOLAR | Sterling and Wilson Renewable Ener | Construction | 3,732 | 4.04 | 10 | 27.6 | PLEDGE25 | 18.2 |  |  |  |
| 336 | SHAREINDIA | Share India Securities Limited | Capital Markets | 3,673 | 1.39 | 12 | 40.4 | PLEDGE25 LENDER | 10.1 | 0.84 |  |  |
| 337 | ASHIANA | Ashiana Housing Limited | Realty | 3,652 | 1.93 | 10 | 0.0 | CHEAP_VS_OWN | 25.4 | 0.37 | -0.1 | -0.5 |
| 338 | SBC | SBC Exports Limited | Textiles & Apparels | 3,593 | 2.59 | 12 | 41.5 | PLEDGE25 | 88.8 | 1.78 |  |  |
| 339 | TBZ | Tribhovandas Bhimji Zaveri Limited | Consumer Durables | 3,553 | 1.48 | 12 |  |  | 18.1 | 1.09 | +3.5 | +2.0 |
| 340 | MPSLTD | MPS Limited | Printing & Publication | 3,549 | 1.60 | 12 | 0.0 | WAIT | 19.0 | 0.91 | -1.0 | -1.2 |
| 341 | AURIONPRO | Aurionpro Solutions Limited | IT - Software | 3,545 | 1.94 | 12 | 0.0 | WAIT CHEAP_VS_OWN | 17.9 | 0.71 | -1.8 | -1.9 |
| 342 | JASH | Jash Engineering Limited | Industrial Manufacturing | 3,524 | 1.79 | 11 | 0.0 |  | 39.3 | 1.17 | -0.0 | -1.9 |
| 343 | TVSSRICHAK | TVS Srichakra Limited | Auto Components | 3,506 | 1.48 | 11 | 0.0 |  | 27.9 | 0.77 | +0.5 | +0.1 |
| 344 | SEAMECLTD | Seamec Limited | Transport Services | 3,484 | 2.18 | 10 | 0.0 | CHEAP_VS_OWN | 10.4 | 0.41 | -0.2 | -0.6 |
| 345 | VENUSPIPES | Venus Pipes & Tubes Limited | Industrial Products | 3,466 | 1.87 | 12 | 0.0 | WAIT | 33.4 | 0.96 |  |  |
| 346 | AHLUCONT | Ahluwalia Contracts (India) Limite | Construction | 3,430 | 1.52 | 12 | 0.0 | CHEAP_VS_OWN | 12.2 | 0.57 | -2.6 | -3.0 |
| 347 | PITTIENG | Pitti Engineering Limited | Industrial Manufacturing | 3,403 | 1.72 | 12 | 0.0 | WAIT | 33.7 | 1.09 | -1.2 | -1.7 |
| 348 | HUBTOWN | Hubtown Limited | Realty | 3,384 | 2.72 | 11 | 15.9 | WAIT | 40.2 | 1.49 | -0.1 | -0.6 |
| 349 | HERITGFOOD | Heritage Foods Limited | Food Products | 3,365 | 1.41 | 12 | 0.0 | WAIT | 29.2 | 1.34 | -0.7 | -0.5 |
| 350 | SANGHVIMOV | Sanghvi Movers Limited | Commercial Services & Supplies | 3,350 | 1.36 | 12 | 0.0 |  | 21.3 | 1.00 | -0.6 | -1.1 |
| 351 | JTEKTINDIA | Jtekt India Limited | Auto Components | 3,303 | 1.44 | 12 | 0.0 | WAIT | 46.3 | 1.01 | -1.6 | -1.4 |
| 352 | SASKEN | Sasken Technologies Limited | IT - Services | 3,268 | 2.92 | 12 | 0.0 |  | 38.8 | 1.24 | +1.5 | +0.5 |
| 353 | ADVENZYMES | Advanced Enzyme Technologies Limit | Pharmaceuticals & Biotechnology | 3,238 | 1.33 | 12 | 0.0 | CHEAP_VS_OWN | 19.1 | 0.68 | -1.2 | -1.2 |
| 354 | VSTIND | VST Industries Limited | Cigarettes & Tobacco Products | 3,227 | 1.67 | 12 | 0.0 |  | 12.4 | 0.77 | -2.0 | -2.5 |
| 355 | INDRAMEDCO | Indraprastha Medical Corporation L | Healthcare Services | 3,203 | 1.32 | 12 | 0.0 |  | 16.7 | 0.96 | -1.0 | -1.5 |
| 356 | RSYSTEMS | R Systems International Limited | IT - Services | 3,201 | 1.41 | 12 | 0.0 | CHEAP_VS_OWN | 14.4 | 0.56 | -2.0 | -2.0 |
| 357 | JKIL | J.Kumar Infraprojects Limited | Construction | 3,168 | 1.34 | 12 | 22.7 |  | 7.9 | 0.74 | -2.1 | -2.1 |
| 358 | WEBELSOLAR | Websol Energy System Limited | Electrical Equipment | 3,138 | 1.52 | 10 | 15.6 | CHEAP_VS_OWN | 9.1 | 0.40 | -1.1 | -1.6 |
| 359 | WONDERLA | Wonderla Holidays Limited | Leisure Services | 3,067 | 1.33 | 11 | 0.0 |  | 29.5 | 0.93 | -1.4 | -1.3 |
| 360 | ARVSMART | Arvind SmartSpaces Limited | Realty | 3,055 | 2.80 | 12 | 0.0 | WAIT CHEAP_VS_OWN | 16.0 | 0.43 | -0.6 | -1.2 |
| 361 | PREMEXPLN | Premier Explosives Limited | Chemicals & Petrochemicals | 2,994 | 1.82 | 12 |  |  | 108.1 | 1.25 | -0.3 | -0.9 |
| 362 | SANDHAR | Sandhar Technologies Limited | Auto Components | 2,986 | 1.72 | 12 |  | WAIT CHEAP_VS_OWN | 15.7 | 0.72 | -0.7 | -0.5 |
| 363 | HIRECT | Hirect Limited | Industrial Manufacturing | 2,884 | 2.37 | 12 | 8.9 | WAIT | 48.6 | 0.75 | +0.1 | -0.4 |
| 364 | GATEWAY | Gateway Distriparks Limited | Transport Services | 2,876 | 1.50 | 11 |  | WAIT | 12.2 | 0.95 |  |  |
| 365 | PSPPROJECT | PSP Projects Limited | Construction | 2,849 | 1.65 | 12 |  |  | 32.6 | 1.54 | -1.4 | -1.3 |
| 366 | HLEGLAS | HLE Glascoat Limited | Industrial Manufacturing | 2,827 | 1.46 | 12 |  |  | 73.8 | 1.20 |  |  |
| 367 | MAYURUNIQ | Mayur Uniquoters Ltd | Consumer Durables | 2,825 | 1.37 | 12 | 0.0 | CHEAP_VS_OWN | 12.6 | 0.68 | -0.3 | -0.5 |
| 368 | BBL | Bharat Bijlee Limited | Electrical Equipment | 2,792 | 1.56 | 12 | 0.0 |  | 21.5 | 0.93 | -1.3 | -1.6 |
| 369 | REFEX | Refex Industries Limited | Other Utilities | 2,769 | 1.41 | 12 | 43.5 | PLEDGE25 CHEAP_VS_OWN | 9.4 | 0.73 | -1.6 | -2.4 |
| 370 | AJMERA | Ajmera Realty & Infra India Limite | Realty | 2,748 | 2.74 | 12 | 0.0 |  | 16.2 | 0.74 | -1.1 | -1.2 |
| 371 | SATIN | Satin Creditcare Network Limited | Finance | 2,741 | 1.81 | 12 | 0.0 | LENDER | 5.1 | 0.79 | +1.0 | +0.7 |
| 372 | ANTELOPUS | Antelopus Selan Energy Limited | Oil | 2,732 | 3.09 | 12 | 0.0 |  | 20.5 | 0.92 | +0.0 | -0.4 |
| 373 | ROUTE | ROUTE MOBILE LIMITED | Telecom - Services | 2,706 | 1.51 | 12 |  | CHEAP_VS_OWN | 22.4 | 0.28 |  |  |
| 374 | PANAMAPET | Panama Petrochem Limited | Petroleum Products | 2,705 | 2.31 | 12 | 0.0 | CHEAP_VS_OWN | 4.0 | 0.44 | +0.1 | -0.5 |
| 375 | RAMCOIND | Ramco Industries Limited | Other Construction Materials | 2,705 | 1.33 | 12 | 0.2 |  | 8.0 | 0.73 | +0.5 | +0.4 |
| 376 | ALEMBICLTD | Alembic Limited | Realty | 2,701 | 1.56 | 12 | 0.0 |  | 7.6 | 0.87 | -0.4 | -0.5 |
| 377 | INDNIPPON | India Nippon Electricals Limited | Auto Components | 2,694 | 1.84 | 12 | 0.0 | WAIT | 23.7 | 1.05 | +2.3 | +1.3 |
| 378 | APCOTEXIND | Apcotex Industries Limited | Industrial Products | 2,685 | 1.67 | 12 | 0.0 | CHEAP_VS_OWN | 15.7 | 0.54 | -0.2 | -0.4 |
| 379 | TALBROAUTO | Talbros Automotive Components Limi | Auto Components | 2,591 | 1.34 | 12 | 0.0 |  | 21.3 | 1.22 | +1.1 | -0.7 |
| 380 | KERNEX | Kernex Microsystems (India) Limite | Transport Services | 2,575 | 9.06 | 10 | 8.9 |  | 8.2 |  | +0.7 | -1.5 |
| 381 | KKCL | Kewal Kiran Clothing Limited | Textiles & Apparels | 2,511 | 1.52 | 12 | 0.0 | CHEAP_VS_OWN | 16.6 | 0.71 | -1.8 | -1.6 |
| 382 | MACPOWER | Macpower CNC Machines Limited | Industrial Manufacturing | 2,505 | 1.91 | 12 |  |  | 58.3 | 1.79 | +3.8 | +0.6 |
| 383 | SPAL | S. P. Apparels Limited | Textiles & Apparels | 2,496 | 1.50 | 12 |  |  | 23.2 | 1.30 | +0.7 | -0.2 |
| 384 | VAIBHAVGBL | Vaibhav Global Limited | Consumer Durables | 2,482 | 1.39 | 12 | 0.0 | WAIT CHEAP_VS_OWN | 8.9 | 0.36 | -0.9 | -1.6 |
| 385 | CARYSIL | CARYSIL LIMITED | Consumer Durables | 2,478 | 1.69 | 12 |  | CHEAP_VS_OWN | 22.9 | 0.70 |  |  |
| 386 | MONARCH | Monarch Networth Capital Limited | Capital Markets | 2,474 | 2.00 | 12 | 5.5 | LENDER WAIT | 12.8 | 0.81 |  |  |
| 387 | ADFFOODS | ADF Foods Limited | Food Products | 2,433 | 1.56 | 12 | 0.0 | WAIT | 26.7 | 0.81 | -1.9 | -1.6 |
| 388 | ADOR | Ador Welding Limited | Industrial Products | 2,423 | 1.48 | 10 | 0.0 | CHEAP_VS_OWN | 21.1 | 0.72 | -0.2 | -0.7 |
| 389 | SAKAR | Sakar Healthcare Limited | Pharmaceuticals & Biotechnology | 2,413 | 2.05 | 12 |  |  | 56.3 | 1.26 | +3.9 | +1.4 |
| 390 | ONEPOINT | One Point One Solutions Limited | Commercial Services & Supplies | 2,411 | 3.46 | 12 | 39.4 | PLEDGE25 | 45.0 | 1.33 | +2.3 | -0.4 |
| 391 | ROSSARI | Rossari Biotech Limited | Chemicals & Petrochemicals | 2,378 | 1.57 | 12 |  | CHEAP_VS_OWN | 15.6 | 0.44 |  |  |
| 392 | BHAGCHEM | Bhagiradha Chemicals & Industries  | Fertilizers & Agrochemicals | 2,363 | 1.35 | 11 |  | WAIT CHEAP_VS_OWN | 86.0 | 0.63 |  |  |
| 393 | SUNDROP | Sundrop Brands Limited | Food Products | 2,357 | 2.07 | 10 | 0.0 | CHEAP_VS_OWN | 57.4 | 0.51 | -1.5 | -1.6 |
| 394 | CANTABIL | Cantabil Retail India Limited | Textiles & Apparels | 2,307 | 1.52 | 12 | 0.0 | WAIT | 23.6 | 0.80 | -0.8 | -1.3 |
| 395 | PIXTRANS | Pix Transmissions Limited | Industrial Products | 2,302 | 1.31 | 12 |  |  | 16.3 | 0.79 |  |  |
| 396 | GANECOS | Ganesha Ecosphere Limited | Textiles & Apparels | 2,280 | 1.55 | 11 | 41.1 | PLEDGE25 CHEAP_VS_OWN | 26.8 | 0.70 | -2.0 | -2.2 |
| 397 | SIRCA | Sirca Paints India Limited | Consumer Durables | 2,269 | 1.85 | 12 |  |  | 32.5 | 0.82 | -1.6 | -1.8 |
| 398 | STOVEKRAFT | Stove Kraft Limited | Consumer Durables | 2,268 | 1.45 | 12 | 15.7 |  | 40.2 | 0.75 |  |  |
| 399 | GEOJITFSL | Geojit Financial Services Limited | Capital Markets | 2,262 | 1.41 | 12 | 2.3 | LENDER WAIT | 33.9 | 2.32 | -0.5 | -0.6 |
| 400 | KAPSTON | Kapston Services Limited | Commercial Services & Supplies | 2,225 | 1.92 | 12 | 0.0 |  | 68.8 | 1.61 | +5.4 | +2.4 |
| 401 | GLOBUSSPR | Globus Spirits Limited | Beverages | 2,206 | 1.35 | 12 | 0.0 |  | 21.5 | 0.98 | -1.7 | -1.6 |
| 402 | SAKSOFT | Saksoft Limited | IT - Software | 2,191 | 1.37 | 12 | 0.0 | WAIT | 16.8 | 0.85 | -1.3 | -1.6 |
| 403 | VIMTALABS | Vimta Labs Limited | Healthcare Services | 2,153 | 1.38 | 12 | 0.0 |  | 26.7 | 0.94 | -0.6 | -1.0 |
| 404 | COSMOFIRST | COSMO FIRST LIMITED | Industrial Products | 2,150 | 1.62 | 12 | 0.0 |  | 9.7 | 0.78 | -0.7 | -1.0 |
| 405 | REPCOHOME | Repco Home Finance Limited | Finance | 2,132 | 1.31 | 12 | 0.0 | LENDER | 4.3 | 0.76 | -0.7 | -0.5 |
| 406 | HPL | HPL Electric & Power Limited | Industrial Manufacturing | 2,117 | 1.59 | 12 | 3.0 | CHEAP_VS_OWN | 22.9 | 0.60 | -1.1 | -1.2 |
| 407 | CONFIPET | Confidence Petroleum India Limited | Gas | 2,072 | 2.50 | 12 | 20.4 | CHEAP_VS_OWN | 11.4 | 0.53 |  |  |
| 408 | MAHASTEEL | Mahamaya Steel Industries Limited | Industrial Products | 2,058 | 1.35 | 12 |  |  | 192.4 | 6.66 | +2.7 | +1.7 |
| 409 | MOLDTKPAC | Mold-Tek Packaging Limited | Industrial Products | 2,039 | 1.45 | 12 | 1.8 | CHEAP_VS_OWN | 25.0 | 0.68 | -1.3 | -1.3 |
| 410 | KICL | Kalyani Investment Company Limited | Finance | 1,996 | 1.42 | 11 | 0.0 | LENDER | 36.0 | 1.24 | -0.8 | -0.8 |
| 411 | GMBREW | GM Breweries Limited | Beverages | 1,966 | 1.38 | 12 | 0.0 |  | 11.4 | 1.00 | -0.3 | -0.4 |
| 412 | RAJRATAN | Rajratan Global Wire Limited | Auto Components | 1,962 | 1.56 | 12 |  | CHEAP_VS_OWN | 23.6 | 0.64 |  |  |
| 413 | CNL | Creative Newtech Limited | Commercial Services & Supplies | 1,941 | 1.68 | 12 |  |  | 27.3 | 1.08 | +2.2 | -0.5 |
| 414 | MENONBE | Menon Bearings Limited | Auto Components | 1,934 | 1.69 | 12 | 0.0 |  | 37.3 | 1.41 | +4.8 | +2.3 |
| 415 | VENUSREM | Venus Remedies Limited | Pharmaceuticals & Biotechnology | 1,933 | 1.56 | 12 | 0.0 |  | 15.9 | 1.07 | +2.3 | +1.7 |
| 416 | PARACABLES | Paramount Communications Limited | Industrial Products | 1,906 | 2.41 | 12 | 0.0 |  | 25.3 | 1.16 | -0.7 | -0.9 |
| 417 | WINDLAS | Windlas Biotech Limited | Pharmaceuticals & Biotechnology | 1,906 | 1.76 | 12 |  |  | 29.0 | 1.03 |  |  |
| 418 | SHK | S H Kelkar and Company Limited | Chemicals & Petrochemicals | 1,878 | 1.44 | 11 | 8.3 | WAIT | 19.9 | 0.90 | -1.4 | -1.2 |
| 419 | NGLFINE | NGL Fine-Chem Limited | Pharmaceuticals & Biotechnology | 1,852 | 1.93 | 12 |  |  | 29.0 | 0.80 |  |  |
| 420 | MANAKCOAT | Manaksia Coated Metals & Industrie | Industrial Products | 1,841 | 1.36 | 12 | 0.0 |  | 38.4 | 1.44 | +2.3 | -0.0 |
| 421 | SMCGLOBAL | SMC Global Securities Limited | Capital Markets | 1,808 | 1.55 | 12 | 8.4 | LENDER | 15.6 | 2.36 |  |  |
| 422 | SILVERTUC | Silver Touch Technologies Limited | IT - Software | 1,768 | 2.03 | 12 | 4.1 | WAIT CHEAP_VS_OWN | 17.4 | 0.25 | -1.7 | -1.2 |
| 423 | BODALCHEM | Bodal Chemicals Limited | Chemicals & Petrochemicals | 1,743 | 1.94 | 10 | 0.0 | ICR<1.5 CHEAP_VS_OWN | 12.1 | 0.47 | +2.5 | +2.4 |
| 424 | NDRAUTO | Ndr Auto Components Limited | Auto Components | 1,716 | 1.73 | 12 |  |  | 24.6 | 1.06 |  |  |
| 425 | ARMANFIN | Arman Financial Services Limited | Finance | 1,697 | 1.38 | 10 |  | LENDER CHEAP_VS_OWN | 10.6 | 0.60 | -1.3 | -1.5 |
| 426 | ALICON | Alicon Castalloy Limited | Auto Components | 1,692 | 1.52 | 12 | 0.0 |  | 32.5 | 1.12 | +0.1 | -0.1 |
| 427 | LANDMARK | Landmark Cars Limited | Automobiles | 1,682 | 1.68 | 12 |  | CHEAP_VS_OWN | 37.4 | 0.62 |  |  |
| 428 | EIMCOELECO | Eimco Elecon (India) Limited | Industrial Manufacturing | 1,651 | 1.34 | 12 | 0.0 |  | 39.2 | 1.32 | +1.3 | +0.3 |
| 429 | FAZE3Q | Faze Three Limited | Textiles & Apparels | 1,626 | 1.86 | 11 |  |  | 31.4 | 1.12 |  |  |
| 430 | DYCL | Dynamic Cables Limited | Industrial Products | 1,607 | 2.03 | 12 |  | CHEAP_VS_OWN | 17.1 | 0.62 |  |  |
| 431 | AVTNPL | AVT Natural Products Limited | Agricultural Food & other Products | 1,600 | 1.72 | 12 | 0.0 |  | 15.8 | 0.79 | +0.4 | -0.1 |
| 432 | BFINVEST | BF Investment Limited | Finance | 1,584 | 2.39 | 11 | 0.0 | LENDER WAIT CHEAP_VS_OWN | 4.0 | 0.70 | -1.4 | -1.4 |
| 433 | TEAMLEASE | Teamlease Services Limited | Commercial Services & Supplies | 1,565 | 1.42 | 12 | 1.6 | WAIT CHEAP_VS_OWN | 11.8 | 0.32 | -1.2 | -1.9 |
| 434 | SHREEPUSHK | Shree Pushkar Chemicals & Fertilis | Chemicals & Petrochemicals | 1,560 | 1.66 | 12 | 0.0 |  | 17.4 | 1.05 | +1.9 | +0.8 |
| 435 | HITECH | Hi-Tech Pipes Limited | Industrial Products | 1,549 | 2.04 | 12 | 12.9 | CHEAP_VS_OWN | 15.4 | 0.64 | -1.8 | -1.7 |
| 436 | AMRUTANJAN | Amrutanjan Health Care Limited | Pharmaceuticals & Biotechnology | 1,547 | 1.41 | 12 | 0.0 | CHEAP_VS_OWN | 27.0 | 0.66 | -1.4 | -1.4 |
| 437 | GOCLCORP | GOCL Corporation Limited | Chemicals & Petrochemicals | 1,544 | 1.47 | 12 | 0.0 | WAIT CHEAP_VS_OWN | 4.2 | 0.47 | -1.2 | -1.1 |
| 438 | OAL | Oriental Aromatics Limited | Chemicals & Petrochemicals | 1,540 | 1.36 | 11 |  | ICR<1.5 S5 | 148.5 | 2.62 |  |  |
| 439 | DSSL | Dynacons Systems & Solutions Limit | IT - Services | 1,531 | 1.76 | 12 | 0.0 |  | 16.6 | 0.91 | -0.4 | -1.7 |
| 440 | ASIANENE | Asian Energy Services Limited | Oil | 1,528 | 7.46 | 11 |  |  | 18.5 |  |  |  |
| 441 | GRMOVER | GRM Overseas Limited | Agricultural Food & other Products | 1,524 | 1.49 | 12 | 0.0 | CHEAP_VS_OWN | 15.4 | 0.72 |  |  |
| 442 | RGL | Renaissance Global Limited | Consumer Durables | 1,503 | 1.50 | 12 | 0.0 |  | 12.9 | 0.94 | -0.2 | -0.4 |
| 443 | TARSONS | Tarsons Products Limited | Healthcare Equipment & Supplies | 1,488 | 1.35 | 12 |  | WAIT | 91.1 | 2.18 |  |  |
| 444 | INFOBEAN | InfoBeans Technologies Limited | IT - Software | 1,488 | 1.46 | 12 |  | CHEAP_VS_OWN | 17.5 | 0.65 | -0.5 | -1.0 |
| 445 | BHAGERIA | Bhageria Industries Limited | Chemicals & Petrochemicals | 1,484 | 2.86 | 12 |  | CHEAP_VS_OWN | 13.1 | 0.64 | +2.5 | +1.8 |
| 446 | JINDRILL | Jindal Drilling And Industries Lim | Oil | 1,462 | 2.23 | 10 | 0.0 | WAIT | 11.7 | 1.09 | -1.8 | -1.8 |
| 447 | AEROENTER | Aeroflex Enterprises Limited | Industrial Products | 1,461 | 1.69 | 12 |  | CHEAP_VS_OWN | 9.0 | 0.72 |  |  |
| 448 | NRL | Nupur Recyclers Limited | Metals & Minerals Trading | 1,460 | 1.38 | 12 |  |  | 68.6 | 1.70 |  |  |
| 449 | SHALBY | Shalby Limited | Healthcare Services | 1,458 | 1.38 | 10 | 0.0 | WAIT | 38.2 | 0.94 | -1.8 | -1.7 |
| 450 | DLINKINDIA | D-Link (India) Limited | IT - Hardware | 1,437 | 1.46 | 12 | 0.0 |  | 13.0 | 0.92 | -1.6 | -2.1 |
| 451 | SERVOTECH | Servotech Renewable Power System L | Electrical Equipment | 1,429 | 2.23 | 12 | 4.2 | CHEAP_VS_OWN | 31.5 | 0.36 | -1.9 | -2.1 |
| 452 | DOLLAR | Dollar Industries Limited | Textiles & Apparels | 1,428 | 1.36 | 12 |  | CHEAP_VS_OWN | 12.7 | 0.55 | -1.6 | -1.6 |
| 453 | CAPACITE | Capacit'e Infraprojects Limited | Construction | 1,417 | 1.60 | 12 | 18.6 | WAIT CHEAP_VS_OWN | 7.8 | 0.53 | -1.6 | -1.4 |
| 454 | PANACHE | Panache Digilife Limited | IT - Services | 1,390 | 4.14 | 11 |  | CHEAP_VS_OWN | 50.0 | 0.67 | +5.4 | +2.6 |
| 455 | KOPRAN | Kopran Limited | Pharmaceuticals & Biotechnology | 1,381 | 1.38 | 11 | 0.0 |  | 35.1 | 1.24 | +0.4 | -0.3 |
| 456 | YUKEN | Yuken India Limited | Industrial Products | 1,376 | 1.41 | 11 |  |  | 78.6 | 1.33 |  |  |
| 457 | VIDHIING | Vidhi Specialty Food Ingredients L | Chemicals & Petrochemicals | 1,370 | 1.49 | 12 |  | CHEAP_VS_OWN | 22.7 | 0.59 | -2.2 | -1.9 |
| 458 | RUBYMILLS | The Ruby Mills Limited | Textiles & Apparels | 1,365 | 1.64 | 12 | 0.0 |  |  |  | +1.9 | +0.8 |
| 459 | JYOTISTRUC | Jyoti Structures Limited | Electrical Equipment | 1,293 | 2.01 | 12 |  | CIRP_OLD CHEAP_VS_OWN | 18.7 | 0.46 | -1.5 | -1.5 |
| 460 | ALLDIGI | Alldigi Tech Limited | Commercial Services & Supplies | 1,248 | 1.43 | 12 | 0.0 | CHEAP_VS_OWN | 13.2 | 0.69 | -1.5 | -1.6 |
| 461 | STEL | Stel Holdings Limited | Finance | 1,248 | 2.40 | 11 | 0.0 | LENDER | 38.2 | 0.92 | +2.1 | +0.2 |
| 462 | ICEMAKE | Ice Make Refrigeration Limited | Industrial Manufacturing | 1,217 | 2.37 | 10 | 8.2 |  | 84.9 | 1.93 | -1.5 | -1.6 |
| 463 | EXPLEOSOL | Expleo Solutions Limited | IT - Services | 1,206 | 1.39 | 12 | 0.0 | WAIT CHEAP_VS_OWN | 9.0 | 0.48 | -1.6 | -1.5 |
| 464 | UGROCAP | Ugro Capital Limited | Finance | 1,204 | 2.09 | 12 | 0.0 | LENDER WAIT CHEAP_VS_OWN | 8.9 | 0.58 |  |  |
| 465 | IZMO | IZMO Limited | IT - Services | 1,172 | 1.77 | 12 | 0.0 | WAIT | 21.8 | 1.41 | +0.6 | -0.4 |
| 466 | WEL | Wonder Electricals Limited | Consumer Durables | 1,167 | 1.84 | 12 |  | WAIT | 94.6 | 0.90 |  |  |
| 467 | IRISDOREME | Iris Clothings Limited | Textiles & Apparels | 1,118 | 1.91 | 12 |  | WAIT | 57.6 | 0.89 |  |  |
| 468 | MMP | MMP Industries Limited | Non - Ferrous Metals | 1,109 | 1.71 | 11 |  |  |  |  | +2.0 | +0.7 |
| 469 | EKC | Everest Kanto Cylinder Limited | Industrial Manufacturing | 1,097 | 1.31 | 12 | 0.0 | CHEAP_VS_OWN | 8.3 | 0.63 | -1.5 | -1.5 |
| 470 | SIGACHI | Sigachi Industries Limited | Pharmaceuticals & Biotechnology | 1,095 | 1.51 | 10 | 20.0 | WAIT | 43.4 | 2.43 |  |  |
| 471 | ATULAUTO | Atul Auto Limited | Agricultural, Commercial & Construction Vehicles | 1,079 | 1.93 | 12 |  | WAIT CHEAP_VS_OWN | 24.1 | 0.33 | -1.4 | -1.1 |
| 472 | IGARASHI | Igarashi Motors India Limited | Auto Components | 1,059 | 1.38 | 12 | 0.0 | CHEAP_VS_OWN | 58.0 | 0.61 | -1.7 | -1.7 |
| 473 | LINCOLN | Lincoln Pharmaceuticals Limited | Pharmaceuticals & Biotechnology | 1,042 | 1.34 | 12 |  | WAIT | 10.7 | 0.81 | -1.8 | -1.9 |
| 474 | AFSL | Abans Financial Services Limited | Finance | 1,029 | 15.46 | 11 | 0.0 | LENDER | 9.2 | 0.78 |  |  |
| 475 | NRAIL | N R Agarwal Industries Limited | Paper, Forest & Jute Products | 1,024 | 1.68 | 10 | 0.0 |  |  |  | +1.7 | +1.1 |
| 476 | ARROWGREEN | Arrow Greentech Limited | Industrial Products | 1,023 | 1.78 | 12 |  | CHEAP_VS_OWN | 14.0 | 0.72 | -0.2 | -0.9 |
| 477 | ASALCBR | Associated Alcohols & Breweries Lt | Beverages | 1,001 | 1.53 | 12 |  | WAIT CHEAP_VS_OWN | 12.5 | 0.69 |  |  |

## 7. Spot checks

Second source: screener.in public company pages (consolidated where filed), cached 06-Dec-2026 by the weekly solvency screen.
Sample: seeded random draw (seed 20261212, `tools/universe/step1_spotcheck.py`) of 5 shortlisted and 5 excluded companies
(size exclusions left out of the draw because they are mechanical). Ours: prices 11-Dec-2026; screener's market cap/P/E are from 06-Dec.

| Group | Symbol | Reason / flags | Ours: TTM rev Rs cr / profit q of 12 / rev x3y (CAGR) / mcap / P/E | Screener (source date): TTM sales / profit q of 12 / 3y sales CAGR / mcap / P/E | Verdict |
|---|---|---|---|---|---|
| shortlist | FSL | SHORTLIST  | 10577 / 12 / 1.73 (19.9%) / 20586 / 28.2 | cache 06-Dec-2026: 10577 / 12 (of 12, latest 2026-09-30) / 17.0% / 20663.0 / 24.2 | TTM rev diff +0%; profit q 12 vs 12; mcap diff -0% |
| shortlist | ASTRAMICRO | SHORTLIST  | 1188 / 12 / 1.48 (14.0%) / 16942 / 78.4 | cache 06-Dec-2026: 1188 / 12 (of 12, latest 2026-09-30) / 13.0% / 16402.0 / 75.9 | TTM rev diff +0%; profit q 12 vs 12; mcap diff +3% |
| shortlist | KAYNES | SHORTLIST WAIT;CHEAP_VS_OWN | 3945 / 12 / 2.46 (35.1%) / 18127 / 67.7 | cache 06-Dec-2026: 3946 / 12 (of 12, latest 2026-09-30) / 48.0% / 18466.0 / 69.4 | TTM rev diff -0%; profit q 12 vs 12; mcap diff -2% |
| shortlist | CUPID | SHORTLIST  | 556 / 12 / 3.67 (54.3%) / 62554 / 368.0 | cache 06-Dec-2026: 557 / 12 (of 12, latest 2026-09-30) / 260.0% / 59152.0 / 349.0 | TTM rev diff -0%; profit q 12 vs 12; mcap diff +6% |
| shortlist | STEL | SHORTLIST LENDER | 44 / 11 / 2.40 (33.9%) / 1248 / 38.2 | cache 06-Dec-2026: 44 / 7 (of 12, latest 2026-09-30) / 17.0% / 1250.0 / 38.3 | TTM rev diff +0%; profit q 11 vs 7; mcap diff -0% |
| excluded | TITAGARH | EX_QG_NODATA  |  /  /  (%) / 9741 /  | cache 06-Dec-2026: 3265 / 11 (of 12, latest 2026-09-30) / 5.0% / 9969.0 / 45.2 | mcap diff -2% |
| excluded | RAYMOND | EX_QG_REV WAIT | 2421 / 12 / 0.29 (-33.8%) / 8439 /  | cache 06-Dec-2026: 2421 / 12 (of 12, latest 2026-09-30) / -35.0% / 8665.0 / 163.0 | TTM rev diff +0%; profit q 12 vs 12; mcap diff -3% |
| excluded | WELCORP | EX_QG_REV  | 17570 / 12 / 1.20 (6.4%) / 58105 /  | cache 06-Dec-2026: 17570 / 12 (of 12, latest 2026-09-30) / 20.0% / 61595.0 / 26.0 | TTM rev diff +0%; profit q 12 vs 12; mcap diff -6% |
| excluded | JAYNECOIND | EX_PLEDGE50  | 8002 / 10 / 1.31 (9.3%) / 9282 /  | cache 06-Dec-2026: 8002 / 10 (of 12, latest 2026-09-30) / 1.0% / 9177.0 / - | TTM rev diff +0%; profit q 10 vs 10; mcap diff +1% |
| excluded | INOXINDIA | EX_QG_NODATA  |  /  /  (%) / 21267 /  | cache 06-Dec-2026: 1717 / 12 (of 12, latest 2026-09-30) / 18.0% / 21015.0 / 79.5 | mcap diff +1% |

**Result: no rule decision changed.**
- TTM revenue: 8 of 8 comparable rows agree within 1%. Profit quarters: 7 of 8 agree. STEL is the exception (ours 11 of 12,
  screener 7): screener rounds to whole Rs crore, so its tiny quarterly profits show as 0. Our NSE rupee figures are right.
- Market cap within -6% to +6%. The gaps come from the different price dates (06-Dec vs 11-Dec).
- Pledge: JAYNECOIND 99.87% of promoter holding (screener: "Promoters have pledged 99.9%"). INDOTECH 82.41% / 57.93% matches
  the detectors README hand check.
- 3-year growth is a looser check. Screener's "3 Years" sales CAGR uses fiscal years; ours uses TTM vs TTM 12 quarters earlier
  (prereg_v1). WELCORP is the clearest case: ours 1.20x (fails), screener 20%/yr, because its FY23 base year was weak and the
  Sep-2023 TTM base already included the FY24 jump. Both figures are correct; the rule follows the frozen prereg. RAYMOND's
  0.29x comes from the 2025 demerger (a corporate action, not a collapse). These are the limits of a mechanical revenue gate.
- Missing data: TITAGARH (holes in Dec-2022 and Mar-2023 consolidated that no re-filing fills) and INOXINDIA (listed Dec-2023)
  are NODATA. Screener shows TITAGARH at 5%/yr 3-year growth, so it would probably fail the revenue test anyway.
- Bug found and fixed before the final run: JSW Dulux's market cap came out 10x low, because the Sep-2026 share count predates
  a 10:1 split in Oct-2026. Share counts are now split-adjusted, with a tie-break against screener's market cap where the
  sources disagree (27 names).

## 8. Limits and data gaps

- **Universe gap: most mega-caps are missing.** The 1,547 list is the PEAD v2 universe: market cap touched Rs 400-60,000 cr in
  2021-26. Companies above Rs 60,000 cr the whole time (Reliance, HDFC Bank, L&T, Coal India...) were never in it. That suits
  multibagger hunting, but it is not "all of NSE". SME and post-2023 listings are also missing.
- **154 companies dropped for missing data (EX_QG_NODATA), not for failing the gate:**
  - 61 listed after Dec-2022, so they have fewer than 16 quarters. The rule cannot judge them yet.
  - 42 lenders. Banks have no usable XBRL revenue rows in this cache, and lenders need their own test anyway (L41, L69).
  - 51 whose holes no re-filing fills.

  `step1_repair.py` filled 335 of 610 missing quarter-basis rows across 282 companies, from later NSE
  re-filings or from FY minus 9M. 62 shortlisted companies rely on at least one repaired quarter (column `quarters_repaired`).
  A follow-up could take the NODATA names from screener's 13-quarter table plus annual figures, as a looser gate.
- **Governance coverage is thin.** The cloud copy of fein.sqlite holds only 3 days of detector alerts (03-05 Dec-2026), so
  EX_GOV_EVENT removed nobody. The H3 rating-not-cooperating and default checks need the Pi's longer alert history, or a stage-4
  read of each company. The IBBI list is name-matched and dated 22-Nov-2026.
- **Financials pass the gate too easily.** 47 shortlisted lenders/brokers/insurers are flagged LENDER. Use the lender rules,
  not this gate.
- **WAIT depends on the quintile definition.** It uses within-quarter quintiles across this universe, the backtest definition.
  The fixed backtest cut points agree for 415 of 434 shortlisted Q2 FY27 results. The live tracker only logs from Q3 FY27, so
  this is the first live use of the L19 rule as a screen.
- **CHEAP_VS_OWN reuses a cut point from dip events.** 0.73x is the India v3 bottom-tercile cut, taken from dip events, not
  from the general universe. That is why it fires on 141 of 477 names. Read it as a warning, not a ranking.
- **Single-source numbers.** Quality-gate numbers are NSE XBRL; the second-source check above covers 10 names only. Verify
  before any deep dive (two dated sources, CLAUDE.md).
- **Survivorship.** This is a current snapshot, so it only judges companies that are alive. The rules themselves were tested
  survivorship-free (L27, L28).
- **Data files:** `research_notes/Universe/data/nse_results/` (quarterly cache, fetched 21-Nov-2026),
  `data/nse_repair/` (holes re-read 12-Dec-2026), `data/prices_dec11/` (Yahoo 1-month refresh to 11-Dec-2026). The long
  price history stays in `~/fein-data/prices` (to 27-Nov-2026).
