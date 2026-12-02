## Valuation worksheet: Refiner-like illustrative case (CHENNPETRO-shaped, v1.4 demo) (CHENNPETRO-ILLUS) · as of 2026-12-03

> **TEST MATERIAL. No verdict.** These inputs exist to exercise the template (lesson L9). The scenario assumptions are illustrative [EST], not research conclusions. Research, not SEBI-registered advice.

*Worksheet v1.4 (2026-12-03; per-year EPS/cash path, capex step-change, basis-mismatch warning; 1.3 cash tax, reinvestment realism, exit-multiple bet; 1.2 non-operating growth; 1.1 bank mode). Money in INR cr; per-share figures in INR. Cost of equity 12.5% (market default 12-13%), terminal growth 4.0%, 10-year explicit period, ROIIC 11%, terminal ROIC 11%.*

### Snapshot (TTM Sep-2026 (illustrative))
| Price | Market cap | Net debt (−=cash) | EV | P/E | EV/EBITDA | P/FCF | FCF yield | NOPAT margin |
|---|---|---|---|---|---|---|---|---|
| 1,271 | 18,925 | 2,221 | 21,146 | 3.3 | 2.6 | 9.3 | 10.8% | 2.0% (given) |

### (a) Reverse DCF: what today's price implies
| Question | Implied by price 1,271 |
|---|---|
| Revenue CAGR for 10 yrs, NOPAT margin flat at 2.0% | none in tested range -30% to 80% (the price is outside what this path can produce) |
| Revenue CAGR for 10 yrs, margin moving to base-case 2.0% | none in tested range -30% to 80% (the price is outside what this path can produce) |
| Year-1 growth, fading linearly to 4.0% by year 10 (margin to 2.0%) | none in tested range -30% to 120% (the price is outside what this path can produce) |
| NOPAT margin needed by year 10 on the base-case growth path (3.0% → 4.0%) | **3.5%** |
| Gordon check: perpetual FCF growth implied by trailing FCF yield | 2.6% |
| Expected return (IRR) the price offers if the base case happens | **9.7%** (vs cost of equity 12.5%) |

*v1.4: the margin-needed, implied-ROIIC and IRR rows use the base case's per-year inputs (eps_path / excess cash / capex step); the three growth rows above them do not.*

### (b) Scenario DCF and 5-year outcome distribution
| Scenario | Prob | Growth yr1 → yr10 | NOPAT margin yr10 | ROIIC | DCF value/sh | vs price | EPS CAGR 5y | Exit P/E used | DCF-consistent P/E yr5 | 5-yr multiple (incl. distributions) |
|---|---|---|---|---|---|---|---|---|---|---|
| bear | 33% | 2.0% → 2.0% | 1.0% | 6% | 302.7 | -76% | -9.1% | 7.0 | 8.5 | 0.37x |
| base | 45% | 3.0% → 4.0% | 2.0% | 11% | 831.0 | -35% | 2.5% | 9.0 | 10.4 | 0.99x |
| bull | 14% | 5.0% → 4.0% | 3.0% | 15% | 1,443 | 14% | 13.2% | 10.0 | 10.8 | 1.83x |
| blow-up | 8% | — | — | — | 444.8 | -65% | — | — | — | 0.35x |

