## Valuation worksheet: Black Box Ltd (Essar group, promoter Essar Telecom Ltd 69.95%; ex-AGC Networks, owner since Jan-2019 of the US Black Box Corporation; global network/data-centre infrastructure integrator, ~66% of revenue from North America) (BBOX) · as of 2026-12-07

*Worksheet v1.4.1 (2026-12-05; non-positive 5-yr multiple = 0x point mass, L73; 1.4 per-year EPS/cash path, capex step-change, basis-mismatch warning; 1.3 cash tax, reinvestment realism, exit-multiple bet; 1.2 non-operating growth; 1.1 bank mode). Money in INR cr; per-share figures in INR. Cost of equity 12.5% (market default 12-13%), terminal growth 5.0%, 10-year explicit period, ROIIC 15%, terminal ROIC 15%.*

### Snapshot (Normalised FY27E (revenue 7,700 vs TTM Sep-2026 7,005; H1 FY27 3,654.80 incl. ~177 from 2S Brazil from May-2026), consolidated, reported-basis EBITDA 9.3%, tax 10% (NOL carry-forwards))
| Price | Market cap | Net debt (−=cash) | EV | P/E | EV/EBITDA | P/FCF | FCF yield | NOPAT margin |
|---|---|---|---|---|---|---|---|---|
| 1,047 | 18,588 | 560.0 | 19,148 | 76.5 | 26.7 | 185.9 | 0.5% | 5.5% (given) |

### (a) Reverse DCF: what today's price implies
| Question | Implied by price 1,047 |
|---|---|
| Revenue CAGR for 10 yrs, NOPAT margin flat at 5.5% | none in tested range -30% to 80% (the price is outside what this path can produce) |
| Revenue CAGR for 10 yrs, margin moving to base-case 6.0% | none in tested range -30% to 80% (the price is outside what this path can produce) |
| Year-1 growth, fading linearly to 5.0% by year 10 (margin to 6.0%) | none in tested range -30% to 120% (the price is outside what this path can produce) |
| NOPAT margin needed by year 10 on the base-case growth path (18.0% → 8.0%) | **22.3%** |
| Gordon check: perpetual FCF growth implied by trailing FCF yield | 11.9% |
| Expected return (IRR) the price offers if the base case happens | **7.8%** (vs cost of equity 12.5%) |

*v1.4: the margin-needed, implied-ROIIC and IRR rows use the base case's per-year inputs (eps_path / excess cash / capex step); the three growth rows above them do not.*

### (b) Scenario DCF and 5-year outcome distribution
| Scenario | Prob | Growth yr1 → yr10 | NOPAT margin yr10 | ROIIC | DCF value/sh | vs price | EPS CAGR 5y | Exit P/E used | DCF-consistent P/E yr5 | 5-yr multiple (incl. distributions) |
|---|---|---|---|---|---|---|---|---|---|---|
| bear | 35% | 6.0% → 5.0% | 4.5% | 10% | 127.0 | -88% | 1.4% | 18.0 | 13.1 | 0.31x |
| base | 45% | 18.0% → 8.0% | 6.0% | 15% | 259.7 | -75% | 19.0% | 30.0 | 12.6 | 1.13x |
| bull | 15% | 28.0% → 10.0% | 7.0% | 25% | 587.8 | -44% | 30.1% | 40.0 | 17.5 | 2.36x |
| blow-up | 5% | — | — | — | 209.3 | -80% | — | — | — | 0.20x |

