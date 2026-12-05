## Valuation worksheet: Symphony Ltd (Bakeri family, promoter 73.43%; outsourced branded air coolers - India residential + commercial, Climate Technologies Australia, IMPCO Mexico, GSK China, Bonaire USA; room ACs, BLDC fans and air purifiers from Q3 FY27) (SYMPHONY) · as of 2026-12-04

*Worksheet v1.4 (2026-12-03; per-year EPS/cash path, capex step-change, basis-mismatch warning; 1.3 cash tax, reinvestment realism, exit-multiple bet; 1.2 non-operating growth; 1.1 bank mode). Money in INR cr; per-share figures in INR. Cost of equity 12.5% (market default 12-13%), terminal growth 4.0%, 10-year explicit period, ROIIC 25%, terminal ROIC 20%.*

### Snapshot (Normalised year (normal Indian summer; revenue 1,350 vs TTM Sep-2026 1,224), consolidated)
| Price | Market cap | Net debt (−=cash) | EV | P/E | EV/EBITDA | P/FCF | FCF yield | NOPAT margin |
|---|---|---|---|---|---|---|---|---|
| 523.95 | 3,598 | -320.0 | 3,278 | 22.3 | 15.7 | 30.0 | 3.3% | 10.5% (given) |

### (a) Reverse DCF: what today's price implies
| Question | Implied by price 523.95 |
|---|---|
| Revenue CAGR for 10 yrs, NOPAT margin flat at 10.5% | **21.2%** |
| Revenue CAGR for 10 yrs, margin moving to base-case 10.5% | **21.2%** |
| Year-1 growth, fading linearly to 4.0% by year 10 (margin to 10.5%) | **36.8%** |
| NOPAT margin needed by year 10 on the base-case growth path (7.0% → 6.0%) | **26.6%** |
| Gordon check: perpetual FCF growth implied by trailing FCF yield | 8.5% |
| Expected return (IRR) the price offers if the base case happens | **8.3%** (vs cost of equity 12.5%) |

*v1.4: the margin-needed, implied-ROIIC and IRR rows use the base case's per-year inputs (eps_path / excess cash / capex step); the three growth rows above them do not.*

Implied path (fade-to-terminal case). Reinvestment = growth ÷ ROIIC; P/E column = today's price ÷ that year's EPS:

| Year | Growth | Revenue | NOPAT margin | NOPAT | Reinvestment % NOPAT | FCF | EPS | Price ÷ EPS |
|---|---|---|---|---|---|---|---|---|
| 1 | 36.8% | 1,846 | 10.5% | 193.9 | 147% | -91.2 | 30.75 | 17.0 |
| 2 | 33.1% | 2,458 | 10.5% | 258.1 | 132% | -83.9 | 39.68 | 13.2 |
| 3 | 29.5% | 3,183 | 10.5% | 334.2 | 118% | -59.9 | 50.26 | 10.4 |
| 5 | 22.2% | 4,894 | 10.5% | 513.9 | 89% | 57.5 | 75.26 | 7.0 |
| 7 | 14.9% | 6,668 | 10.5% | 700.2 | 60% | 282.3 | 101.16 | 5.2 |
| 10 | 4.0% | 8,307 | 10.5% | 872.3 | 16% | 732.7 | 125.10 | 4.2 |

> **Feasibility flag:** on this path reinvestment exceeds 100% of NOPAT (peak 147%), so FCF is negative and growth would need outside capital at ROIIC 25%. Either ROIIC is higher than assumed or the implied path is not self-fundable.