**Per-year inputs (v1.4, L53/L64/L68).** Years covered by `eps_path` use that EPS (NOPAT backed out with the model's own EPS↔NOPAT ratio); afterwards the margin moves from the path's last-year margin to the case's end margin. Excess cash and capex steps change FCF; in years 1-5 they count 1:1 per share in the 5-year multiple (paid out or held), never at the exit P/E.

*bear*: one-off cash in years 1-5 = -152.70 per share; capex step 50.90/sh in years 1-3.

| Year | EPS | NOPAT margin | NOPAT (INR cr) | FCF before one-offs | Excess cash | Capex step | FCF |
|---|---|---|---|---|---|---|---|
| 1 (path) | 170.00 | 2.78% | 2,587 | 1,725 | 0.0 | -758.0 | 966.7 |
| 2 (path) | 90.00 | 1.44% | 1,370 | 913.1 | 0.0 | -758.0 | 155.1 |
| 3 (path) | 75.00 | 1.18% | 1,141 | 760.9 | 0.0 | -758.0 | 2.9 |
| 4 | 74.85 | 1.15% | 1,139 | 759.4 | 0.0 | 0 | 759.4 |
| 5 | 74.66 | 1.13% | 1,136 | 757.5 | 0.0 | 0 | 757.5 |

*base*: one-off cash in years 1-5 = -126.80 per share; capex step 50.90/sh in years 1-3.

| Year | EPS | NOPAT margin | NOPAT (INR cr) | FCF before one-offs | Excess cash | Capex step | FCF |
|---|---|---|---|---|---|---|---|
| 1 (path) | 230.00 | 3.72% | 3,500 | 2,546 | 385.7 | -758.0 | 2,173 |
| 2 (path) | 150.00 | 2.35% | 2,283 | 1,637 | 0.0 | -758.0 | 879.1 |
| 3 (path) | 125.00 | 1.90% | 1,902 | 1,345 | 0.0 | -758.0 | 587.1 |
| 4 | 130.13 | 1.91% | 1,980 | 1,380 | 0.0 | 0 | 1,380 |
| 5 | 135.62 | 1.93% | 2,064 | 1,418 | 0.0 | 0 | 1,418 |

*bull*: one-off cash in years 1-5 = -152.70 per share; capex step 50.90/sh in years 1-3, EPS uplift 10.00 from year 4.

| Year | EPS | NOPAT margin | NOPAT (INR cr) | FCF before one-offs | Excess cash | Capex step | FCF |
|---|---|---|---|---|---|---|---|
| 1 (path) | 300.00 | 4.76% | 4,565 | 3,044 | 0.0 | -758.0 | 2,286 |
| 2 (path) | 230.00 | 3.48% | 3,500 | 2,359 | 0.0 | -758.0 | 1,601 |
| 3 (path) | 190.00 | 2.74% | 2,891 | 1,970 | 0.0 | -758.0 | 1,212 |
| 4 | 211.51 | 2.78% | 3,219 | 2,217 | 0.0 | 0 | 2,217 |
| 5 | 223.46 | 2.82% | 3,401 | 2,368 | 0.0 | 0 | 2,368 |

| Probability-weighted DCF value | vs price | Bear-case downside | P(DCF value < price) |
|---|---|---|---|
| 711.4 | -44% | -76% | 86% |

5-year price outcomes (each scenario's multiple ± lognormal dispersion σ=0.50, blow-up as a point mass):

| P(≥2x) | P(≥3x) | P(≥5x) | P(≤0.5x) | P(blow-up) | EV of 5-yr multiple | EV CAGR | Median multiple | Hurdle (12%/yr) |
|---|---|---|---|---|---|---|---|---|
| 10% | 3% | 0% | 36% | 8% | 0.85x | -3.1% | 0.72x | 1.76x |

**Exit-multiple bet (v1.3, L21).** The 5-year multiple is a bet on the P/E the market pays in year 5. Own median P/E: 5.3 (n=8).

| Scenario | Exit P/E used | DCF-consistent P/E yr5 | Own median P/E | Used ÷ DCF | Used ÷ own | 5-yr multiple at used | at DCF P/E | at own median |
|---|---|---|---|---|---|---|---|---|
| bear | 7.0 | 8.5 | 5.3 | 0.83x | 1.31x | 0.37x | 0.45x | 0.27x |
| base | 9.0 | 10.4 | 5.3 | 0.87x | 1.68x | 0.99x | 1.14x | 0.60x |
| bull | 10.0 | 10.8 | 5.3 | 0.93x | 1.87x | 1.83x | 1.97x | 1.01x |
| **EV (incl. blow-up)** | | | | | | **0.85x** | **0.97x** | **0.53x** |

Hurdle 1.76x. The card's gate uses the stated exit; the other two columns show how much of the answer is the multiple bet.

Base rates for these probabilities live in the decision card (stage 6), not here.

### (c) Twin engine: EPS growth needed × exit multiple
Starting P/E 10.6 on EPS 120.00. Cell = EPS CAGR needed over 5 years; (r) = share of the return that must come from re-rating (negative = de-rating eats part of EPS growth).

| Target | exit P/E 5.3 | exit P/E 7.9 | exit P/E 10.6 |
|---|---|---|---|
| 2x | 32% (r -100%) | 22% (r -42%) | 15% (r 0%) |
| 3x | 43% (r -63%) | 32% (r -27%) | 25% (r 0%) |
| 5x | 58% (r -43%) | 46% (r -18%) | 38% (r 0%) |

Base rates to read this against: Indian winners got ~2/3 of their return from EPS and ~1/3 from re-rating over long runs; when more than half of a gain is multiple, it is fragile (`insight:india-mb-twin-engine-base-rate`). Starting P/E ≥35 had a median outcome of ~19x vs ~266x from ≤15 in our winner library, survivorship-biased (`insight:india-mb-starting-pe`).

### (d) Valuation temperature
| Basis | P/E | vs own median (n=8) | Own band | Percentile in own history | vs sector median | Sector band |
|---|---|---|---|---|---|---|
| trailing (given) | 3.3 | 0.62x | COLD | 25% | n/a | no sector P/Es given |
| normalised EPS | 10.6 | 1.98x | HOT | 88% | n/a | no sector P/Es given |
| core EPS (ex exceptional, ex other income) | 4.3 | 0.81x | COOL | 25% | n/a | no sector P/Es given |

Own P/E history: FY17 5.5, FY18 5.2, FY21 6.9, FY22 3.1, FY23 1.3, FY24 5.6, FY25 52.6, FY26 4.7 (median 5.3).
Market: Nifty 50 P/E 20.6 (2026-11): around the long-run average.
Trailing P/E **3.3** vs core P/E **4.3** (core EPS 293.23, ex exceptional items and ex other income, after interest; (PAT 5701.8 - (exceptional 1694.0 + other income 86.5) x (1 - tax 25%)) / shares): core is +31% vs the trailing P/E.

> **Warning (L44):** trailing and core P/E differ by more than 25%. Read the temperature on the core P/E: a "cheap" trailing P/E built on exceptional gains or other income is not cheap.

Bands (P/E ÷ reference): <0.7 cold, 0.7–0.9 cool, 0.9–1.1 normal, 1.1–1.5 warm, 1.5–2 hot, ≥2 very hot. ≥2x own median preceded 4–6 flat years even with EPS growth (L12, `insight:flag-high-pe-context`).

### (e) Sensitivity (base case; value per share, and vs price)
Cost of equity (rows) × shift in base-case growth path (columns; year-10 growth shifts by half):

| CoE \ Δgrowth | -6 pp | -3 pp | +0 pp | +3 pp | +6 pp |
|---|---|---|---|---|---|
| 10.5% | 1,193 (-6%) | 1,148 (-10%) | 1,111 (-13%) | 1,090 (-14%) | 1,081 (-15%) |
| 11.5% | 1,066 (-16%) | 1,006 (-21%) | 952 (-25%) | 904 (-29%) | 862 (-32%) |
| 12.5% | 966 (-24%) | 897 (-29%) | 831 (-35%) | 763 (-40%) | 698 (-45%) |
| 13.5% | 886 (-30%) | 809 (-36%) | 735 (-42%) | 654 (-49%) | 573 (-55%) |
| 14.5% | 820 (-35%) | 738 (-42%) | 658 (-48%) | 567 (-55%) | 474 (-63%) |

Terminal growth (rows) × year-10 NOPAT margin (columns):

| TG \ margin | 0.0% | 1.0% | 2.0% | 3.0% | 4.0% |
|---|---|---|---|---|---|
| 3.0% | 250 (-80%) | 543 (-57%) | 836 (-34%) | 1,130 (-11%) | 1,423 (12%) |
| 4.0% | 250 (-80%) | 540 (-57%) | 831 (-35%) | 1,122 (-12%) | 1,412 (11%) |
| 5.0% | 250 (-80%) | 536 (-58%) | 823 (-35%) | 1,110 (-13%) | 1,396 (10%) |

### Input notes
- ILLUSTRATIVE (v1.4 demo). eps_path = reported EPS fading from the peak-GRM level to normalised over 3 years [EST, made up]; after year 3 the margin moves from the path's year-3 margin to margin_end.
- excess_cash_path (base) 25.9/sh in year 1 = a one-off retrospective price true-up of ~Rs 385 cr received in cash: counted 1:1, not capitalised at the exit P/E.
- capex_step (top level, default for every case) = ~Rs 2,272 cr of JV equity calls spread over years 1-3 (50.9/sh a year); bull overrides it with an EPS uplift of 10/sh from year 4.
- Net debt 2,221 = Sep-2026 net debt 1,849 + interim dividend 372 (live/CHENNPETRO.json note), WITHOUT the Rs 1,700 cr above-normal-earnings credit the live file used, because the eps_path now carries those earnings.

