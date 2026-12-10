## Valuation worksheet: Shoppers Stop Ltd (K Raheja Corp group; promoters 66.01% at Sep-2026; department stores (Shoppers Stop, HomeStop), INTUNE value fashion, SS Beauty retail and Global SS Beauty Brands distribution) (SHOPERSTOP) · as of 2026-12-10

*Worksheet v1.4.1 (2026-12-05; non-positive 5-yr multiple = 0x point mass, L73; 1.4 per-year EPS/cash path, capex step-change, basis-mismatch warning; 1.3 cash tax, reinvestment realism, exit-multiple bet; 1.2 non-operating growth; 1.1 bank mode). Money in INR cr; per-share figures in INR. Cost of equity 12.5% (market default 12-13%), terminal growth 5.0%, 10-year explicit period, ROIIC 15%, terminal ROIC 12%.*

### Snapshot (Normalised FY27E (revenue 5,600 vs TTM Sep-2026 5,283), consolidated, PRE-Ind AS 116 EBITDA 4.0% (rent as a cost))
| Price | Market cap | Net debt (−=cash) | EV | P/E | EV/EBITDA | P/FCF | FCF yield | NOPAT margin |
|---|---|---|---|---|---|---|---|---|
| 410.75 | 4,523 | 223.0 | 4,746 | 94.2 | 21.2 | 75.4 | 1.3% | 1.0% (given) |

### (a) Reverse DCF: what today's price implies
| Question | Implied by price 410.75 |
|---|---|
| Revenue CAGR for 10 yrs, NOPAT margin flat at 1.0% | none in tested range -30% to 80% (the price is outside what this path can produce) |
| Revenue CAGR for 10 yrs, margin moving to base-case 3.0% | none in tested range -30% to 80% (the price is outside what this path can produce) |
| Year-1 growth, fading linearly to 5.0% by year 10 (margin to 3.0%) | **71.9%** |
| NOPAT margin needed by year 10 on the base-case growth path (11.0% → 7.0%) | **10.5%** |
| Gordon check: perpetual FCF growth implied by trailing FCF yield | 11.1% |
| Expected return (IRR) the price offers if the base case happens | **7.8%** (vs cost of equity 12.5%) |

*v1.4: the margin-needed, implied-ROIIC and IRR rows use the base case's per-year inputs (eps_path / excess cash / capex step); the three growth rows above them do not.*

Implied path (fade-to-terminal case). Reinvestment = growth ÷ ROIIC; P/E column = today's price ÷ that year's EPS:

| Year | Growth | Revenue | NOPAT margin | NOPAT | Reinvestment % NOPAT | FCF | EPS | Price ÷ EPS |
|---|---|---|---|---|---|---|---|---|
| 1 | 71.9% | 9,629 | 1.2% | 115.6 | 480% | -438.7 | 9.00 | 45.7 |
| 2 | 64.5% | 15,841 | 1.4% | 221.8 | 430% | -732.0 | 17.27 | 23.8 |
| 3 | 57.1% | 24,882 | 1.6% | 398.1 | 380% | -1,117 | 31.00 | 13.3 |
| 5 | 42.2% | 52,941 | 2.0% | 1,059 | 281% | -1,920 | 82.44 | 5.0 |
| 7 | 27.3% | 90,829 | 2.4% | 2,180 | 182% | -1,790 | 169.72 | 2.4 |
| 10 | 5.0% | 128,549 | 3.0% | 3,856 | 33% | 2,571 | 300.25 | 1.4 |

> **Feasibility flag:** on this path reinvestment exceeds 100% of NOPAT (peak 480%), so FCF is negative and growth would need outside capital at ROIIC 15%. Either ROIIC is higher than assumed or the implied path is not self-fundable.