Reading: the price needs revenue of ~8,307 INR cr by year 10 (6.2x today's) and terminal value is 81% of EV. Compare with what the business has shown (unit runway, reinvestment capacity, ROIIC), not with a consensus number.

### (b) Scenario DCF and 5-year outcome distribution
| Scenario | Prob | Growth yr1 → yr10 | NOPAT margin yr10 | ROIIC | DCF value/sh | vs price | EPS CAGR 5y | Exit P/E used | DCF-consistent P/E yr5 | 5-yr multiple (incl. distributions) |
|---|---|---|---|---|---|---|---|---|---|---|
| bear | 35% | 3.0% → 4.0% | 7.5% | 10% | 166.9 | -68% | -4.8% | 18.0 | 12.0 | 0.68x |
| base | 45% | 7.0% → 6.0% | 10.5% | 25% | 273.1 | -48% | 4.6% | 28.0 | 13.0 | 1.67x |
| bull | 17% | 11.0% → 7.0% | 13.0% | 40% | 390.1 | -26% | 11.3% | 38.0 | 14.1 | 3.05x |
| blow-up | 3% | — | — | — | 209.6 | -60% | — | — | — | 0.40x |

**Per-year inputs (v1.4, L53/L64/L68).** Years covered by `eps_path` use that EPS (NOPAT backed out with the model's own EPS↔NOPAT ratio); afterwards the margin moves from the path's last-year margin to the case's end margin. Excess cash and capex steps change FCF; in years 1-5 they count 1:1 per share in the 5-year multiple (paid out or held), never at the exit P/E.

*bear*: one-off cash in years 1-5 = 0.00 per share.

| Year | EPS | NOPAT margin | NOPAT (INR cr) | FCF before one-offs | Excess cash | Capex step | FCF |
|---|---|---|---|---|---|---|---|
| 1 (path) | 15.00 | 5.80% | 80.6 | 56.4 | 0.0 | 0 | 56.4 |
| 2 (path) | 16.00 | 6.13% | 87.8 | 60.5 | 0.0 | 0 | 60.5 |
| 3 | 16.75 | 6.30% | 93.2 | 63.2 | 0.0 | 0 | 63.2 |
| 4 | 17.54 | 6.47% | 98.9 | 66.0 | 0.0 | 0 | 66.0 |
| 5 | 18.40 | 6.64% | 105.1 | 68.9 | 0.0 | 0 | 68.9 |

*base*: one-off cash in years 1-5 = 0.00 per share.

| Year | EPS | NOPAT margin | NOPAT (INR cr) | FCF before one-offs | Excess cash | Capex step | FCF |
|---|---|---|---|---|---|---|---|
| 1 (path) | 21.00 | 8.57% | 123.8 | 89.1 | 0.0 | 0 | 89.1 |
| 2 (path) | 24.00 | 9.41% | 145.3 | 105.3 | 0.0 | 0 | 105.3 |
| 3 | 25.68 | 9.55% | 157.4 | 114.8 | 0.0 | 0 | 114.8 |
| 4 | 27.47 | 9.69% | 170.3 | 124.9 | 0.0 | 0 | 124.9 |
| 5 | 29.38 | 9.82% | 184.0 | 135.8 | 0.0 | 0 | 135.8 |

*bull*: one-off cash in years 1-5 = 0.00 per share.

| Year | EPS | NOPAT margin | NOPAT (INR cr) | FCF before one-offs | Excess cash | Capex step | FCF |
|---|---|---|---|---|---|---|---|
| 1 (path) | 25.00 | 10.18% | 152.5 | 110.6 | 0.0 | 0 | 110.6 |
| 2 (path) | 30.00 | 11.38% | 188.5 | 138.7 | 0.0 | 0 | 138.7 |
| 3 | 33.17 | 11.58% | 211.2 | 157.8 | 0.0 | 0 | 157.8 |
| 4 | 36.57 | 11.78% | 235.7 | 178.8 | 0.0 | 0 | 178.8 |
| 5 | 40.21 | 11.99% | 261.9 | 201.5 | 0.0 | 0 | 201.5 |

| Probability-weighted DCF value | vs price | Bear-case downside | P(DCF value < price) |
|---|---|---|---|
| 253.9 | -52% | -68% | 100% |

5-year price outcomes (each scenario's multiple ± lognormal dispersion σ=0.33, blow-up as a point mass):

| P(≥2x) | P(≥3x) | P(≥5x) | P(≤0.5x) | P(blow-up) | EV of 5-yr multiple | EV CAGR | Median multiple | Hurdle (12%/yr) |
|---|---|---|---|---|---|---|---|---|
| 28% | 10% | 1% | 9% | 3% | 1.52x | 8.7% | 1.37x | 1.76x |

> **Exit-multiple gap:** in bear, base, bull the exit P/E used is >1.25x the DCF-consistent P/E at year 5. Those 5-year multiples assume the market keeps paying more than this worksheet's own cost of equity justifies. Show the card both ways (set `exit_pe` to "dcf" to test).

**Exit-multiple bet (v1.3, L21).** The 5-year multiple is a bet on the P/E the market pays in year 5. Own median P/E: 63.8 (n=9).

| Scenario | Exit P/E used | DCF-consistent P/E yr5 | Own median P/E | Used ÷ DCF | Used ÷ own | 5-yr multiple at used | at DCF P/E | at own median |
|---|---|---|---|---|---|---|---|---|
| bear | 18.0 | 12.0 | 63.8 | 1.50x | 0.28x | 0.68x | 0.47x | 2.29x |
| base | 28.0 | 13.0 | 63.8 | 2.16x | 0.44x | 1.67x | 0.82x | 3.67x |
| bull | 38.0 | 14.1 | 63.8 | 2.70x | 0.60x | 3.05x | 1.21x | 5.03x |
| **EV (incl. blow-up)** | | | | | | **1.52x** | **0.75x** | **3.32x** |

Hurdle 1.76x. The card's gate uses the stated exit; the other two columns show how much of the answer is the multiple bet.

Base rates for these probabilities live in the decision card (stage 6), not here.

### (c) Twin engine: EPS growth needed × exit multiple
Starting P/E 22.3 on EPS 23.50. Cell = EPS CAGR needed over 5 years; (r) = share of the return that must come from re-rating (negative = de-rating eats part of EPS growth).

| Target | exit P/E 11.1 | exit P/E 16.7 | exit P/E 22.3 | exit P/E 63.8 |
|---|---|---|---|---|
| 2x | 32% (r -101%) | 22% (r -42%) | 15% (r 0%) | -7% (r 152%) |
| 3x | 43% (r -63%) | 32% (r -26%) | 25% (r 0%) | 1% (r 96%) |
| 5x | 59% (r -43%) | 46% (r -18%) | 38% (r 0%) | 12% (r 65%) |

Track record for comparison: EPS CAGR 3.3% Consolidated reported EPS FY17-FY26 (screener): 23.77, 27.52, 13.19, 25.94, 15.34, 17.20, 16.64, 21.48, 30.94, -20.54. FY17->FY25 (best year) CAGR 3.3%; 10-yr average adjusted for the FY25/FY26 exceptionals ~20.8. The 2009-18 ~540x run was ~58% re-rating (memdb case_study:symphony-2009-2018)..

Base rates to read this against: Indian winners got ~2/3 of their return from EPS and ~1/3 from re-rating over long runs; when more than half of a gain is multiple, it is fragile (`insight:india-mb-twin-engine-base-rate`). Starting P/E ≥35 had a median outcome of ~19x vs ~266x from ≤15 in our winner library, survivorship-biased (`insight:india-mb-starting-pe`).

### (d) Valuation temperature
| Basis | P/E | vs own median (n=9) | Own band | Percentile in own history | vs sector median | Sector band |
|---|---|---|---|---|---|---|
| trailing (price / base EPS) | 22.3 | 0.35x | COLD | 0% | n/a | no sector P/Es given |
| normalised EPS | 22.3 | 0.35x | COLD | 0% | n/a | no sector P/Es given |
| forward EPS | 25.9 | 0.41x | COLD | 0% | n/a | no sector P/Es given |
| core EPS (ex exceptional, ex other income) | 26.8 | 0.42x | COLD | 0% | n/a | no sector P/Es given |

Own P/E history: FY17 64.3, FY18 65.1, FY19 105.9, FY20 30.0, FY21 82.5, FY22 63.8, FY23 60.9, FY24 39.5, FY25 36.2 (median 63.8).
Market: Nifty 50 P/E 21.0 (2026-11-25 (research_notes/Macro/snapshot_2026-11.md)): around the long-run average.
Trailing P/E **22.3** vs core P/E **26.8** (core EPS 19.57, ex exceptional items and ex other income, after interest; (PAT 161.0 - (exceptional 0.0 + other income 35.0) x (1 - tax 24%)) / shares): core is +20% vs the trailing P/E.
Bands (P/E ÷ reference): <0.7 cold, 0.7–0.9 cool, 0.9–1.1 normal, 1.1–1.5 warm, 1.5–2 hot, ≥2 very hot. ≥2x own median preceded 4–6 flat years even with EPS growth (L12, `insight:flag-high-pe-context`).

### (e) Sensitivity (base case; value per share, and vs price)
Cost of equity (rows) × shift in base-case growth path (columns; year-10 growth shifts by half):

| CoE \ Δgrowth | -6 pp | -3 pp | +0 pp | +3 pp | +6 pp |
|---|---|---|---|---|---|
| 10.5% | 295 (-44%) | 317 (-39%) | 350 (-33%) | 389 (-26%) | 436 (-17%) |
| 11.5% | 264 (-50%) | 281 (-46%) | 306 (-42%) | 336 (-36%) | 372 (-29%) |
| 12.5% | 240 (-54%) | 253 (-52%) | 273 (-48%) | 297 (-43%) | 325 (-38%) |
| 13.5% | 221 (-58%) | 232 (-56%) | 247 (-53%) | 266 (-49%) | 288 (-45%) |
| 14.5% | 206 (-61%) | 214 (-59%) | 226 (-57%) | 241 (-54%) | 259 (-51%) |

Terminal growth (rows) × year-10 NOPAT margin (columns):

| TG \ margin | 8.5% | 9.5% | 10.5% | 11.5% | 12.5% |
|---|---|---|---|---|---|
| 3.0% | 237 (-55%) | 251 (-52%) | 266 (-49%) | 281 (-46%) | 296 (-43%) |
| 4.0% | 242 (-54%) | 258 (-51%) | 273 (-48%) | 289 (-45%) | 304 (-42%) |
| 5.0% | 249 (-52%) | 265 (-49%) | 282 (-46%) | 298 (-43%) | 314 (-40%) |

### Input notes
- Price Rs 523.95 = latest available close 04-Dec-2026: NSE bhavcopy sec_bhavdata_full_04122026.csv CLOSE_PRICE (DATE1 04-Dec-2026) = Yahoo v8 SYMPHONY.NS regularMarketPrice (15:29:57 IST); screener 'Current Price 524'. Mcap Rs 3,598 cr. 10-yr high Rs 2,147.55 (11-Jan-2018); 1-yr high 957.75 (10-Feb-2026), low 485.5 (26-Oct-2026); 1-yr vol 33.2%; 6-month median ADV Rs 3.38 cr [YH].
- Shares 6.86714 cr = 6,86,71,400 after the FY25 buyback (AR25; AR26). No ESOP dilution of note; founder gift of ~3.43 lakh existing shares to employees' families (07-Sep-2026) is not dilutive.
- net_debt -320 [EST] = average of Mar-2026 (investments 154 + 113 + cash 49 - borrowings 144 = ~172-178, AR26 p.100) and Sep-2026 (investments 159 + 293 + cash 30 - borrowings 23 = ~459, Q2 FY27 results) per L45 (seasonal working capital: inventory 312 at Mar vs 218 at Sep). Company states treasury Rs 468 cr at Sep-2026.
- non_operating_value 20 = Bodakdev land sale Rs 27 cr (board 30-Oct-2026; book 5.68, AR26 Note 42) less ~22% tax on the gain; not yet in the Sep-2026 cash.
- treasury_income_post_tax 26 = ~35 pre-tax (FY26 'corporate funds' segment income 33.36 on capital 268.30, AR26 segment note; TTM other income ~38) x 0.76 -> Rs 3.8/share, held flat.
- NORMALISED START: revenue 1,350 (a normal-summer year: FY24 1,156, FY25 1,576 hot summer, FY26 1,130 mild; H1 FY27 653 + H2 ~700) x OPM 15.5% (FY17-FY26 median ~16%, screener) = EBITDA 209; D&A 22 -> EBIT 187 -> NOPAT at 24% tax = 142 = 10.5% of revenue; less interest ~10 pre-tax, plus treasury -> PAT ~161 -> EPS 23.5 (P/E 22.3x). Ex treasury EPS 19.6. Sensitivity: 1 pp OPM = Rs 13.5 cr EBITDA = Rs 1.5/share.
- Three EPS views (L44): TTM reported -19.67 (n/m); TTM adjusted (ex exceptionals 207.51 and DTA write-down 44.32) ~17.2 -> 30.4x; core (ex other income ~38, after interest) ~13.1 -> 40x; normalised 23.5 -> 22.3x; consensus FY27 20.2 / FY28 27.1 (Yahoo, 4/6 analysts, 04-Dec-2026; basis unknown) -> 25.9x / 19.3x.
- eps_path: year 1 (to Dec-2027, mostly FY28 summer) 21 base / 15 bear / 25 bull; year 2 24 / 16 / 30. H1 FY27 EPS 9.33; Q3 FY27 adds a one-off land gain (~Rs 2.4/share after tax) that is excluded from the path. Base = a normal summer 2027, Australia near breakeven after the restructuring, new categories small. Bear = a third mild summer or new-category losses, Australia keeps needing money. Bull = hot summer + India double-digit growth + BISP margin to ~12%.
- No capex_step: management says zero capex for ACs and fans (Q2 FY27 call p.6); PPE purchases 18.95 (FY26) ~= D&A.
- Scenarios (written before outputs; tails started from the India class 21%/11%/15%): bear 35% = revenue growth 3%, NOPAT margin 7.5% (OPM ~11-12%, like FY23/FY26), ROIIC 10% (reinvestment into BISP/overseas earns little), exit 18x (a mature durables P/E; India durables mid-caps trade 25-45x but this is a weather franchise with flat decade EPS); base 45% = growth 7% -> 6%, margin 10.5%, ROIIC 25% (core ~48-93% pre-tax on segment capital, diluted by BISP), exit 28x; bull 17% = growth 11%, margin 13% (FY25-like OPM ~19%), ROIIC 40%, exit 38x (FY24-FY25 FY-end P/Es 39.5/36.2).
- ROIIC base 25% [EST]: air-cooling segment PBIT/capital employed 48% (FY26) and 93% (FY25) pre-tax (AR26 segment note) for the India-led core; group-level incremental returns FY17-FY26 are negative because of Australia (standalone CHPL investment impaired 50.15 + 298; consolidated goodwill 173.09 + PPE 35.47 in FY26; A$25m + A$7.6m sent in Mar/Jun-2026).
- Tax 24% normalised (FY25 effective ~26%; FY26 distorted by a DTA write-down 44.32 and non-deductible impairments).
- fcf 120 [EST] normalised = NOPAT 142 - working capital ~15 - capex ~= D&A; FY17-FY26 FCF 88/108/131/140/73/48/114/156/237/-96 (screener).
- base.exceptional_items_cr 0 and other_income_cr 35 because the base is the NORMALISED year (no exceptionals by construction; treasury ~35 pre-tax); the TTM exceptionals (207.51 + DTA 44.32) are shown in the three-EPS-views note, not in the base. Core P/E row = normalised ex treasury (EPS 19.6).
- payout_of_fcf 0.60: FY25 total payout Rs 178 cr = 84% of profit incl. buyback (Q4 FY25 call); FY27 interim Rs 2 + final Rs 5 for FY26 (stated policy 50%+ of PAT).
- Dispersion 0.33: 1-yr daily-return volatility 33.2% [YH].
- pe_history: FY-end close (Yahoo, last trading day of March) / reported consolidated EPS (screener); FY26 negative EPS omitted. Median FY17-FY25 63.8 - those multiples were paid for a franchise the market thought was compounding; FY24-FY25 36-40.
- Consensus (L47): Yahoo quoteSummary earningsTrend 04-Dec-2026: FY27 EPS 20.2 (4 analysts, 17.6-22.7), FY28 27.1 (6) - the year-2 base path (24) sits below FY28 consensus.

Sources: research_notes/Deep dives/SYMPHONY_live.md; NSE SYMPHONY annual report FY2025-26 (AR_29742, filed 11-Jul-2026) and FY2024-25 (AR_26806, filed 09-Jul-2025); NSE/BSE 517385 Q2 FY27 results + media release (29-Oct-2026); FY26 media release (15-May-2026); earnings-call transcripts May-2022..Nov-2026; NSE filings 27-Mar-2026 (CHPL infusion), 15-May-2026 (board), 04-Jun-2026 (BUSA/IPR transfer), 30-Oct-2026 (land sale); https://www.screener.in/company/SYMPHONY/consolidated/ (04-Dec-2026); NSE bhavcopy 04-Dec-2026; Yahoo v8 chart SYMPHONY.NS and ^CRSLDX (04-Dec-2026)

