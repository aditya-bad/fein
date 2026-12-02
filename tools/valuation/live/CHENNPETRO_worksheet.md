## Valuation worksheet: Chennai Petroleum Corporation Ltd (51.89% Indian Oil subsidiary; NIOC/NICO 15.40%; single 10.5 MMTPA refinery at Manali, Chennai; Navratna PSU since 19-Jun-2026) (CHENNPETRO) · as of 2026-12-02

*Worksheet v1.3 (2026-11-23; cash-tax input, reinvestment-realism check, exit-multiple bet line; 1.2 non-operating growth; 1.1 bank mode). Money in INR cr; per-share figures in INR. Cost of equity 12.5% (market default 12-13%), terminal growth 4.0%, 10-year explicit period, ROIIC 11%, terminal ROIC 11%.*

### Snapshot (TTM Sep-2026 (Q3 FY26..Q2 FY27), consolidated (no minorities))
| Price | Market cap | Net debt (−=cash) | EV | P/E | EV/EBITDA | P/FCF | FCF yield | NOPAT margin |
|---|---|---|---|---|---|---|---|---|
| 1,271 | 18,925 | 520.0 | 19,445 | 3.3 | 2.4 | 9.3 | 10.8% | 2.0% (given) |

### (a) Reverse DCF: what today's price implies
| Question | Implied by price 1,271 |
|---|---|
| Revenue CAGR for 10 yrs, NOPAT margin flat at 2.0% | none in tested range -30% to 80% (the price is outside what this path can produce) |
| Revenue CAGR for 10 yrs, margin moving to base-case 2.0% | none in tested range -30% to 80% (the price is outside what this path can produce) |
| Year-1 growth, fading linearly to 4.0% by year 10 (margin to 2.0%) | none in tested range -30% to 120% (the price is outside what this path can produce) |
| NOPAT margin needed by year 10 on the base-case growth path (3.0% → 4.0%) | **2.9%** |
| Gordon check: perpetual FCF growth implied by trailing FCF yield | 1.8% |
| Expected return (IRR) the price offers if the base case happens | **10.4%** (vs cost of equity 12.5%) |

### (b) Scenario DCF and 5-year outcome distribution
| Scenario | Prob | Growth yr1 → yr10 | NOPAT margin yr10 | ROIIC | DCF value/sh | vs price | EPS CAGR 5y | Exit P/E used | DCF-consistent P/E yr5 | 5-yr multiple (incl. distributions) |
|---|---|---|---|---|---|---|---|---|---|---|
| bear | 33% | 2.0% → 2.0% | 1.0% | 6% | 570.7 | -55% | -3.7% | 7.0 | 8.0 | 0.63x |
| base | 45% | 3.0% → 4.0% | 2.0% | 11% | 971.2 | -24% | 3.2% | 9.0 | 10.4 | 1.11x |
| bull | 14% | 5.0% → 4.0% | 3.0% | 15% | 1,430 | 12% | 9.6% | 10.0 | 11.9 | 1.62x |
| blow-up | 8% | — | — | — | 444.8 | -65% | — | — | — | 0.35x |

| Probability-weighted DCF value | vs price | Bear-case downside | P(DCF value < price) |
|---|---|---|---|
| 861.1 | -32% | -55% | 86% |

