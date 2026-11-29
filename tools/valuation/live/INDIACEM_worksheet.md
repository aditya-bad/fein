## Valuation worksheet: The India Cements Ltd (75%-owned subsidiary of UltraTech Cement; 14.75 MTPA cement, South India + Banswara; all volumes sold under the UltraTech brand since Mar-2026) (INDIACEM) · as of 2026-11-27

*Worksheet v1.3 (2026-11-23; cash-tax input, reinvestment-realism check, exit-multiple bet line; 1.2 non-operating growth; 1.1 bank mode). Money in INR cr; per-share figures in INR. Cost of equity 12.5% (market default 12-13%), terminal growth 5.0%, 10-year explicit period, ROIIC 8%, terminal ROIC 8%.*
*Cash tax (v1.3): 10.0% in year 1 → 25.0% in year 10 and the terminal value, vs book tax 25.0% (given). FCF adds NOPAT × (book − cash) ÷ (1 − book); EPS stays on book tax.*

> Warning: scenario + blow-up probabilities summed to 0.980; rescaled to 1.0

### Snapshot (TTM Sep-2026 (Q3 FY26..Q2 FY27), consolidated (no minorities: NCI nil in FY26))
| Price | Market cap | Net debt (−=cash) | EV | P/E | EV/EBITDA | P/FCF | FCF yield | NOPAT margin |
|---|---|---|---|---|---|---|---|---|
| 312.85 | 9,695 | 1,568 | 11,263 | 79.2 | 21.2 | -38.8 | -2.6% | 4.0% (base.ebit x (1 - tax) / revenue) |

### (a) Reverse DCF: what today's price implies
| Question | Implied by price 312.85 |
|---|---|
| Revenue CAGR for 10 yrs, NOPAT margin flat at 4.0% | none in tested range -30% to 80% (the price is outside what this path can produce) |
| Revenue CAGR for 10 yrs, margin moving to base-case 7.5% | none in tested range -30% to 80% (the price is outside what this path can produce) |
| Year-1 growth, fading linearly to 5.0% by year 10 (margin to 7.5%) | none in tested range -30% to 120% (the price is outside what this path can produce) |
| NOPAT margin needed by year 10 on the base-case growth path (9.0% → 5.0%) | **58.4%** |
| Gordon check: perpetual FCF growth implied by trailing FCF yield | n/a |
| Expected return (IRR) the price offers if the base case happens | **6.3%** (vs cost of equity 12.5%) |

### (b) Scenario DCF and 5-year outcome distribution
| Scenario | Prob | Growth yr1 → yr10 | NOPAT margin yr10 | ROIIC | DCF value/sh | vs price | EPS CAGR 5y | Exit P/E used | DCF-consistent P/E yr5 | 5-yr multiple (incl. distributions) |
|---|---|---|---|---|---|---|---|---|---|---|
| bear | 31% | 5.0% → 3.0% | 5.0% | 5% | -20.5 | -107% | 7.2% | 15.0 | 0.3 | 0.27x |
| base | 46% | 9.0% → 5.0% | 7.5% | 8% | -0.8 | -100% | 16.4% | 22.0 | 4.5 | 0.59x |
| bull | 17% | 12.0% → 6.0% | 10.0% | 12% | 38.3 | -88% | 23.9% | 28.0 | 9.2 | 1.03x |
| blow-up | 6% | — | — | — | 125.1 | -60% | — | — | — | 0.40x |

| Probability-weighted DCF value | vs price | Bear-case downside | P(DCF value < price) |
|---|---|---|---|
| 7.7 | -98% | -107% | 100% |

> **DCF value below net debt — EV above 1x is an exit-multiple bet (L21, L44)** (bear, base). The DCF of the operating business (PV of FCF + terminal value + other income + non-operating assets) is less than net debt of 1,568 INR cr, so equity DCF ≤ 0 and the negative DCF values above are this, not a bug or missing data. Any 5-year multiple above 1x rests on the exit P/E, not on cash flows at this cost of equity.