**Per-year inputs (v1.4, L53/L64/L68).** Years covered by `eps_path` use that EPS (NOPAT backed out with the model's own EPS↔NOPAT ratio); afterwards the margin moves from the path's last-year margin to the case's end margin. Excess cash and capex steps change FCF; in years 1-5 they count 1:1 per share in the 5-year multiple (paid out or held), never at the exit P/E.

*bear*: one-off cash in years 1-5 = 0.00 per share.

| Year | EPS | NOPAT margin | NOPAT (INR cr) | FCF before one-offs | Excess cash | Capex step | FCF |
|---|---|---|---|---|---|---|---|
| 1 (path) | 16.00 | 5.00% | 408.2 | 163.3 | 0.0 | 0 | 163.3 |
| 2 (path) | 15.00 | 4.43% | 382.7 | 157.3 | 0.0 | 0 | 157.3 |
| 3 | 15.90 | 4.44% | 405.6 | 171.3 | 0.0 | 0 | 171.3 |
| 4 | 16.83 | 4.45% | 429.5 | 186.1 | 0.0 | 0 | 186.1 |
| 5 | 17.81 | 4.45% | 454.3 | 201.9 | 0.0 | 0 | 201.9 |

*base*: one-off cash in years 1-5 = 0.00 per share.

| Year | EPS | NOPAT margin | NOPAT (INR cr) | FCF before one-offs | Excess cash | Capex step | FCF |
|---|---|---|---|---|---|---|---|
| 1 (path) | 23.00 | 6.46% | 586.8 | -117.4 | 0.0 | 0 | -117.4 |
| 2 (path) | 27.00 | 6.49% | 688.8 | -86.7 | 0.0 | 0 | -86.7 |
| 3 | 30.97 | 6.43% | 790.0 | -41.0 | 0.0 | 0 | -41.0 |
| 4 | 35.17 | 6.36% | 897.4 | 19.9 | 0.0 | 0 | 19.9 |
| 5 | 39.56 | 6.30% | 1,009 | 97.2 | 0.0 | 0 | 97.2 |

*bull*: one-off cash in years 1-5 = 0.00 per share.

| Year | EPS | NOPAT margin | NOPAT (INR cr) | FCF before one-offs | Excess cash | Capex step | FCF |
|---|---|---|---|---|---|---|---|
| 1 (path) | 27.00 | 6.99% | 688.8 | -82.7 | 0.0 | 0 | -82.7 |
| 2 (path) | 34.00 | 6.98% | 867.4 | -34.7 | 0.0 | 0 | -34.7 |
| 3 | 42.17 | 6.99% | 1,076 | 43.0 | 0.0 | 0 | 43.0 |
| 4 | 51.46 | 6.99% | 1,313 | 157.6 | 0.0 | 0 | 157.6 |
| 5 | 61.77 | 6.99% | 1,576 | 315.2 | 0.0 | 0 | 315.2 |

| Probability-weighted DCF value | vs price | Bear-case downside | P(DCF value < price) |
|---|---|---|---|
| 260.0 | -75% | -88% | 100% |

5-year price outcomes (each scenario's multiple ± lognormal dispersion σ=0.45, blow-up as a point mass):

| P(≥2x) | P(≥3x) | P(≥5x) | P(≤0.5x) | P(blow-up) | EV of 5-yr multiple | EV CAGR | Median multiple | Hurdle (12%/yr) |
|---|---|---|---|---|---|---|---|---|
| 14% | 5% | 1% | 36% | 5% | 0.99x | -0.3% | 0.82x | 1.76x |

> **Exit-multiple gap:** in bear, base, bull the exit P/E used is >1.25x the DCF-consistent P/E at year 5. Those 5-year multiples assume the market keeps paying more than this worksheet's own cost of equity justifies. Show the card both ways (set `exit_pe` to "dcf" to test).

**Exit-multiple bet (v1.3, L21).** The 5-year multiple is a bet on the P/E the market pays in year 5. Own median P/E: 35.2 (n=6).

| Scenario | Exit P/E used | DCF-consistent P/E yr5 | Own median P/E | Used ÷ DCF | Used ÷ own | 5-yr multiple at used | at DCF P/E | at own median |
|---|---|---|---|---|---|---|---|---|
| bear | 18.0 | 13.1 | 35.2 | 1.37x | 0.51x | 0.31x | 0.23x | 0.61x |
| base | 30.0 | 12.6 | 35.2 | 2.38x | 0.85x | 1.13x | 0.48x | 1.33x |
| bull | 40.0 | 17.5 | 35.2 | 2.28x | 1.13x | 2.36x | 1.04x | 2.08x |
| **EV (incl. blow-up)** | | | | | | **0.99x** | **0.46x** | **1.14x** |

Hurdle 1.76x. The card's gate uses the stated exit; the other two columns show how much of the answer is the multiple bet.

Base rates for these probabilities live in the decision card (stage 6), not here.

### (c) Twin engine: EPS growth needed × exit multiple
Starting P/E 63.1 on EPS 16.60. Cell = EPS CAGR needed over 5 years; (r) = share of the return that must come from re-rating (negative = de-rating eats part of EPS growth).

| Target | exit P/E 31.5 | exit P/E 35.2 | exit P/E 47.3 | exit P/E 63.1 |
|---|---|---|---|---|
| 2x | 32% (r -100%) | 29% (r -84%) | 22% (r -41%) | 15% (r 0%) |
| 3x | 43% (r -63%) | 40% (r -53%) | 32% (r -26%) | 25% (r 0%) |
| 5x | 59% (r -43%) | 55% (r -36%) | 46% (r -18%) | 38% (r 0%) |

Track record for comparison: EPS CAGR 20.0% Consolidated reported EPS (screener): FY21 4.80, FY22 4.43, FY23 1.41, FY24 8.19, FY25 12.09, FY26 12.25 (AR26 basic 12.78 after exceptional; 16.47 before). FY21->FY26 ~21%/yr. Pre-FY20 history is AGC Networks before the Black Box Corporation acquisition (Jan-2019) - not comparable (L53). Price Rs 93 (31-Mar-2023) -> Rs 1,046.65: ~11x in 3.7 years, about 8.7x from EPS (1.41 -> 12.25) and the rest from re-rating; Rs 447 (30-Mar-2026) -> 1,046.65 in 8 months on EPS +12% TTM..

Base rates to read this against: Indian winners got ~2/3 of their return from EPS and ~1/3 from re-rating over long runs; when more than half of a gain is multiple, it is fragile (`insight:india-mb-twin-engine-base-rate`). Starting P/E ≥35 had a median outcome of ~19x vs ~266x from ≤15 in our winner library, survivorship-biased (`insight:india-mb-starting-pe`).

### (d) Valuation temperature
| Basis | P/E | vs own median (n=6) | Own band | Percentile in own history | vs sector median | Sector band |
|---|---|---|---|---|---|---|
| trailing (given) | 76.5 | 2.17x | VERY HOT | 100% | n/a | no sector P/Es given |
| normalised EPS | 63.1 | 1.79x | HOT | 83% | n/a | no sector P/Es given |
| core EPS (ex exceptional, ex other income) | 64.2 | 1.82x | HOT | 83% | n/a | no sector P/Es given |

Own P/E history: FY21 53.8, FY22 34.0, FY23 66.2, FY24 27.5, FY25 29.8, FY26 36.5 (median 35.2).
Market: Nifty 500 P/E 22.6 (2026-12-07 (NSE ind_close_all_07122026.csv)): expensive: from 22-25x, 3-5 yr returns were poor (MoneyWorks4Me).
Trailing P/E **76.5** vs core P/E **64.2** (core EPS 16.29, ex exceptional items and ex other income, after interest; (PAT 295.0 - (exceptional 0.0 + other income 7.0) x (1 - tax 19%)) / shares): core is -16% vs the trailing P/E.
Bands (P/E ÷ reference): <0.7 cold, 0.7–0.9 cool, 0.9–1.1 normal, 1.1–1.5 warm, 1.5–2 hot, ≥2 very hot. ≥2x own median preceded 4–6 flat years even with EPS growth (L12, `insight:flag-high-pe-context`).

### (e) Sensitivity (base case; value per share, and vs price)
Cost of equity (rows) × shift in base-case growth path (columns; year-10 growth shifts by half):

| CoE \ Δgrowth | -6 pp | -3 pp | +0 pp | +3 pp | +6 pp |
|---|---|---|---|---|---|
| 10.5% | 359 (-66%) | 389 (-63%) | 427 (-59%) | 472 (-55%) | 526 (-50%) |
| 11.5% | 290 (-72%) | 308 (-71%) | 329 (-69%) | 356 (-66%) | 388 (-63%) |
| 12.5% | 240 (-77%) | 249 (-76%) | 260 (-75%) | 274 (-74%) | 291 (-72%) |
| 13.5% | 203 (-81%) | 204 (-80%) | 208 (-80%) | 213 (-80%) | 219 (-79%) |
| 14.5% | 173 (-83%) | 170 (-84%) | 168 (-84%) | 166 (-84%) | 165 (-84%) |

Terminal growth (rows) × year-10 NOPAT margin (columns):

| TG \ margin | 4.0% | 5.0% | 6.0% | 7.0% | 8.0% |
|---|---|---|---|---|---|
| 4.0% | 156 (-85%) | 203 (-81%) | 250 (-76%) | 297 (-72%) | 343 (-67%) |
| 5.0% | 163 (-84%) | 211 (-80%) | 260 (-75%) | 308 (-71%) | 356 (-66%) |
| 6.0% | 171 (-84%) | 222 (-79%) | 272 (-74%) | 322 (-69%) | 373 (-64%) |

### Input notes
- Price Rs 1,046.65 = latest available close 07-Dec-2026: NSE bhavcopy sec_bhavdata_full_07122026.csv CLOSE_PRICE (DATE1 07-Dec-2026, selection log) = Yahoo v8 BBOX.NS regularMarketPrice 1046.65 = screener 'Current Price 1,047'. The close jumped +15.0% from 909.95 (04-Dec) with no NSE announcement after 23-Nov-2026. 1-yr high 1,078.20 (04-Jun-2026 close), low 447.15 (30-Mar-2026) [YH]; 1-yr vol 47.3%; 6-month median ADV ~Rs 42.9 cr [YH].
- Shares 17.7599 cr = 177,599,205 at 30-Sep-2026 (Q2 FY27 results note 7) -> mcap Rs 18,588 cr (screener 18,588). 2024 warrants fully converted (92,65,215 at Rs 417, Rs 386.36 cr; promoter Essar Telecom Rs 200 cr). EGM 19-Jun-2026 approved a fresh fund-raise of up to Rs 2,500 cr (~13% of mcap) - not modelled as dilution.
- net_debt 560 [EST] = average on-balance-sheet borrowings less cash of Mar-2026 (826.95 - 539.98 = 287) and Sep-2026 (1,211.05 - 609.65 = 601) ~444, plus ~115 of deferred/earn-out consideration for 2S Brazil (Rs 427.34 cr total, Rs 315.46 cr paid in H1 FY27). Lease liabilities (340) left out (rent is inside EBITDA via Ind AS 116 split: ROU depreciation and lease interest). OFF-balance-sheet: US/UK non-recourse receivables securitisation (AR26 note 50.6), outstanding amount not disclosed; its charges sit in 'other borrowing costs' 77.78 cr - treated as an operating financing cost inside the EPS path, not as debt.
- NORMALISED START (FY27E): revenue 7,700 [EST] (guidance +23-27% on FY26 6,321.85 = 7,776-8,029; H1 3,654.80; 2S Brazil adds ~Rs 350 cr for 11 months; rupee at ~95.5/US$ vs ~88 a year ago adds ~6-8 pp to INR growth for a business ~66% North America) x EBITDA 9.3% (company guidance 9.3-9.4%; H1 9.2%) = 716; D&A 145 (H1 70.49); EBIT 571; recurring 'exceptional' severance + lease foreclosure ~45 (FY25 65.69, FY26 62.85, H1 FY27 31.41) treated as operating -> 526; NOPAT at a normal 19% tax = 426 = 5.5% of revenue. EPS: 571 + other income 7 - finance costs ~205 (H1 97.67; incl. securitisation charges and lease interest) - severance 45 = PBT ~328; tax 10% -> PAT ~295 -> EPS 16.6 (P/E 63x). At a 19% tax EPS would be ~15.0 (70x). Company FY27 PAT guidance +38-50% = Rs 300-326 cr (EPS 16.9-18.4).
- Three EPS views (L44): TTM reported 13.69 (PAT 243.04 = FY26 217.52 - H1 FY26 103.08 + H1 FY27 128.60; 76.5x); TTM before 'exceptional' items 17.5 (PAT + exceptional 67.52, no tax effect per the company's own EPS note; 59.9x) - but the severance line recurs every year (FY23-FY27) so it is not excluded here; TTM core at a normal 19% tax ex FX gain 5.1 = ~12.3 (85x); normalised FY27E 16.6 (63x). Consensus: Yahoo quoteSummary returned an error on 07-Dec-2026 (tools/valuation/consensus.py, also for PGIL.NS) - no analyst count or forward EPS available today (open item).
- Tax: FY26 effective 9.0% (21.62 on PBT 239.14), FY25 3.3% (7.08 on 211.86), H1 FY27 9.7%, Q2 FY27 0.7% (0.60 on 81.28) - because previously written-down US deferred tax assets are being used ('reversal of previous write-down of deferred tax asset' 72.47 in FY26, 59.00 in FY25; AR26 note 33). Unrecognised losses/temporary differences left: 104.01 (FY25 146.74). CFO: ~10% for the next ~two years, then 18-20% (TR Jun-2026 p.42); 15-20% long term (TR Nov-2025 p.10). Worksheet uses 19% for NOPAT.
- eps_path: year 1 (to Dec-2027, mostly FY28) base 23 / bear 16 / bull 27; year 2 (FY29) 27 / 15 / 34. Base FY28 = revenue ~9,100 (+18%), EBITDA 9.8%, D&A 165, finance 215, severance 35, tax 12% -> PAT ~425; FY29 = revenue ~10,500, EBITDA 10%, tax 19% -> ~495. Bear = hyperscaler orders slip (as in FY26, when revenue guidance was cut from 6,750-7,000 to 6,325-6,375), EBITDA ~8.5%, tax rising. Bull = backlog converts on time, EBITDA 10.5-11%, management's US$2bn-by-FY30 path partly met.
- Scenarios (written before outputs; tails started from the India class 21%/11%/15%): bear 35% = growth 6% -> 5%, NOPAT margin 4.5% (EBITDA ~8%), ROIIC 10%, exit 18x (below the Nifty 500 22.6x: a 5-6%-growth integrator); base 45% = growth 18% -> 8%, margin 6.0% (EBITDA ~10%), ROIIC 15%, exit 30x (below own FY21-FY26 FY-end median ~35x); bull 15% = growth 28% -> 10%, margin 7.0% (EBITDA ~11.5%), ROIIC 25%, exit 40x.
- ROIIC base 15% [EST]: screener ROCE 30-31% FY24-FY25, 22% FY26 (asset-light; working capital was negative until FY24: wc days -29 FY22 -> +54 FY26); company 'cumulative ROCE FY23-26 34%' (Capital Market Day Jun-2026). Incremental FY24 -> FY26: EBIT (OP - D&A, before exceptional) 312 -> 441 (+129 pre-tax, ~+105 at 19%) on capital employed up ~Rs 1,000-1,100 cr (equity 481 -> 1,287 incl. Rs 386 cr warrants; net debt up ~200) -> ~10% [EST]. The 2S Brazil purchase (Rs 427 cr for ~US$53m CY24 revenue; goodwill 568) adds capital before profit.
- fcf 100 [EST] normalised = CFO ~300 - capex ~80 - lease payments ~105 (FY26: CFO 83.95, capex 69.06, lease payments 77.28; FY25 CFO -87.61; H1 FY27 CFO 115.27 helped by trade payables/contract liabilities). FY22-FY26 CFO sum (screener) 95+13+129-88+84 = 233 vs PAT sum 73+24+138+205+218 = 658 (35%).
- payout_of_fcf 0.15: dividend Re 1/share (Rs 17.6 cr paid Sep-2026; ~8% of PAT).
- Dispersion 0.45: 1-yr daily-return volatility 47.3% [YH] in a year when the price went 447 -> 1,078 -> 805 -> 1,047.
- pe_history: FY-end close (Yahoo daily, last trading day of March, split-adjusted for the 5:1 split of May-2022) / consolidated EPS (screener, reported). FY21-FY26 only: earlier years are AGC Networks before/around the Black Box Corporation acquisition (L53). Median FY21-FY26 ~35x; today 76.5x TTM reported.
- Consensus (L47): not available today (Yahoo quoteSummary error from the repo's consensus.py, 07-Dec-2026). Not worked around.

Sources: research_notes/Deep dives/BBOX_live.md; NSE BBOX annual report FY2025-26 (AR_30571, filed 24-Aug-2026) and FY2024-25 (AR_27658, filed 25-Aug-2025); NSE/BSE 500463 Q2 FY27 results with balance sheet and cash flow, press release and investor presentation (13-Nov-2026); FY26 results/press release (26-May-2026); Capital Market Day deck (01-Jun-2026); earnings-call transcripts Aug-2022..Nov-2026 (18 files); https://www.screener.in/company/BBOX/consolidated/ (07-Dec-2026); NSE bhavcopy 07-Dec-2026; NSE ind_close_all_07122026.csv; Yahoo v8 chart BBOX.NS (10y daily) and ^CRSLDX

