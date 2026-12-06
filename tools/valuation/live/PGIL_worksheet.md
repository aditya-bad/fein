## Valuation worksheet: Pearl Global Industries Ltd (Seth family, promoter 59.91%; apparel exporter / garment maker for US, UK and EU brands - factories in India, Bangladesh, Vietnam, Indonesia and Guatemala; ~90% of profit earned through the Hong Kong subsidiary group) (PGIL) · as of 2026-12-04

*Worksheet v1.4.1 (2026-12-05; non-positive 5-yr multiple = 0x point mass, L73; 1.4 per-year EPS/cash path, capex step-change, basis-mismatch warning; 1.3 cash tax, reinvestment realism, exit-multiple bet; 1.2 non-operating growth; 1.1 bank mode). Money in INR cr; per-share figures in INR. Cost of equity 12.5% (market default 12-13%), terminal growth 5.0%, 10-year explicit period, ROIIC 20%, terminal ROIC 16%.*

### Snapshot (Normalised FY27E (revenue 6,300 vs TTM Sep-2026 5,814; H1 FY27 3,330), consolidated, reported-basis EBITDA 10.0%)
| Price | Market cap | Net debt (−=cash) | EV | P/E | EV/EBITDA | P/FCF | FCF yield | NOPAT margin |
|---|---|---|---|---|---|---|---|---|
| 1,509 | 13,964 | 100.0 | 14,064 | 38.5 | 22.3 | 93.1 | 1.1% | 7.1% (given) |

### (a) Reverse DCF: what today's price implies
| Question | Implied by price 1,509 |
|---|---|
| Revenue CAGR for 10 yrs, NOPAT margin flat at 7.1% | **31.9%** |
| Revenue CAGR for 10 yrs, margin moving to base-case 7.5% | **30.5%** |
| Year-1 growth, fading linearly to 5.0% by year 10 (margin to 7.5%) | **55.1%** |
| NOPAT margin needed by year 10 on the base-case growth path (13.0% → 7.0%) | **20.7%** |
| Gordon check: perpetual FCF growth implied by trailing FCF yield | 11.3% |
| Expected return (IRR) the price offers if the base case happens | **8.5%** (vs cost of equity 12.5%) |

*v1.4: the margin-needed, implied-ROIIC and IRR rows use the base case's per-year inputs (eps_path / excess cash / capex step); the three growth rows above them do not.*

Implied path (fade-to-terminal case). Reinvestment = growth ÷ ROIIC; P/E column = today's price ÷ that year's EPS:

| Year | Growth | Revenue | NOPAT margin | NOPAT | Reinvestment % NOPAT | FCF | EPS | Price ÷ EPS |
|---|---|---|---|---|---|---|---|---|
| 1 | 55.1% | 9,773 | 7.1% | 697.8 | 276% | -1,226 | 66.14 | 22.8 |
| 2 | 49.6% | 14,616 | 7.2% | 1,049 | 248% | -1,551 | 99.48 | 15.2 |
| 3 | 44.0% | 21,046 | 7.2% | 1,520 | 220% | -1,823 | 144.04 | 10.5 |
| 5 | 32.8% | 38,701 | 7.3% | 2,825 | 164% | -1,815 | 267.80 | 5.6 |
| 7 | 21.7% | 59,952 | 7.4% | 4,424 | 109% | -378.1 | 419.40 | 3.6 |
| 10 | 5.0% | 80,836 | 7.5% | 6,063 | 25% | 4,547 | 574.69 | 2.6 |

> **Feasibility flag:** on this path reinvestment exceeds 100% of NOPAT (peak 276%), so FCF is negative and growth would need outside capital at ROIIC 20%. Either ROIIC is higher than assumed or the implied path is not self-fundable.