Reading: the price needs revenue of ~128,549 INR cr by year 10 (23.0x today's) and terminal value is 204% of EV. Compare with what the business has shown (unit runway, reinvestment capacity, ROIIC), not with a consensus number.

### (b) Scenario DCF and 5-year outcome distribution
| Scenario | Prob | Growth yr1 → yr10 | NOPAT margin yr10 | ROIIC | DCF value/sh | vs price | EPS CAGR 5y | Exit P/E used | DCF-consistent P/E yr5 | 5-yr multiple (incl. distributions) |
|---|---|---|---|---|---|---|---|---|---|---|
| bear | 40% | 7.0% → 5.0% | 1.5% | 8% | 26.1 | -94% | 12.8% | 25.0 | 7.8 | 0.48x |
| base | 45% | 11.0% → 7.0% | 3.0% | 15% | 121.4 | -70% | 37.1% | 30.0 | 10.8 | 1.54x |
| bull | 12% | 14.0% → 9.0% | 4.5% | 25% | 266.3 | -35% | 51.5% | 35.0 | 13.8 | 2.96x |
| blow-up | 3% | — | — | — | 82.2 | -80% | — | — | — | 0.20x |

**Per-year inputs (v1.4, L53/L64/L68).** Years covered by `eps_path` use that EPS (NOPAT backed out with the model's own EPS↔NOPAT ratio); afterwards the margin moves from the path's last-year margin to the case's end margin. Excess cash and capex steps change FCF; in years 1-5 they count 1:1 per share in the 5-year multiple (paid out or held), never at the exit P/E.

*bear*: one-off cash in years 1-5 = 0.00 per share.

| Year | EPS | NOPAT margin | NOPAT (INR cr) | FCF before one-offs | Excess cash | Capex step | FCF |
|---|---|---|---|---|---|---|---|
| 1 (path) | 4.50 | 0.96% | 57.8 | 7.2 | 0.0 | 0 | 7.2 |
| 2 (path) | 6.10 | 1.22% | 78.3 | 12.0 | 0.0 | 0 | 12.0 |
| 3 | 6.68 | 1.26% | 85.8 | 15.5 | 0.0 | 0 | 15.5 |
| 4 | 7.30 | 1.29% | 93.8 | 19.5 | 0.0 | 0 | 19.5 |
| 5 | 7.95 | 1.33% | 102.1 | 24.1 | 0.0 | 0 | 24.1 |

*base*: one-off cash in years 1-5 = 0.00 per share.

| Year | EPS | NOPAT margin | NOPAT (INR cr) | FCF before one-offs | Excess cash | Capex step | FCF |
|---|---|---|---|---|---|---|---|
| 1 (path) | 9.90 | 2.05% | 127.2 | 33.9 | 0.0 | 0 | 33.9 |
| 2 (path) | 16.00 | 2.99% | 205.5 | 60.9 | 0.0 | 0 | 60.9 |
| 3 | 17.62 | 2.99% | 226.4 | 73.8 | 0.0 | 0 | 73.8 |
| 4 | 19.34 | 2.99% | 248.4 | 88.3 | 0.0 | 0 | 88.3 |
| 5 | 21.13 | 2.99% | 271.4 | 104.5 | 0.0 | 0 | 104.5 |

*bull*: one-off cash in years 1-5 = 0.00 per share.

| Year | EPS | NOPAT margin | NOPAT (INR cr) | FCF before one-offs | Excess cash | Capex step | FCF |
|---|---|---|---|---|---|---|---|
| 1 (path) | 14.90 | 3.00% | 191.4 | 84.2 | 0.0 | 0 | 84.2 |
| 2 (path) | 24.00 | 4.26% | 308.3 | 142.5 | 0.0 | 0 | 142.5 |
| 3 | 27.29 | 4.29% | 350.5 | 169.8 | 0.0 | 0 | 169.8 |
| 4 | 30.87 | 4.32% | 396.5 | 200.9 | 0.0 | 0 | 200.9 |
| 5 | 34.75 | 4.35% | 446.3 | 236.1 | 0.0 | 0 | 236.1 |

| Probability-weighted DCF value | vs price | Bear-case downside | P(DCF value < price) |
|---|---|---|---|
| 99.5 | -76% | -94% | 100% |

5-year price outcomes (each scenario's multiple ± lognormal dispersion σ=0.40, blow-up as a point mass):

| P(≥2x) | P(≥3x) | P(≥5x) | P(≤0.5x) | P(blow-up) | EV of 5-yr multiple | EV CAGR | Median multiple | Hurdle (12%/yr) |
|---|---|---|---|---|---|---|---|---|
| 22% | 8% | 1% | 24% | 3% | 1.25x | 4.6% | 1.06x | 1.76x |

> **Exit-multiple gap:** in bear, base, bull the exit P/E used is >1.25x the DCF-consistent P/E at year 5. Those 5-year multiples assume the market keeps paying more than this worksheet's own cost of equity justifies. Show the card both ways (set `exit_pe` to "dcf" to test).

**Exit-multiple bet (v1.3, L21).** The 5-year multiple is a bet on the P/E the market pays in year 5. Own median P/E: n/a (n=0 < 5).

| Scenario | Exit P/E used | DCF-consistent P/E yr5 | Own median P/E | Used ÷ DCF | Used ÷ own | 5-yr multiple at used | at DCF P/E | at own median |
|---|---|---|---|---|---|---|---|---|
| bear | 25.0 | 7.8 | n/a | 3.21x | n/a | 0.48x | 0.15x | n/a |
| base | 30.0 | 10.8 | n/a | 2.78x | n/a | 1.54x | 0.55x | n/a |
| bull | 35.0 | 13.8 | n/a | 2.54x | n/a | 2.96x | 1.17x | n/a |
| **EV (incl. blow-up)** | | | | | | **1.25x** | **0.46x** | **n/a** |

Hurdle 1.76x. The card's gate uses the stated exit; the other two columns show how much of the answer is the multiple bet.

Base rates for these probabilities live in the decision card (stage 6), not here.

### (c) Twin engine: EPS growth needed × exit multiple
Starting P/E 94.2 on EPS 4.36. Cell = EPS CAGR needed over 5 years; (r) = share of the return that must come from re-rating (negative = de-rating eats part of EPS growth).

| Target | exit P/E 47.1 | exit P/E 70.7 | exit P/E 94.2 |
|---|---|---|---|
| 2x | 32% (r -100%) | 22% (r -41%) | 15% (r -0%) |
| 3x | 43% (r -63%) | 32% (r -26%) | 25% (r -0%) |
| 5x | 58% (r -43%) | 46% (r -18%) | 38% (r -0%) |

Track record for comparison: EPS CAGR 0.0% Reported consolidated EPS FY17-FY26 (screener): -4.23, 26.29 (FY18: other income 232 = stake sale), 6.99, -15.29, -24.43, -4.29, 10.58, 7.03, 0.99, -3.28; TTM Sep-2026 -1.03. 10-yr average ~0.04 -> normalised EPS ~0 (L38). Ind AS 116 from FY20 makes pre/post years not comparable; pre-Ind AS PBT FY25 ~25, FY26 ~-1 [EST, section 3]. Price 10-yr CAGR 4% (screener); 2017 close 531, 2026 close 410.75..

Base rates to read this against: Indian winners got ~2/3 of their return from EPS and ~1/3 from re-rating over long runs; when more than half of a gain is multiple, it is fragile (`insight:india-mb-twin-engine-base-rate`). Starting P/E ≥35 had a median outcome of ~19x vs ~266x from ≤15 in our winner library, survivorship-biased (`insight:india-mb-starting-pe`).

### (d) Valuation temperature
| Basis | P/E | vs own median (n=0) | Own band | Percentile in own history | vs sector median | Sector band |
|---|---|---|---|---|---|---|
| trailing (price / base EPS) | 94.2 | n/a | INSUFFICIENT HISTORY (n=0 < 5) | n/a | n/a | no sector P/Es given |
| normalised EPS | 94.2 | n/a | INSUFFICIENT HISTORY (n=0 < 5) | n/a | n/a | no sector P/Es given |
| core EPS (ex exceptional, ex other income) | 102.2 | n/a | INSUFFICIENT HISTORY (n=0 < 5) | n/a | n/a | no sector P/Es given |

Market: Nifty 500 P/E 22.5 (2026-12-10 (NSE ind_close_all_10122026.csv)): expensive: from 22-25x, 3-5 yr returns were poor (MoneyWorks4Me).
Trailing P/E **94.2** vs core P/E **102.2** (core EPS 4.02, ex exceptional items and ex other income, after interest; (PAT 48.0 - (exceptional 0.0 + other income 5.0) x (1 - tax 25%)) / shares): core is +8% vs the trailing P/E.
Bands (P/E ÷ reference): <0.7 cold, 0.7–0.9 cool, 0.9–1.1 normal, 1.1–1.5 warm, 1.5–2 hot, ≥2 very hot. ≥2x own median preceded 4–6 flat years even with EPS growth (L12, `insight:flag-high-pe-context`).

### (e) Sensitivity (base case; value per share, and vs price)
Cost of equity (rows) × shift in base-case growth path (columns; year-10 growth shifts by half):

| CoE \ Δgrowth | -6 pp | -3 pp | +0 pp | +3 pp | +6 pp |
|---|---|---|---|---|---|
| 10.5% | 161 (-61%) | 170 (-59%) | 184 (-55%) | 202 (-51%) | 222 (-46%) |
| 11.5% | 134 (-67%) | 139 (-66%) | 148 (-64%) | 158 (-61%) | 170 (-59%) |
| 12.5% | 114 (-72%) | 117 (-72%) | 121 (-70%) | 127 (-69%) | 133 (-68%) |
| 13.5% | 99 (-76%) | 100 (-76%) | 101 (-75%) | 103 (-75%) | 106 (-74%) |
| 14.5% | 87 (-79%) | 86 (-79%) | 86 (-79%) | 85 (-79%) | 85 (-79%) |

Terminal growth (rows) × year-10 NOPAT margin (columns):

| TG \ margin | 1.0% | 2.0% | 3.0% | 4.0% | 5.0% |
|---|---|---|---|---|---|
| 4.0% | 44 (-89%) | 83 (-80%) | 121 (-70%) | 160 (-61%) | 199 (-52%) |
| 5.0% | 44 (-89%) | 83 (-80%) | 121 (-70%) | 160 (-61%) | 199 (-52%) |
| 6.0% | 44 (-89%) | 82 (-80%) | 121 (-70%) | 160 (-61%) | 199 (-52%) |

### Input notes
- Price Rs 410.75 = close 10-Dec-2026, Yahoo v8 SHOPERSTOP.NS = screener 'Current Price 411' (10-Dec-2026). Selection price was 382.75 (bhavcopy 08-Dec-2026, DATE1 08-Dec). +7.3% since the draw with no NSE filing after 04-Dec (investor meet). 1-yr range 287-456 [SCR 456/267 high/low]; 1-yr daily vol 40.0% [YH]; 6-month median ADV only ~Rs 1.6 cr [YH] - promoters 66.0% + DIIs 25.8% leave a small float.
- Shares 11.0117 cr = 11,01,17,329 at 31-Mar-2026 (AR26 SOCE) -> mcap Rs 4,523 cr (screener 4,527). ESOP dilution ~0.2% (diluted weighted 11.0333 cr).
- net_debt 223 = borrowings 47.83 non-current + 187.94 current (incl. overdraft/cash credit 47.91) - cash 12.68 - bank 0.03, 31-Mar-2026 [AR26 consolidated BS]. Company's own 'total debt excluding lease liabilities Rs 154 cr' (AR26 Board's report) excludes the overdraft. Sep-2026 split not read (open item). Lease liabilities 2,759.55 + 321.36 = 3,080.91 left OUT because rent is inside the pre-Ind AS margin.
- PRE-Ind AS 116 re-derivation FY26 consolidated [AR26 P&L, cash flow, note 26]: Ind AS EBITDA ex other income = PBT before exceptional -33.97 + finance 289.46 + D&A 540.70 - other income 52.14 = 744.05 (14.8%) [SCR 744]. Lease cash = principal 315.93 + interest 267.38 = 583.31 -> pre-Ind AS EBITDA 160.74 (3.2% of 5,043.32). Owned-asset D&A = 540.70 - ROU depreciation 398.33 = 142.37. Non-lease finance cost = 289.46 - 267.38 = 22.08. Other income 52.14 contains Ind AS artefacts: lease-term remeasurement gain 34.15 + notional interest on lease deposits 15.04 = 49.19 -> cash other income ~2.95. Pre-Ind AS PBT before exceptional = 160.74 - 142.37 - 22.08 + 2.95 = -0.76 (vs reported -33.97). FY25 same method: 708 - 529.41 = 178.6 (3.9%); - 145.05 - 16.43 + 7.78 = PBT ~24.9.
- NORMALISED START (FY27E) [EST]: revenue 5,600 (TTM Sep-2026 5,283 [SCR]; Q1 FY27 +11.2%, Q2 +8.7% YoY; Q3 has the festive shift into it; company Jan-2026 initial estimate 12-15% growth) x pre-Ind AS EBITDA 4.0% (FY25 3.9%, FY26 3.2%; H1 FY27 'EBITDA +56% non-GAAP' in Q2 and INTUNE losses down Rs 12 cr in H1) = 224; owned D&A 150; EBIT 74; non-lease interest 15 (falling to ~0 if debt-free by Mar-2027 as promised); cash other income 5 -> PBT 64; tax 25% -> PAT 48 -> EPS 4.36 (P/E 94x). NOPAT 74 x 0.75 = 55.5 = 1.0% of revenue.
- Three EPS views (L44): reported TTM -1.03 (Ind AS; n/m); TTM pre-Ind AS ~1.5-2 [EST: TTM Ind AS EBITDA 786 - lease cash ~600 = ~186; - D&A ~145 - interest ~20 + OI ~5 = ~26 PBT -> ~20 PAT] -> ~230x; normalised FY27E 4.36 -> 94x. Consensus: tools/valuation/consensus.py returned ERROR for SHOPERSTOP.NS twice on 10-Dec-2026 (same as BBOX/PGIL) - no analyst count or forward EPS (not worked around).
- eps_path: year 1 (FY28) base 9.9 = revenue 6,200 x pre-Ind AS EBITDA 5.0% = 310 - D&A 160 - interest ~0 + OI 5 = ~145 (rounded with interest 10) x 0.75 = ~109 / 11.01; bear 4.5 = 5,900 x 4.0% = 236 - 160 - 15 + 5 = 66 -> 49; bull 14.9 = 6,300 x 6.0% = 378 - 160 - 5 + 5 = 218 -> 164. Year 2 (FY29): base 16.0 = 6,900 x 5.8% = 400 - 170 + 5 = 235 -> 176; bear 6.1 = 6,300 x 4.2% = 265 - 170 - 10 + 5 = 90 -> 67; bull 24.0 = 7,200 x 7.2% = 518 - 170 + 5 = 353 -> 265.
- Scenarios (written before outputs; tails start from the India class): bear 40% = growth 7% -> 5%, NOPAT margin to 1.5% (pre-Ind AS EBITDA ~4.5%: management again misses the margin promise, as in FY26), ROIIC 8%, exit 25x; base 45% = growth 11% -> 7%, NOPAT 3.0% (EBITDA ~6.5%, between today and the 'high single digit' promise), ROIIC 15%, exit 30x; bull 12% = growth 14% -> 9%, NOPAT 4.5% (EBITDA ~8.5%, promise kept, INTUNE + beauty distribution scale), ROIIC 25%, exit 35x; blow-up 3%.
- ROIIC base 15% [EST]: no clean history - pre-Ind AS EBIT FY19 ~105 (OPM 7%, D&A 141) vs FY26 ~18 on more capital; screener ROCE (Ind AS) 7-15% FY23-FY26. Store capex Rs 114 cr (FY26, 25 stores opened + 3 renovated) is mostly funded by supplier credit and landlords; new beauty-distribution capital Rs 135 cr preference shares in GSSBB to Oct-2026.
- fcf 60 [EST] normalised = pre-Ind AS cash: CFO 837.68 - capex 138.75 + disposals 4.48 - lease principal 315.93 - lease interest 267.38 - finance costs 22.45 = 97.65 (FY26, helped by working capital +155); FY25 same = -175.9 (inventory build -355). Normalised ~60 with working capital flat.
- payout_of_fcf 0.0: no dividend since FY19 [SCR].
- Dispersion 0.40 = 1-yr daily vol 40.0% [YH].
- pe_history left empty: reported EPS negative or near zero in 6 of 10 years and Ind AS 116 changes the series in FY20 - no meaningful own band (temperature block will say n < 5).
- Consensus (L47): not available (consensus.py ERROR x2 on 10-Dec-2026). Not worked around.

Sources: research_notes/Deep dives/SHOPERSTOP_live.md; NSE SHOPERSTOP annual report FY2025-26 (AR_29443, filed 25-Jun-2026) and FY2024-25 (AR_26588, filed 23-Jun-2025); NSE earnings-call transcripts Jan-2025..Oct-2026 (8 files) and Reg-30 filings Dec-2024..Dec-2026 (236 rows; rating, GSSBB investment, auditor, Pahadi, board outcome 05-May-2026 PDFs read); https://www.screener.in/company/SHOPERSTOP/consolidated/ (10-Dec-2026); Yahoo v8 chart SHOPERSTOP.NS (10y daily); NSE ind_close_all_10122026.csv