5-year price outcomes (each scenario's multiple ± lognormal dispersion σ=0.35, blow-up as a point mass):

| P(≥2x) | P(≥3x) | P(≥5x) | P(≤0.5x) | P(blow-up) | EV of 5-yr multiple | EV CAGR | Median multiple | Hurdle (12%/yr) |
|---|---|---|---|---|---|---|---|---|
| 1% | 0% | 0% | 50% | 6% | 0.56x | -11.0% | 0.50x | 1.76x |

> **Exit-multiple gap:** in bear, base, bull the exit P/E used is >1.25x the DCF-consistent P/E at year 5. Those 5-year multiples assume the market keeps paying more than this worksheet's own cost of equity justifies. Show the card both ways (set `exit_pe` to "dcf" to test).

**Exit-multiple bet (v1.3, L21).** The 5-year multiple is a bet on the P/E the market pays in year 5. Own median P/E: n/a (n=0 < 5).

| Scenario | Exit P/E used | DCF-consistent P/E yr5 | Own median P/E | Used ÷ DCF | Used ÷ own | 5-yr multiple at used | at DCF P/E | at own median |
|---|---|---|---|---|---|---|---|---|
| bear | 15.0 | 0.3 | n/a | 51.55x | n/a | 0.27x | 0.01x | n/a |
| base | 22.0 | 4.5 | n/a | 4.91x | n/a | 0.59x | 0.12x | n/a |
| bull | 28.0 | 9.2 | n/a | 3.04x | n/a | 1.03x | 0.34x | n/a |
| **EV (incl. blow-up)** | | | | | | **0.56x** | **0.14x** | **n/a** |

Hurdle 1.76x. The card's gate uses the stated exit; the other two columns show how much of the answer is the multiple bet.

Base rates for these probabilities live in the decision card (stage 6), not here.

### (c) Twin engine: EPS growth needed × exit multiple
Starting P/E 26.3 on EPS 11.90. Cell = EPS CAGR needed over 5 years; (r) = share of the return that must come from re-rating (negative = de-rating eats part of EPS growth).

| Target | exit P/E 13.1 | exit P/E 19.7 | exit P/E 20.4 | exit P/E 26.3 |
|---|---|---|---|---|
| 2x | 32% (r -100%) | 22% (r -42%) | 21% (r -37%) | 15% (r 0%) |
| 3x | 43% (r -63%) | 32% (r -26%) | 31% (r -23%) | 25% (r 0%) |
| 5x | 59% (r -43%) | 46% (r -18%) | 45% (r -16%) | 38% (r 0%) |

Base rates to read this against: Indian winners got ~2/3 of their return from EPS and ~1/3 from re-rating over long runs; when more than half of a gain is multiple, it is fragile (`insight:india-mb-twin-engine-base-rate`). Starting P/E ≥35 had a median outcome of ~19x vs ~266x from ≤15 in our winner library, survivorship-biased (`insight:india-mb-starting-pe`).

### (d) Valuation temperature
| Basis | P/E | vs own median (n=0) | Own band | Percentile in own history | vs sector median | Sector band |
|---|---|---|---|---|---|---|
| trailing (given) | 79.2 | n/a | INSUFFICIENT HISTORY (n=0 < 5) | n/a | 3.88x | VERY HOT |
| normalised EPS | 26.3 | n/a | INSUFFICIENT HISTORY (n=0 < 5) | n/a | 1.29x | WARM |
| core EPS (ex exceptional, ex other income) | 85.4 | n/a | INSUFFICIENT HISTORY (n=0 < 5) | n/a | 4.19x | VERY HOT |

Sector P/Es: JK Lakshmi Cement 20.2, Birla Corporation 12.6, Star Cement 20.6, Nuvoco Vistas 29.0 (median 20.4).
Market: Nifty 50 P/E 20.6 (2026-11 (insight:india-valuation-forward-returns)): around the long-run average.
Trailing P/E **79.2** vs core P/E **85.4** (core EPS 3.66, ex exceptional items and ex other income, after interest; (PAT 122.5 - (exceptional -44.7 + other income 56.7) x (1 - tax 25%)) / shares): core is +8% vs the trailing P/E.
Bands (P/E ÷ reference): <0.7 cold, 0.7–0.9 cool, 0.9–1.1 normal, 1.1–1.5 warm, 1.5–2 hot, ≥2 very hot. ≥2x own median preceded 4–6 flat years even with EPS growth (L12, `insight:flag-high-pe-context`).

### (e) Sensitivity (base case; value per share, and vs price)
Cost of equity (rows) × shift in base-case growth path (columns; year-10 growth shifts by half):

| CoE \ Δgrowth | -6 pp | -3 pp | +0 pp | +3 pp | +6 pp |
|---|---|---|---|---|---|
| 10.5% | 28 (-91%) | 26 (-92%) | 23 (-93%) | 16 (-95%) | 6 (-98%) |
| 11.5% | 16 (-95%) | 13 (-96%) | 9 (-97%) | 0 (-100%) | -12 (-104%) |
| 12.5% | 8 (-97%) | 4 (-99%) | -1 (-100%) | -11 (-104%) | -25 (-108%) |
| 13.5% | 2 (-99%) | -3 (-101%) | -8 (-103%) | -20 (-106%) | -34 (-111%) |
| 14.5% | -3 (-101%) | -8 (-103%) | -14 (-105%) | -26 (-108%) | -41 (-113%) |

Terminal growth (rows) × year-10 NOPAT margin (columns):

| TG \ margin | 5.5% | 6.5% | 7.5% | 8.5% | 9.5% |
|---|---|---|---|---|---|
| 4.0% | -9 (-103%) | -2 (-101%) | 5 (-98%) | 12 (-96%) | 19 (-94%) |
| 5.0% | -13 (-104%) | -7 (-102%) | -1 (-100%) | 5 (-98%) | 11 (-96%) |
| 6.0% | -19 (-106%) | -14 (-104%) | -9 (-103%) | -3 (-101%) | 2 (-99%) |

### Input notes
- RUN LOG: run 1 = these inputs as written before any output (adopted).
- Price Rs 312.85 = NSE bhavcopy close 27-Nov-2026 (sec_bhavdata_full_27112026.csv, DATE1 27-Nov-2026) = Yahoo v8 INDIACEM.NS close 27-Nov-2026 (two sources). screener 29-Nov-2026: Rs 313, mcap Rs 9,695 cr.
- Shares 30.99 cr: 309,897,201 (AR26 p.17 Directors' Report; postal-ballot result 27-Nov-2026 total shares 309,897,201). No ESOPs, warrants or convertibles (AR26 Corporate Governance; agy agrees).
- Net debt 1,568 = Sep-2026 borrowings 1,059.41 non-current + 564.21 current = 1,623.62 (Q2 FY27 consolidated XBRL; screener 1,624) - cash 8.21 - other bank 47.27. Mar-2026 standalone net debt 1,268.23 (AR26 Note 37.12A p.161). Excludes Rs 252.93 cr interest-bearing supplier's credit inside trade payables (AR26 Note 22.1 p.144; agy flagged): economic net debt ~1,821.
- Base TTM consolidated [XBRL Q3 FY26..Q2 FY27 = screener quarterlies to the crore]: revenue 1,114.26 + 1,228.65 + 1,019.42 + 1,142.03 = 4,504.36; EBITDA ex other income 79.06 + 153.10 + 155.72 + 144.31 = 532.19; D&A 294.17; EBIT ex OI 238.0; finance 97.69; other income 56.67 (23.70 + 25.85 + 3.45 + 3.67); exceptional -44.69 (-8.47, -10.94, -25.28, 0); PAT -2.67 + 59.50 + 26.85 + 38.82 = 122.50; EPS -0.09 + 1.92 + 0.87 + 1.25 = 3.95 (Yahoo trailing 3.99).
- L44 core EPS: exceptional -44.69 and other income 56.67 (pre-tax, gains positive) stripped once from reported PAT by the worksheet. My own formula (EBIT ex OI - interest) x 0.75 / 30.99 = 3.39 -> core P/E 92x.
- eps_normalised 11.9 [EST] = post-capex mid-cycle: 17.55 MTPA x 80% = 14.0 MT x Rs 700/t (between today's Rs 500-603/t in ICL books and the Rs 800/t FY28 target) = EBITDA 983; D&A ~400 (299 FY26 + new capex); interest ~90; PBT ~493; tax 25% -> PAT ~370 / 30.99. It is a FY29-30 number, not today's: it shows the price already capitalises most of the plan (26x).
- Scenarios (written before outputs; tails started from the India class 21%/11%/15%): bear 30% = South oversupply + fuel inflation hold ICL at Rs 450-550/t, capex late, UltraTech keeps the Rs 200/t and caps ICL at 17.55 MTPA, revenue growth 5% -> 3%, NOPAT margin 5%, ROIIC 5%, exit 15x (Birla Corp 12.6x + a captive discount); base 45% = plan mostly delivered a year late (Rs 650-750/t by FY29-30), growth 9% -> 5% (volume 10.9 MT TTM -> ~14 MT + 1-2% price), NOPAT margin 7.5%, ROIIC 8%, exit 22x (peer median 20.4x of 4 earning peers); bull 17% = Rs 800-1,000/t in ICL books on a South price up-cycle + land sales >= Rs 500 cr, growth 12% -> 6%, margin 10%, ROIIC 12%, exit 28x (a merger at a fair swap into UltraTech would also cap this).
- ROIIC 8% [EST]: no comparable full-cycle window (L38/L53). Capex check: Rs 1,574 cr efficiency capex for ~Rs 200/t savings (May-2026 call p.13) x ~14 MT = ~Rs 280 cr EBITDA; less ~Rs 63 cr extra D&A, after 25% tax -> ~10% post-tax on the efficiency capex; the 2.80 MTPA grinding addition (Rs 440 cr, 'IRR > 20%', Oct-2025 call) at today's Rs 500/t and 70% utilisation pays ~Rs 98 cr EBITDA a year (4.5-yr payback) vs ~Rs 200 cr at management's 800/t and 90% (2.2 yrs).
- Group ROIC: TTM EBIT ex OI 238.0 x 0.75 = 178.5 on Sep-2026 capital (equity 10,189.24 + net debt 1,568 = 11,757) = 1.5%; ex the Rs 5,313.87 cr revaluation surplus (AR26 p.141; FY25 land/PPE revaluation) 2.8%. FY26 (EBIT ex OI 97.4) 0.6%. All far below the 12.5% CoE.
- Tax: FY26 effective 3% consolidated (DTA recognised on merged subsidiaries' losses, AR26 Note 37.16); TTM 19.6% (29.81 / 152.3). Large carried-forward losses (3-yr average Sec 135 profit -Rs 638.54 cr, AR26 Annexure G) -> cash tax ~10% fading to 25%.
- FCF -250 [EST]: FY26 CFO -26.73 consolidated (AR26 p.189), capex ~Rs 89 cr net [SCR FCF -115]; H1 FY27 CFO +307.56 (XBRL) but CWIP 344 -> 952 cr in six months [SCR / XBRL 951.59] and borrowings +319 cr; Rs 1,728 cr of the ~Rs 2,000 cr programme committed by Sep-2026 (Q2 FY27 deck p.5).
- Exit P/Es: own P/E history not usable (loss years FY23-FY26; control change); peers screener 29-Nov-2026 consolidated: JK Lakshmi 20.2x, Birla Corp 12.6x, Star Cement 20.6x, Nuvoco 29.0x, Ramco 130x (depressed EPS, excluded); median of 4 = 20.4x.
- Dispersion 0.35: 1-yr close range Rs 478.55 (16-Jan-2026) -> Rs 294.35 (19-Oct-2026) [YH].

Sources: research_notes/Deep dives/INDIACEM_live.md; https://nsearchives.nseindia.in/annual_reports/AR_29876_INDIACEM_2025_2026_A_2407224_17072026210449.pdf; https://nsearchives.nseindia.in/corporate/xbrl/INTEGRATED_FILING_INDAS_1740981_17102026071130_WEB.xml; https://nsearchives.nseindia.in/corporate/INDIACEM_17102026174545_SEsltrdt17102026InvestorPresentationsd.pdf; https://nsearchives.nseindia.in/corporate/INDIACEM_02052026125434_SELETTEREARNINGSCALLTRANSCRIPT.pdf; https://www.screener.in/company/INDIACEM/consolidated/; https://nsearchives.nseindia.com/products/content/sec_bhavdata_full_27112026.csv