Reading: the price needs revenue of ~80,836 INR cr by year 10 (12.8x today's) and terminal value is 128% of EV. Compare with what the business has shown (unit runway, reinvestment capacity, ROIIC), not with a consensus number.

### (b) Scenario DCF and 5-year outcome distribution
| Scenario | Prob | Growth yr1 → yr10 | NOPAT margin yr10 | ROIIC | DCF value/sh | vs price | EPS CAGR 5y | Exit P/E used | DCF-consistent P/E yr5 | 5-yr multiple (incl. distributions) |
|---|---|---|---|---|---|---|---|---|---|---|
| bear | 35% | 5.0% → 5.0% | 5.5% | 12% | 328.2 | -78% | 0.4% | 14.0 | 12.1 | 0.43x |
| base | 47% | 13.0% → 7.0% | 7.5% | 20% | 617.5 | -59% | 13.2% | 22.0 | 13.2 | 1.18x |
| bull | 14% | 18.0% → 9.0% | 9.0% | 30% | 996.1 | -34% | 20.3% | 30.0 | 15.8 | 2.17x |
| blow-up | 4% | — | — | — | 452.8 | -70% | — | — | — | 0.30x |

**Per-year inputs (v1.4, L53/L64/L68).** Years covered by `eps_path` use that EPS (NOPAT backed out with the model's own EPS↔NOPAT ratio); afterwards the margin moves from the path's last-year margin to the case's end margin. Excess cash and capex steps change FCF; in years 1-5 they count 1:1 per share in the 5-year multiple (paid out or held), never at the exit P/E.

*bear*: one-off cash in years 1-5 = 0.00 per share.

| Year | EPS | NOPAT margin | NOPAT (INR cr) | FCF before one-offs | Excess cash | Capex step | FCF |
|---|---|---|---|---|---|---|---|
| 1 (path) | 38.00 | 6.06% | 400.9 | 233.8 | 0.0 | 0 | 233.8 |
| 2 (path) | 38.00 | 5.77% | 400.9 | 233.8 | 0.0 | 0 | 233.8 |
| 3 | 39.67 | 5.74% | 418.5 | 244.1 | 0.0 | 0 | 244.1 |
| 4 | 41.40 | 5.70% | 436.8 | 254.8 | 0.0 | 0 | 254.8 |
| 5 | 43.21 | 5.67% | 455.9 | 265.9 | 0.0 | 0 | 265.9 |

*base*: one-off cash in years 1-5 = 0.00 per share.

| Year | EPS | NOPAT margin | NOPAT (INR cr) | FCF before one-offs | Excess cash | Capex step | FCF |
|---|---|---|---|---|---|---|---|
| 1 (path) | 50.00 | 7.41% | 527.5 | 184.6 | 0.0 | 0 | 184.6 |
| 2 (path) | 58.00 | 7.65% | 611.9 | 234.6 | 0.0 | 0 | 234.6 |
| 3 | 64.61 | 7.63% | 681.6 | 284.0 | 0.0 | 0 | 284.0 |
| 4 | 71.54 | 7.61% | 754.7 | 339.6 | 0.0 | 0 | 339.6 |
| 5 | 78.73 | 7.59% | 830.6 | 401.4 | 0.0 | 0 | 401.4 |

*bull*: one-off cash in years 1-5 = 0.00 per share.

| Year | EPS | NOPAT margin | NOPAT (INR cr) | FCF before one-offs | Excess cash | Capex step | FCF |
|---|---|---|---|---|---|---|---|
| 1 (path) | 56.00 | 7.95% | 590.8 | 236.3 | 0.0 | 0 | 236.3 |
| 2 (path) | 68.00 | 8.25% | 717.4 | 310.9 | 0.0 | 0 | 310.9 |
| 3 | 79.78 | 8.34% | 841.6 | 392.8 | 0.0 | 0 | 392.8 |
| 4 | 92.78 | 8.44% | 978.8 | 489.4 | 0.0 | 0 | 489.4 |
| 5 | 106.95 | 8.53% | 1,128 | 601.7 | 0.0 | 0 | 601.7 |

| Probability-weighted DCF value | vs price | Bear-case downside | P(DCF value < price) |
|---|---|---|---|
| 562.7 | -63% | -78% | 100% |

5-year price outcomes (each scenario's multiple ± lognormal dispersion σ=0.40, blow-up as a point mass):

| P(≥2x) | P(≥3x) | P(≥5x) | P(≤0.5x) | P(blow-up) | EV of 5-yr multiple | EV CAGR | Median multiple | Hurdle (12%/yr) |
|---|---|---|---|---|---|---|---|---|
| 13% | 3% | 0% | 28% | 4% | 1.02x | 0.4% | 0.90x | 1.76x |

> **Exit-multiple gap:** in base, bull the exit P/E used is >1.25x the DCF-consistent P/E at year 5. Those 5-year multiples assume the market keeps paying more than this worksheet's own cost of equity justifies. Show the card both ways (set `exit_pe` to "dcf" to test).

**Exit-multiple bet (v1.3, L21).** The 5-year multiple is a bet on the P/E the market pays in year 5. Own median P/E: 13.8 (n=12).

| Scenario | Exit P/E used | DCF-consistent P/E yr5 | Own median P/E | Used ÷ DCF | Used ÷ own | 5-yr multiple at used | at DCF P/E | at own median |
|---|---|---|---|---|---|---|---|---|
| bear | 14.0 | 12.1 | 13.8 | 1.16x | 1.02x | 0.43x | 0.37x | 0.42x |
| base | 22.0 | 13.2 | 13.8 | 1.67x | 1.60x | 1.18x | 0.72x | 0.75x |
| bull | 30.0 | 15.8 | 13.8 | 1.90x | 2.18x | 2.17x | 1.16x | 1.02x |
| **EV (incl. blow-up)** | | | | | | **1.02x** | **0.64x** | **0.65x** |

Hurdle 1.76x. The card's gate uses the stated exit; the other two columns show how much of the answer is the multiple bet.

Base rates for these probabilities live in the decision card (stage 6), not here.

### (c) Twin engine: EPS growth needed × exit multiple
Starting P/E 35.6 on EPS 42.40. Cell = EPS CAGR needed over 5 years; (r) = share of the return that must come from re-rating (negative = de-rating eats part of EPS growth).

| Target | exit P/E 13.8 | exit P/E 17.8 | exit P/E 26.7 | exit P/E 35.6 |
|---|---|---|---|---|
| 2x | 39% (r -137%) | 32% (r -100%) | 22% (r -41%) | 15% (r 0%) |
| 3x | 51% (r -86%) | 43% (r -63%) | 32% (r -26%) | 25% (r 0%) |
| 5x | 67% (r -59%) | 58% (r -43%) | 46% (r -18%) | 38% (r 0%) |

Track record for comparison: EPS CAGR 20.0% Consolidated EPS (screener, post-bonus): FY15 3, FY19 8, FY21 2, FY23 17, FY24 20, FY25 27, FY26 30 (attributable 30.17, AR26). FY19->FY26 ~21%/yr; FY15->FY26 ~23%/yr; but FY15->FY21 was ~-6%/yr - all the growth is FY22-FY26 (post-Covid sourcing shift, US 'China plus one', Bangladesh scale-up). Price ~Rs 27 (Mar-2020, adj.) -> Rs 1,509: ~55x in 6.7 years, about 15x from EPS and ~2.8x from re-rating..

Base rates to read this against: Indian winners got ~2/3 of their return from EPS and ~1/3 from re-rating over long runs; when more than half of a gain is multiple, it is fragile (`insight:india-mb-twin-engine-base-rate`). Starting P/E ≥35 had a median outcome of ~19x vs ~266x from ≤15 in our winner library, survivorship-biased (`insight:india-mb-starting-pe`).

### (d) Valuation temperature
| Basis | P/E | vs own median (n=12) | Own band | Percentile in own history | vs sector median | Sector band |
|---|---|---|---|---|---|---|
| trailing (given) | 38.5 | 2.80x | VERY HOT | 100% | n/a | no sector P/Es given |
| normalised EPS | 35.6 | 2.59x | VERY HOT | 100% | n/a | no sector P/Es given |
| forward EPS | 35.3 | 2.57x | VERY HOT | 100% | n/a | no sector P/Es given |
| core EPS (ex exceptional, ex other income) | 38.5 | 2.80x | VERY HOT | 100% | n/a | no sector P/Es given |

Own P/E history: FY15 20.5, FY16 14.4, FY17 5.9, FY18 8.8, FY19 5.7, FY20 13.8, FY21 21.4, FY22 13.3, FY23 6.0, FY24 13.7, FY25 24.4, FY26 22.4 (median 13.8).
Market: Nifty 50 P/E 21.0 (2026-11-25 (research_notes/Macro/snapshot_2026-11.md)): around the long-run average.
Trailing P/E **38.5** vs core P/E **38.5** (core EPS 39.16, ex exceptional items and ex other income, after interest; (PAT 392.0 - (exceptional 0.0 + other income 35.0) x (1 - tax 15%)) / shares): core is +0% vs the trailing P/E.
Bands (P/E ÷ reference): <0.7 cold, 0.7–0.9 cool, 0.9–1.1 normal, 1.1–1.5 warm, 1.5–2 hot, ≥2 very hot. ≥2x own median preceded 4–6 flat years even with EPS growth (L12, `insight:flag-high-pe-context`).

### (e) Sensitivity (base case; value per share, and vs price)
Cost of equity (rows) × shift in base-case growth path (columns; year-10 growth shifts by half):

| CoE \ Δgrowth | -6 pp | -3 pp | +0 pp | +3 pp | +6 pp |
|---|---|---|---|---|---|
| 10.5% | 741 (-51%) | 801 (-47%) | 892 (-41%) | 1,000 (-34%) | 1,130 (-25%) |
| 11.5% | 626 (-58%) | 669 (-56%) | 733 (-51%) | 810 (-46%) | 902 (-40%) |
| 12.5% | 542 (-64%) | 572 (-62%) | 618 (-59%) | 673 (-55%) | 738 (-51%) |
| 13.5% | 478 (-68%) | 498 (-67%) | 530 (-65%) | 569 (-62%) | 616 (-59%) |
| 14.5% | 427 (-72%) | 440 (-71%) | 462 (-69%) | 489 (-68%) | 521 (-65%) |

Terminal growth (rows) × year-10 NOPAT margin (columns):

| TG \ margin | 5.5% | 6.5% | 7.5% | 8.5% | 9.5% |
|---|---|---|---|---|---|
| 4.0% | 469 (-69%) | 534 (-65%) | 599 (-60%) | 664 (-56%) | 730 (-52%) |
| 5.0% | 482 (-68%) | 550 (-64%) | 618 (-59%) | 685 (-55%) | 753 (-50%) |
| 6.0% | 499 (-67%) | 570 (-62%) | 641 (-58%) | 711 (-53%) | 782 (-48%) |

### Input notes
- Price Rs 1,509.40 = latest available close 04-Dec-2026: NSE bhavcopy sec_bhavdata_full_04122026.csv CLOSE_PRICE (DATE1 04-Dec-2026) = Yahoo v8 PGIL.NS daily close 1509.40; screener 'Current Price 1,509'. 1-yr high 1,544.60 (03-Dec-2026), low 677.00 (30-Mar-2026) [YH]; 1-yr vol 45.7%; 6-month median ADV ~Rs 15.8 cr [YH].
- Shares 9.2513 cr = 9,23,81,084 at 30-Sep-2026 (post 1:1 bonus; Q2 FY27 results) + ESOP allotments 1,09,300 and 22,150 (NSE Reg-30, Oct/24-Nov-2026) -> mcap Rs 13,964 cr (screener 13,964).
- net_debt 100 [EST] = average of Mar-2026 (net cash ~58: net debt/equity -0.04 on equity ~1,438, AR26) and Sep-2026 (borrowings 958 - cash 550 - current investments 103.5 = ~305; company 'cash + MF Rs 638 cr' gives ~320) per L45. Lease liabilities left out (rent is a small cost; Ind AS 116 EBITDA overstates slightly). Personal guarantees of the promoters back the borrowings.
- NORMALISED START (FY27E): revenue 6,300 [EST] (H1 FY27 3,330 incl. ~98 cr of pass-through logistics revenue; H2 FY26 2,485 x ~1.2) x reported EBITDA 10.0% (FY26 9.2% reported / 10.3% 'adjusted' ex tariff and Guatemala/Bihar losses; H1 FY27 10.5% adjusted incl. a ~10 cr one-time tariff gain) = 630; D&A 105 -> EBIT 525 -> NOPAT at 15% = 446 = 7.1% of revenue. Less net finance ~70 (interest 104 TTM incl. factoring/discounting cost, less other income ~35) -> PBT 455 -> PAT 387 + NCI share of Guatemala losses ~5 -> attributable ~392 -> EPS 42.4 (P/E 35.6x) vs consensus FY27 42.7 (8 analysts, 39.2-46.9; Yahoo 06-Dec-2026). Sensitivity: 1 pp EBITDA margin = Rs 63 cr = Rs 5.8/share after tax.
- Three EPS views (L44): TTM reported 39.3 (screener TTM PAT 358 incl. a ~10 cr one-time net tariff gain) -> 38.5x; TTM core (ex other income 33 and ex the tariff gain, after tax ~15%) ~35.3 -> 42.8x; normalised FY27E 42.4 -> 35.6x; consensus FY27 42.71 / FY28 53.99 -> 35.3x / 28.0x.
- Tax 15% [EST]: effective tax FY26 ~12.7% (current 52.36, deferred -11.54 on PBT ~309; AR26) and ~11.5% in H1 FY27 because ~90% of profit is earned through the Hong Kong group (Bangladesh, Vietnam, Indonesia units). Raised to 15% for the OECD Pillar-2 global minimum, which applies once group revenue passes EUR 750m (~Rs 7,500 cr, likely FY28-FY29 on the company's targets) [EST, not modelled further].
- eps_path: year 1 (to Dec-2027, mostly FY28) base 50 / bear 38 / bull 56; year 2 58 / 38 / 68. Consensus FY28 53.99. Base = 12-15% revenue growth, EBITDA 10-11%, tax 15%. Bear = tariff or customer setback and working-capital squeeze: EPS flat at ~FY27 H1 run-rate less the one-offs. Bull = FY30 target (Rs 9,000-10,000 cr, EBITDA 12-14%) on track.
- Scenarios (written before outputs; tails started from the India class 21%/11%/15%): bear 35% = growth 5%, NOPAT margin 5.5% (EBITDA ~8%, FY24-FY25 level), ROIIC 12%, exit 14x (own FY-end median FY15-FY26 ~13.8x); base 47% = growth 13% -> 7%, margin 7.5% (EBITDA ~10.5%), ROIIC 20%, exit 22x (FY25-FY26 FY-end 22-24x); bull 14% = growth 18% -> 9%, margin 9% (EBITDA ~12.5%, inside the FY30 target), ROIIC 30%, exit 30x.
- ROIIC base 20% [EST]: ROCE 19-22% pre-tax FY23-FY26 (screener) and 27.7% company formula (AR26); post-tax at 15% ~17-19%. Incremental FY23->FY26: NOPAT +~190 cr on capital employed +~1,000 cr (equity 840 -> 1,438 incl. the Rs 149.50 cr QIP of FY25 (NSE statement of deviation 11-Feb-2025) + borrowings) -> ~19% [EST]. Capex plan Rs 900-950 cr FY27-FY30 (Investor Day Sep-2026; press release says 675-725 cr) incl. Bangladesh backward integration 350-375 cr - backward integration usually earns less than cut-and-sew.
- fcf 150 [EST] normalised = CFO ~450 - capex ~300 (FY27 H1 capex 173). FY15-FY26 FCF (screener): 2, 5, -49, 8, 4, -32, 64, -142, 325, 229, 81, 208 (sum 703 vs PAT sum 1,125 = 62%). H1 FY27 CFO 4.87 (receivables 407 -> 795, 'deferment of factoring').
- payout_of_fcf 0.30: dividend ~25% of PAT (FY26 Rs 14.5 pre-bonus; FY27 interim Rs 5 post-bonus).
- Dispersion 0.40: 1-yr daily-return volatility 45.7% [YH] (a year in which the price doubled); 0.40 used.
- pe_history: FY-end close (Yahoo daily, last trading day of March, split/bonus-adjusted) / consolidated EPS (screener post-bonus, rounded; FY26 attributable 30.17 from AR26). Rounded EPS makes FY18-FY21 values rough. Median FY15-FY26 13.8x; FY23 6.0x; FY25-FY26 22-24x; today 38.5x TTM - the price doubled from Mar-2026 (677) while TTM EPS rose ~30%.
- Consensus (L47): Yahoo quoteSummary earningsTrend 06-Dec-2026: FY27 EPS 42.71 (8 analysts, 39.2-46.9), FY28 53.99 (46.9-60.7); trailing P/E 38.5, forward 27.9 (on FY28).

Sources: research_notes/Deep dives/PGIL_live.md; NSE PGIL annual report FY2025-26 (AR_29444, filed 25-Jun-2026) and FY2024-25; NSE/BSE 532808 Q2 FY27 results, press release and investor presentation (05-Nov-2026); FY26 press release and investor presentation (14-May-2026); earnings-call transcripts Aug-2022..Nov-2026 (20 files); https://www.screener.in/company/PGIL/consolidated/ (04/05-Dec-2026); NSE bhavcopy 04-Dec-2026; Yahoo v8 chart PGIL.NS (12y daily) and ^CRSLDX; Yahoo quoteSummary 06-Dec-2026

