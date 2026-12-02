## Valuation worksheet: Kirby Corporation (US-KEX) · as of 2026-11-20

*Worksheet v<VERSION>. Money in USD M; per-share figures in USD. Cost of equity 9.5% (market default 9-10%), terminal growth 3.0%, 10-year explicit period, ROIIC 20%, terminal ROIC 15%.*

### Snapshot (FY2025 (to 31-Dec-2025))
| Price | Market cap | Net debt (−=cash) | EV | P/E | EV/EBITDA | P/FCF | FCF yield | NOPAT margin |
|---|---|---|---|---|---|---|---|---|
| 122.89 | 6,390 | 1,034 | 7,424 | 19.4 | 9.5 | 15.8 | 6.3% | 11.1% (base.ebit x (1 - tax) / revenue) |

### (a) Reverse DCF: what today's price implies
| Question | Implied by price 122.89 |
|---|---|
| Revenue CAGR for 10 yrs, NOPAT margin flat at 11.1% | **11.4%** |
| Revenue CAGR for 10 yrs, margin moving to base-case 11.0% | **11.6%** |
| Year-1 growth, fading linearly to 3.0% by year 10 (margin to 11.0%) | **19.2%** |
| NOPAT margin needed by year 10 on the base-case growth path (5.0% → 3.0%) | **17.4%** |
| Gordon check: perpetual FCF growth implied by trailing FCF yield | 3.8% |
| Expected return (IRR) the price offers if the base case happens | **7.5%** (vs cost of equity 9.5%) |

Implied path (fade-to-terminal case). Reinvestment = growth ÷ ROIIC; P/E column = today's price ÷ that year's EPS:

| Year | Growth | Revenue | NOPAT margin | NOPAT | Reinvestment % NOPAT | FCF | EPS | Price ÷ EPS |
|---|---|---|---|---|---|---|---|---|
| 1 | 19.2% | 4,011 | 11.1% | 445.6 | 96% | 17.5 | 7.54 | 16.3 |
| 2 | 17.4% | 4,709 | 11.1% | 522.6 | 87% | 67.6 | 8.84 | 13.9 |
| 3 | 15.6% | 5,444 | 11.1% | 603.6 | 78% | 132.4 | 10.21 | 12.0 |
| 5 | 12.0% | 6,940 | 11.1% | 767.7 | 60% | 306.7 | 12.99 | 9.5 |
| 7 | 8.4% | 8,291 | 11.0% | 915.1 | 42% | 530.5 | 15.48 | 7.9 |
| 10 | 3.0% | 9,541 | 11.0% | 1,050 | 15% | 892.1 | 17.75 | 6.9 |