5-year price outcomes (each scenario's multiple ± lognormal dispersion σ=0.50, blow-up as a point mass):

| P(≥2x) | P(≥3x) | P(≥5x) | P(≤0.5x) | P(blow-up) | EV of 5-yr multiple | EV CAGR | Median multiple | Hurdle (12%/yr) |
|---|---|---|---|---|---|---|---|---|
| 10% | 3% | 0% | 21% | 8% | 0.96x | -0.7% | 0.90x | 1.76x |

**Exit-multiple bet (v1.3, L21).** The 5-year multiple is a bet on the P/E the market pays in year 5. Own median P/E: 5.3 (n=8).

| Scenario | Exit P/E used | DCF-consistent P/E yr5 | Own median P/E | Used ÷ DCF | Used ÷ own | 5-yr multiple at used | at DCF P/E | at own median |
|---|---|---|---|---|---|---|---|---|
| bear | 7.0 | 8.0 | 5.3 | 0.87x | 1.31x | 0.63x | 0.72x | 0.51x |
| base | 9.0 | 10.4 | 5.3 | 0.86x | 1.68x | 1.11x | 1.27x | 0.70x |
| bull | 10.0 | 11.9 | 5.3 | 0.84x | 1.87x | 1.62x | 1.91x | 0.93x |
| **EV (incl. blow-up)** | | | | | | **0.96x** | **1.10x** | **0.64x** |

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
Market: Nifty 50 P/E 20.6 (2026-11 (insight:india-valuation-forward-returns)): around the long-run average.
Trailing P/E **3.3** vs core P/E **4.3** (core EPS 293.23, ex exceptional items and ex other income, after interest; (PAT 5701.8 - (exceptional 1694.0 + other income 86.5) x (1 - tax 25%)) / shares): core is +31% vs the trailing P/E.

> **Warning (L44):** trailing and core P/E differ by more than 25%. Read the temperature on the core P/E: a "cheap" trailing P/E built on exceptional gains or other income is not cheap.

Bands (P/E ÷ reference): <0.7 cold, 0.7–0.9 cool, 0.9–1.1 normal, 1.1–1.5 warm, 1.5–2 hot, ≥2 very hot. ≥2x own median preceded 4–6 flat years even with EPS growth (L12, `insight:flag-high-pe-context`).

### (e) Sensitivity (base case; value per share, and vs price)
Cost of equity (rows) × shift in base-case growth path (columns; year-10 growth shifts by half):

| CoE \ Δgrowth | -6 pp | -3 pp | +0 pp | +3 pp | +6 pp |
|---|---|---|---|---|---|
| 10.5% | 1,207 (-5%) | 1,232 (-3%) | 1,254 (-1%) | 1,280 (1%) | 1,301 (2%) |
| 11.5% | 1,080 (-15%) | 1,089 (-14%) | 1,094 (-14%) | 1,092 (-14%) | 1,080 (-15%) |
| 12.5% | 982 (-23%) | 980 (-23%) | 971 (-24%) | 949 (-25%) | 914 (-28%) |
| 13.5% | 903 (-29%) | 892 (-30%) | 874 (-31%) | 837 (-34%) | 785 (-38%) |
| 14.5% | 838 (-34%) | 820 (-35%) | 795 (-37%) | 748 (-41%) | 684 (-46%) |

Terminal growth (rows) × year-10 NOPAT margin (columns):

| TG \ margin | 0.0% | 1.0% | 2.0% | 3.0% | 4.0% |
|---|---|---|---|---|---|
| 3.0% | 300 (-76%) | 638 (-50%) | 976 (-23%) | 1,315 (3%) | 1,653 (30%) |
| 4.0% | 300 (-76%) | 636 (-50%) | 971 (-24%) | 1,307 (3%) | 1,642 (29%) |
| 5.0% | 300 (-76%) | 632 (-50%) | 963 (-24%) | 1,295 (2%) | 1,626 (28%) |

### Input notes
- RUN LOG: run 1 (inputs as first written) gave base 5-yr multiple 3.30x because the EPS path scales base.eps (TTM 384.53) by NOPAT/NOPAT0 even when nopat_margin is given as a normalised start - an input inconsistency, not an output-driven change (worksheet gap, lesson candidate). Run 2 (adopted): base.eps set to the normalised 120.0 so the EPS path matches the normalised NOPAT start; TTM reported EPS 384.53 stays in pe_trailing 3.31 and the notes. No other input changed.
- Price Rs 1,270.90 = NSE bhavcopy close 02-Dec-2026 (sec_bhavdata_full_02122026.csv, DATE1 02-Dec-2026; selection_order.json) = Yahoo v8 CHENNPETRO.NS regularMarketPrice 02-Dec-2026 (two sources). Mcap Rs 18,925 cr. 1-yr close range Rs 782.70 (09-Jan-2026) -> Rs 1,626.40 (10-Sep-2026); annualised daily vol 50% [YH]; 6-month ADV median Rs 187 cr.
- Shares 14.8911 cr = 148,911,400 (AR26 Note 13 p.298; AGM scrutiniser report 27-Aug-2026 total shares 148,911,400). No ESOPs, warrants or convertibles (AR26 CG p.144). Preference shares fully redeemed 23-Sep-2025 (AR26 p.303).
- Net debt 520 [EST] = Sep-2026 consolidated borrowings 337.47 non-current + 1,855.93 current = 2,193.40 less cash 0.28 and other bank balances 344.08 = 1,849 (Q2 FY27 results balance sheet / XBRL) + interim dividend Rs 25/share = Rs 372 cr paid after Sep-2026 - Rs 1,700 cr credit for above-normal earnings still to come at today's cracks (H2 FY27 ~Rs 850 cr + FY28 ~Rs 850 cr above our normalised PAT ~Rs 1,790 cr; see dive section 3b). Mar-2026 standalone net debt was 973.71 (AR26 p.271). The H1 FY27 build-up (net debt +~875) is working capital: receivables 235 -> 2,008, payables -2,298, tax paid 629; H1 CFO only Rs 24.86 cr vs PAT 3,288 (Q2 FY27 results cash-flow statement).
- Base TTM consolidated [NSE integrated-filing XBRL Q3 FY26..Q2 FY27]: revenue 19,438.39 + 20,455.29 + 29,358.75 + 22,055.45 = 91,307.88; PBT 1,317.03 + 1,890.42 + 1,365.56 + 2,996.69 = 7,569.70; finance 32.65 + 16.42 + 52.14 + 62.31 = 163.52; D&A 157.28 + 150.07 + 154.92 + 161.02 = 623.29; other income 29.01 + 20.85 + 17.70 + 18.89 = 86.45; EBIT ex OI = 7,569.70 + 163.52 - 86.45 = 7,646.77; EBITDA ex OI ~8,270; PAT 1,001.59 + 1,421.85 + 1,031.35 + 2,247.03 = 5,701.82; EPS 67.26 + 95.48 + 69.26 + 152.53 = 384.53 (= eps_history.csv).
- exceptional_items_cr 1,694 [EST] = one-offs INSIDE operating lines that the company does not call exceptional (L44): Q4 FY26 inventory gain $3.45/bbl (Apr-2026 call p.8: reported 13.75 vs core 10.30) x ~21.5 M bbl x ~Rs 90 = ~Rs 667 cr; Q2 FY27 inventory gain $3.82/bbl (Q2 FY27 results Note 5) x ~19.0 M bbl x ~Rs 88.5 = ~Rs 642 cr; Q1 FY27 retrospective RTP price revision for March-2026 supplies Rs 385.21 cr (Q1/Q2 FY27 results Note 4). Q3 FY26 and Q1 FY27 inventory effects NOT disclosed. Core TTM EPS ~298 -> core P/E 4.3x.
- NORMALISED START (cyclicals rule): nopat_margin 2.0% = normalised EBIT ~Rs 2,430 cr x 0.75 / TTM revenue. Normalised EBIT from the GRM model: PBT = GRM x ~82 M bbl (11.2 MMT x 7.33) x Rs 9.25 cr per $M (USD/INR 92.49, FBIL 25-Nov-2026, macro snapshot) - ~Rs 3,000 cr cost base (FY26 implied 2,853: GRM Rs 6,975 cr - PBT 4,122; FY25 implied 2,559). Through-cycle GRM $7 = Singapore FY22-FY26 average $6.37 less a boom premium + CPCL's average premium ~$2 (AR26 p.198 chart: CPCL 8.85/11.91/8.64/4.22/9.28 vs Singapore 5.00/10.70/6.58/3.79/5.80). At $7: PBT 2,310, PAT ~1,730 + JV share ~60 -> EPS ~120. Sensitivity: each $1/bbl = ~Rs 760 cr PBT = ~Rs 38/share. $6 -> EPS 82; $8.58 (FY22-26 avg) -> 180; 10-yr actual average EPS 71.9.
- Scenarios (written before outputs; tails started from the India class 21%/11%/15%): bear 33% = through-cycle GRM ~$5.5 (Singapore weak, Russian discount gone, RTP overrides and export/windfall levies whenever cracks spike), growth 2%, NOPAT margin 1.0%, ROIIC 6% (CBRPL equity calls at sub-CoE returns), exit 7x normalised; base 45% = GRM ~$7, growth 3% -> 4% (crude price + INR + ~1% volume from debottlenecking/LOBS/retail), margin 2.0%, ROIIC 11%, exit 9x normalised (= ~5x the FY-end P/Es the market paid on good-year EPS: own FY-end P/Es 5.5/5.2/6.9/3.1/1.3/5.6/4.7 in positive years); bull 14% = structural refinery closures keep GRM ~$9 for years, Manali to 14 MMTPA, margin 3.0%, ROIIC 15%, exit 10x.
- non_operating_value 700 [EST] = Indian Additives Ltd (50% JV with Chevron Oronite): CPCL share of FY26 PAT Rs 69.57 cr (AR26 consolidated note p.393) x ~10x; consolidated carrying value 320.57. CBRPL valued at ZERO net: sunk Rs 1,437.76 cr (disposal group, AR26 Note 44.1 p.334) + Rs 84.75 cr warrants + 619 acres land (FV Rs 264 cr) vs Rs 2,272.01 cr further commitment at a project ROIC ~2.5-5% [EST, dive section 4] below the 12.5% CoE.
- ROIIC 11% base [EST]: through-cycle group ROIC = 10-yr average EBIT ~Rs 1,854 cr (avg PBT 1,542 + avg finance 312, AR26 p.37) x 0.75 / average capital ~Rs 10,700 cr (AR26 p.38: net worth + borrowings + preference) = ~13% ~ CoE. Management: '12%, 13% IRR based projects' (Apr-2024 call p.8); LOBS 'an IRR-based project... good IRR' (Apr-2026 call p.14). CBRPL (25%) dilutes it.
- Tax 25.17% regime; FY26 effective 25.7% (1,059.77 / 4,121.62); no cash-tax gap.
- FCF 2,042 = FY26 standalone CFO 2,944.96 - capex 903.06 (AR26 p.270). H1 FY27 CFO 24.86 (working capital).
- payout_of_fcf 0.30: DIPAM capital-restructuring guidelines (AR26 p.146); FY26 payout 30.15% (AR26 p.38).
- Dispersion 0.50: 1-yr daily-return volatility 50% [YH]; close range 782.70 -> 1,626.40.
- pe_history: Yahoo monthly March closes / AR EPS (label alignment not verified; FY26 uses the AR's 31-Mar-2026 close Rs 967.35, AR26 p.139). FY19/FY20 negative EPS excluded. These are P/Es on reported (cycle-position) EPS, not on normalised EPS.
- Consensus: Yahoo quoteSummary returned 'Too Many Requests' twice on 02-Dec-2026 (crumb refused) -> no consensus line (L47 retry rule met).

Sources: research_notes/Deep dives/CHENNPETRO_live.md; https://nsearchives.nseindia.in/annual_reports/AR_30134_CHENNPETRO_2025_2026_A_13664814_01082026204820.pdf; https://nsearchives.nseindia.in/corporate/xbrl/INTEGRATED_FILING_INDAS_1744025_22102026051651_WEB.xml; https://nsearchives.nseindia.in/corporate/CHENNPETRO_22102026133810_Q2_Results.pdf; https://nsearchives.nseindia.in/corporate/CHENNPETRO_22102026174355_Reg30_-_Press_Release.pdf; https://nsearchives.nseindia.in/corporate/CHENNPETRO_28042026221807_Reg30.pdf; https://nsearchives.nseindia.com/products/content/sec_bhavdata_full_02122026.csv