Reading: the price needs revenue of ~9,541 USD M by year 10 (2.8x today's) and terminal value is 72% of EV. Compare with what the business has shown (unit runway, reinvestment capacity, ROIIC), not with a consensus number.

### (b) Scenario DCF and 5-year outcome distribution
| Scenario | Prob | Growth yr1 → yr10 | NOPAT margin yr10 | ROIIC | DCF value/sh | vs price | EPS CAGR 5y | Exit P/E used | DCF-consistent P/E yr5 | 5-yr multiple (incl. distributions) |
|---|---|---|---|---|---|---|---|---|---|---|
| bear | 30% | 1.0% → 2.0% | 8.5% | 12% | 50.3 | -59% | -1.3% | 13.0 | 10.2 | 0.82x |
| base | 50% | 5.0% → 3.0% | 11.0% | 20% | 78.1 | -36% | 4.4% | 16.0 | 13.2 | 1.22x |
| bull | 18% | 8.0% → 4.0% | 13.0% | 25% | 108.7 | -12% | 8.9% | 19.0 | 15.6 | 1.70x |
| blow-up | 2% | — | — | — | 36.9 | -70% | — | — | — | 0.30x |

| Probability-weighted DCF value | vs price | Bear-case downside | P(DCF value < price) |
|---|---|---|---|
| 74.5 | -39% | -59% | 100% |

5-year price outcomes (each scenario's multiple ± lognormal dispersion σ=0.30, blow-up as a point mass):

| P(≥2x) | P(≥3x) | P(≥5x) | P(≤0.5x) | P(blow-up) | EV of 5-yr multiple | EV CAGR | Median multiple | Hurdle (8%/yr) |
|---|---|---|---|---|---|---|---|---|
| 8% | 1% | 0% | 4% | 2% | 1.17x | 3.1% | 1.14x | 1.47x |

> **Exit-multiple gap:** in bear the exit P/E used is >1.25x the DCF-consistent P/E at year 5. Those 5-year multiples assume the market keeps paying more than this worksheet's own cost of equity justifies. Show the card both ways (set `exit_pe` to "dcf" to test).

**Exit-multiple bet (v1.3, L21).** The 5-year multiple is a bet on the P/E the market pays in year 5. Own median P/E: 21.5 (n=9).

| Scenario | Exit P/E used | DCF-consistent P/E yr5 | Own median P/E | Used ÷ DCF | Used ÷ own | 5-yr multiple at used | at DCF P/E | at own median |
|---|---|---|---|---|---|---|---|---|
| bear | 13.0 | 10.2 | 21.5 | 1.27x | 0.60x | 0.82x | 0.68x | 1.23x |
| base | 16.0 | 13.2 | 21.5 | 1.21x | 0.74x | 1.22x | 1.04x | 1.57x |
| bull | 19.0 | 15.6 | 21.5 | 1.22x | 0.88x | 1.70x | 1.43x | 1.90x |
| **EV (incl. blow-up)** | | | | | | **1.17x** | **0.99x** | **1.50x** |

Hurdle 1.47x. The card's gate uses the stated exit; the other two columns show how much of the answer is the multiple bet.

Base rates for these probabilities live in the decision card (stage 6), not here.

### (c) Twin engine: EPS growth needed × exit multiple
Starting P/E 19.4 on EPS 6.33. Cell = EPS CAGR needed over 5 years; (r) = share of the return that must come from re-rating (negative = de-rating eats part of EPS growth).

| Target | exit P/E 9.7 | exit P/E 14.6 | exit P/E 19.4 | exit P/E 19.7 | exit P/E 21.5 |
|---|---|---|---|---|---|
| 2x | 32% (r -100%) | 22% (r -41%) | 15% (r -0%) | 15% (r 2%) | 13% (r 15%) |
| 3x | 43% (r -63%) | 32% (r -26%) | 25% (r -0%) | 24% (r 1%) | 22% (r 9%) |
| 5x | 59% (r -43%) | 46% (r -18%) | 38% (r -0%) | 38% (r 1%) | 35% (r 6%) |

Track record for comparison: EPS CAGR 4.4% diluted EPS 4.11 (2015) -> 6.33 (2025), 10 years [XBRL]; trough-to-peak 2.37 (2019) -> 6.33 is 17.8%/yr, which is cycle, not trend.

Base rates to read this against: Indian winners got ~2/3 of their return from EPS and ~1/3 from re-rating over long runs; when more than half of a gain is multiple, it is fragile (`insight:india-mb-twin-engine-base-rate`). Starting P/E ≥35 had a median outcome of ~19x vs ~266x from ≤15 in our winner library, survivorship-biased (`insight:india-mb-starting-pe`).

### (d) Valuation temperature
| Basis | P/E | vs own median (n=9) | Own band | Percentile in own history | vs sector median | Sector band |
|---|---|---|---|---|---|---|
| trailing (price / base EPS) | 19.4 | 0.90x | NORMAL | 33% | 0.99x | NORMAL |
| forward EPS | 17.0 | 0.79x | COOL | 22% | 0.86x | COOL |

Own P/E history: FY2015 12.8, FY2016 25.4, FY2017 11.9, FY2018 51.4, FY2019 37.8, FY2022 31.7, FY2023 21.1, FY2024 21.5, FY2025 17.4 (median 21.5).
Sector P/Es: Matson (Jones Act liner) 14.5, Cummins (engine OEM) 19.7, Generac (FY25 EPS depressed, not comparable) 71.8 (median 19.7).
Bands (P/E ÷ reference): <0.7 cold, 0.7–0.9 cool, 0.9–1.1 normal, 1.1–1.5 warm, 1.5–2 hot, ≥2 very hot. ≥2x own median preceded 4–6 flat years even with EPS growth (L12, `insight:flag-high-pe-context`).

### (e) Sensitivity (base case; value per share, and vs price)
Cost of equity (rows) × shift in base-case growth path (columns; year-10 growth shifts by half):

| CoE \ Δgrowth | -6 pp | -3 pp | +0 pp | +3 pp | +6 pp |
|---|---|---|---|---|---|
| 7.5% | 98 (-21%) | 109 (-11%) | 122 (-0%) | 143 (17%) | 168 (37%) |
| 8.5% | 78 (-37%) | 87 (-30%) | 96 (-22%) | 112 (-9%) | 129 (5%) |
| 9.5% | 64 (-48%) | 71 (-42%) | 78 (-36%) | 90 (-27%) | 103 (-16%) |
| 10.5% | 54 (-56%) | 59 (-52%) | 65 (-47%) | 74 (-40%) | 84 (-32%) |
| 11.5% | 46 (-63%) | 50 (-59%) | 55 (-55%) | 62 (-50%) | 69 (-44%) |

Terminal growth (rows) × year-10 NOPAT margin (columns):

| TG \ margin | 9.0% | 10.0% | 11.0% | 12.0% | 13.0% |
|---|---|---|---|---|---|
| 2.0% | 61 (-50%) | 68 (-45%) | 74 (-40%) | 81 (-34%) | 88 (-29%) |
| 3.0% | 64 (-48%) | 71 (-42%) | 78 (-36%) | 85 (-31%) | 92 (-25%) |
| 4.0% | 68 (-44%) | 76 (-38%) | 83 (-32%) | 91 (-26%) | 98 (-20%) |

### Input notes
- SENSITIVITY FILE written AFTER the main worksheet output (not used by the card): same scenarios, but ROIIC 12/20/25% to test the claim that inland growth is mostly pricing on an existing fleet (little capital), so the main file's 10% ROIIC over-charges reinvestment.
- Price 122.89 = NYSE close 20-Nov-2026 [Yahoo v8 KEX] = Nasdaq.com historical close 20-Nov-2026 (two sources). Shares 52.0M [10-Q Q3 2026 cover, ~Oct-2026]; 0.3M more bought to 5-Nov-2026.
- Net debt 1,033.5 = debt 1,071.8 - cash 38.3 at 30-Sep-2026 [PR-Q3-26]; the $115M barge/fleeting acquisition closed 4-Nov-2026 (debt-funded, not yet in this figure); operating lease liabilities 215.6 [10K25] excluded because charter/lease cost sits inside operating margin.
- Base FY2025 [XBRL, PR-Q4-25]: revenue 3,364.1 (KMT 1,935.3, KDS 1,428.7), operating income 496.3, net earnings 354.6, EPS 6.33 (no one-time items in 2025; 2024 adjusted 5.46), FCF 405.7 (CFO 670.2 - capex 264.5), SBC 17.6, adjusted EBITDA 781 [DEF 14A].
- eps_forward 7.24 = FY2026 guide 'EPS growth 10-15%, toward the upper end' [PR-Q3-26] applied to 6.33 -> 6.96-7.28; 7.24 = ~14.4%. 9M-2026 EPS 5.26 [10Q3-26].
- ROIIC 10% [EST]: proxy 3-yr Return on Total Capital 10.4% (2023-25 performance award, DEF 14A); unit economics (deep dive section 4) say new-build barges earn ~6-8% pre-tax at current rates, acquisitions of used barges more.
- payout_of_fcf 0.75: 2025 buybacks 354.2 vs FCF 405.7; no dividend. Buybacks are treated as distributions.
- pe_history: FY-end close [Yahoo v8] / diluted EPS [XBRL]. 2020 and 2021 omitted (losses, impairments); 2017 includes a tax-reform gain; 2018-19 depressed EPS. Own band is noisy; median ~21.5.
- Peer P/Es on FY2025 diluted EPS [XBRL] and 20-Nov-2026 closes [Yahoo]: MATX 200.05/13.81, CMI 403.61/20.50, GNRC 193.22/2.69 (depressed). No pure inland-barge peer is listed (ACBL, Canal, Ingram, Marquette are private). Single-source.

Sources: research_notes/Deep dives/US-KEX_live.md; https://www.sec.gov/Archives/edgar/data/56047/000119312526054016/kex-20251231.htm; https://www.sec.gov/Archives/edgar/data/56047/000119312526436155/kex-ex99_1.htm; https://www.sec.gov/Archives/edgar/data/56047/000119312526451723/kex-20260930.htm
