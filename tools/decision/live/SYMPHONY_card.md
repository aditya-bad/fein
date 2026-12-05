# Decision card: Symphony Ltd (Bakeri family, promoter 73.43%; outsourced branded air coolers - India residential + commercial, Climate Technologies Australia, IMPCO Mexico, GSK China, Bonaire USA; room ACs, BLDC fans and air purifiers from Q3 FY27) (SYMPHONY) · 2026-12-04

> Phase A: every size on this card is a **paper size** until the phase-B gate in `memory/roadmap.md` is passed.

| Card | Value |
|---|---|
| Card version | 1.5 (2026-11-25; lender base-rate class auto-selected for lenders, L41; 1.4 core-asset threat, L40) · worksheet 1.4 (2026-12-03; per-year EPS/cash path, capex step-change, basis-mismatch warning; 1.3 cash tax, reinvestment realism, exit-multiple bet; 1.2 non-operating growth; 1.1 bank mode) |
| Price used | INR 523.95 on 2026-12-04 (see worksheet notes for the source) |
| Stages feeding this card | 2 hard filters · 3 signals · 4 deep dive (research_notes/Deep dives/SYMPHONY_live.md) · 5 valuation worksheet |
| **Rule output** | size 0: blocked by Expected value vs hurdle (EV 1.53x anchored (raw 1.52x) vs hurdle 1.76x → below hurdle → size 0) |
| Review date | **2027-06-30** |
| Paper-call ids (stage 7) | `thesis:paper-call:SYMPHONY:card-2026-12-04-5y-ge3x`, `thesis:paper-call:SYMPHONY:card-2026-12-04-5y-le0p5x`, `thesis:paper-call:SYMPHONY:card-2026-12-04-5y-blowup` |

## 1. Thesis in one line
Method-test thesis: Symphony Ltd (SYMPHONY) is India's air-cooler leader, asset-light (outsourced manufacturing; capex ~= D&A), with overseas subsidiaries Climate Technologies (Australia, acquired 2016), IMPCO (Mexico), GSK (China) and Bonaire USA, and new room ACs / BLDC fans / air purifiers from Q3 FY27. FY26 consolidated revenue Rs 1,130 cr, PBT before exceptionals 148, exceptionals 207.51 (Australian goodwill 173.09 + PPE 35.47), PAT -141.05, EPS -20.54 (AR26 p.100). The India summer business (~half of revenue) makes ~90-95% of operating profit; the 'Beyond India Summer Products' half (51% of TTM revenue) earns a high-single-digit EBITDA margin (Q2 FY27 media release). Air-cooling segment PBIT / capital employed 48% (FY26) and 93% (FY25) pre-tax. Net cash ~Rs 180 cr (Mar) to ~460 cr (Sep).

## 2. Variant view (what we believe that the price does not, and why we could know it)
Market: at Rs 523.95 (mcap Rs 3,598 cr, latest close 04-Dec-2026) the stock is 76% below its Jan-2018 high (2,147.55) and 45% below Feb-2026 (957.75); it trades at ~30x TTM adjusted EPS (~17.2), ~40x core EPS (ex other income), 22.3x our normalised EPS 23.5 (incl. treasury; ~24x ex net cash on ex-treasury EPS 19.6), 25.9x/19.3x consensus FY27/FY28 (20.2/27.1, Yahoo), 6.4x book. Our read: no claimable mispricing. (1) The core is a superb capital-light franchise, but EPS has been flat for a decade (FY17 23.77 -> FY25 30.94 best year; 3.3%/yr) and the earnings are weather-driven; (2) at a 12.5% CoE a 7%-growth, 20-25% ROIC business is worth ~12-13x normalised EPS (base DCF Rs 273); the price needs the market to keep paying 28x+ at exit; (3) reinvestment has gone to the wrong places: ~Rs 350 cr written off in the standalone CHPL investment, A$25m + A$7.6m more sent to Australia in Mar/Jun-2026 after a 34.5% non-promoter dissent on raising the s.186 limit (AGM 2025); buybacks at Rs 2,000 and Rs 2,500 (3.8-4.8x today); (4) promise ledger: Australia promises 0/5 kept. For the other side: net cash, 0% pledge, 73% promoter, high payout, a normal summer 2027 would lift EPS to the low-20s, new categories have no capex, and Australia funding is formally stopped. Departure from the outside view: raw P(blow-up) 3% << class 15% (net cash, asset-light); raw P(>=3x) 10% < class 21% because a 3x needs both a hot-summer EPS and a re-rating to the FY24-25 multiple. Default w=0.5. Checked by paper calls thesis:paper-call:SYMPHONY:*.

## 3. What the price implies (stage 5)
- **Reverse DCF** (CoE 12.5%, TG 4.0%, ROIIC 25%): revenue CAGR 21.2% for 10 years at a 10.5%→10.5% NOPAT margin; or year-1 growth 36.8% fading to 4.0%. Base case IRR at today's price: 8.3%.
- Feasibility: the implied path needs reinvestment above 100% of NOPAT (peak 147%) at ROIIC 25%.
- **Scenario DCF:** probability-weighted value 253.9 (-52% vs price); bear 166.9 (-68%).
- **Twin engine, 3x in 5 yrs** from P/E 22.3: exit P/E 11.1 → EPS CAGR 43%; exit P/E 16.7 → EPS CAGR 32%; exit P/E 22.3 → EPS CAGR 25%; exit P/E 63.8 → EPS CAGR 1%. Track record: 3.3% Consolidated reported EPS FY17-FY26 (screener): 23.77, 27.52, 13.19, 25.94, 15.34, 17.20, 16.64, 21.48, 30.94, -20.54. FY17->FY25 (best year) CAGR 3.3%; 10-yr average adjusted for the FY25/FY26 exceptionals ~20.8. The 2009-18 ~540x run was ~58% re-rating (memdb case_study:symphony-2009-2018)..
- **Temperature:** P/E 22.3; own history: COLD; sector: no peers given.
- **Market:** Nifty 50 P/E 21.0: around the long-run average.
- **Exit-multiple bet (L21):** exit P/E used 18.0/28.0/38.0 vs DCF-consistent 12.0/13.0/14.1 vs own median 63.8. EV of the 5-yr multiple at the used exits 1.52x, at DCF exits 0.75x, at the own median 3.32x (hurdle 1.76x).
- Full worksheet: `tools/valuation/live/SYMPHONY.json` (re-run `python3 tools/valuation/worksheet.py <input>`).

## 4. Gates and flags
### 4.1 Stage 2: hard filters (non-overridable) and graded flags
Source: S2 checklist in research_notes/Deep dives/SYMPHONY_live.md section 1 (FY26 AR filed 11-Jul-2026 and FY25 AR, via NSE; NSE announcements 2024-2026 incl. board outcomes, Australia/BUSA updates, voting results; Q2 FY27 results 29-Oct-2026; solvency_screen (selection, 04-Dec-2026); NSE pledge API 04-Dec-2026; news.py 05-Dec-2026). NSE reached only via the repo's own nse_fetch.py / fein_common.py, unchanged.

| Hard rule | Status | Evidence |
|---|---|---|
| H1a fake-cash signal | PASS | Treasury is liquid and earns: Mar-2026 investments 154 + 113, cash 49 vs borrowings 144 (AR26 p.100); Sep-2026 investments 159 + 293, cash 30 vs borrowings 23 (Q2 FY27); 'corporate funds' segment income 33.36 on capital 268.30 (12%, AR26 segment note) |
| H1b economics implausible | PASS | OPM 11-28% FY17-FY26 moves with summer weather and Australian losses (screener); FY26 gross margin ~47.7% derived from AR26 p.100 |
| H1c profits unverifiable by outsiders | PASS | Audited by B S R & Co. LLP (FRN 101248W/W-100022); KAMs goodwill impairment (consolidated) and revenue (standalone); no rated debt |
| H2 auditor exit / qualified opinion | PASS | Statutory auditor change was a rotation (Deloitte -> BSR); FY26 opinions unmodified as read in text extraction; audit-trail (edit-log) exception noted in both reports |
| H3 rating 'issuer not cooperating' | PASS | No rated borrowings found (borrowings are Australian working-capital lines, Rs 23 cr at Sep-2026) |
| H4 SME/Telegram pump | PASS | Main board; 6-month median ADV Rs 3.38 cr; 1-yr vol 33.2% [YH] |
| H5 related-party cash leakage to promoter entities | PASS | Related parties small: Elephant Design consultancy Rs 0.15 cr; KMP short-term pay Rs 4.85 cr; CMD waived 9 months' salary (AR26). Intra-group flows to Australia are capital allocation, not promoter leakage (soft flag) |

| Graded flag | Status | Evidence |
|---|---|---|
| G1 promoter pledge > 25% (v3: >50% strong red) | CLEAR | NSE pledge data 04-Dec-2026: promoter 73.43%, pledged 0% |
| G2 accounting-trouble events in 5 years | WATCH | No restatement for error. FY26 interim results showed Australia/Mexico as discontinued and restated prior periods; rolled back 28-Jan-2026 (AR26 Note 51). Goodwill test assumed 20-45% annual growth for Australia in FY25, 6-9% in FY26 (Note 39) - two-step impairment. DTA write-down 44.32. Audit-trail exception |
| G3 dilution | CLEAR | No issuance; buybacks FY24 (Rs 199.80 cr at Rs 2,000) and FY25 (Rs 71.40 cr at Rs 2,500) |
| G4 solvency set (S1/S5 India) | WATCH | solvency_screen FY26: not red; S3 and S4 fired (CFO -81 after a mild summer; inventory 312); ICR 5.89x; Sep-2026 net cash ~459 after inventory unwound (218) |
| Q CFO/PAT 5y (question) | WATCH | CFO/EBITDA >= 78% in 8 of 10 years; FY22 58%, FY26 -26% (screener) |
| Q negative FCF (question) | WATCH | FY26 FCF -96 (first negative in 10 years; screener); seasonal inventory, reversed by Sep-2026 |
| Q other-income share | WATCH | FY26 other income 60.77 vs PBT before exceptionals 148.27 (41%); TTM ~38 vs ~158 (24%) - treasury on net cash, valued separately (L44) |

### 4.2 Stage 3: signals
- **Earnings-surprise (PEAD):** SUE quintile 3 (event 2026-10-29). Avoid flag not active. Rule L19: bottom two quintiles = avoid/exit for ≥63 trading days.
- **Survival cap (v1.3):** clear: pledge 0% of promoter holding and interest cover 5.89x are inside the limits (> 25% / < 1.5x).
- **Promise credibility:** 37% absolute (hand promise ledger (research_notes/Deep dives/SYMPHONY_promises/, 29 rows from 15 call transcripts Jul-2022..Nov-2026 + 2 filings; every quote page-matched), n=19). **No peer base rate → not usable as a signal (L18).** Resolved 19: delivered 7, partly 6, missed 6 -> 0.37 strict (0.53 with partly as half). Australia/overseas turnaround promises 0 of 5 kept; operational/India/treasury promises 7 of 14 delivered, 6 partly. Descriptive only (L71: past delivery did not predict future delivery; absolute credibility on 10-40 promises gets no weight).

| Detector alert | Date | Detail | Severity |
|---|---|---|---|
| Capital to Australia after a dissent vote | 2026-06-04 | AGM 2025 s.186 limit increase: 6.57% against headline, 34.5% against net of promoter votes, institutions 43.35% against. Then A$25m (~Rs 165 cr, 27-Mar-2026) to CHPL to prepay the acquisition loan, and A$7.6m (~Rs 52 cr, 04-Jun-2026) to CTPL for BUSA + IPRs, approved at the same 15-May-2026 meeting that declared 'no further capital allocation' to Australia | med |
| Australia write-offs | 2026-05-15 | FY26 goodwill 173.09 + PPE/intangibles 35.47 (consolidated); standalone CHPL investment impaired 298 (FY26) + 50.15 (FY25); divestment explored 12-Apr-2025, rolled back 28-Jan-2026 | med |
| Group CEO exit | 2026-03-27 | Whole-time director and Group CEO Amit Kumar resigned effective 27-Mar-2026 (pay Rs 316.72 lakh FY26) | low |
| Founder gift to employees | 2026-09-07 | Achal Bakeri gifts ~3.43 lakh shares (0.5%) to employees' families over 4 years; not dilutive | low |
| Land sale one-off | 2026-10-30 | Bodakdev land sold for Rs 27 cr vs book 5.68: ~Rs 21.3 cr pre-tax one-off gain in Q3 FY27 (strip from core, L44) | low |

### 4.3 Stage 4: deep-dive soft flags and override log
| Soft flag | Status | What changes my mind | Review |
|---|---|---|---|
| Flat decade EPS at a premium multiple: FY17 23.77 -> FY25 30.94 (3.3%/yr), FY26 -20.54; still ~30x TTM adjusted, 22x normalised | OPEN | Two consecutive years of adjusted EPS >= 30 without a record summer | 2028-08-31 |
| Weather dependence: India summer coolers make ~90-95% of operating profit; summers 2025 and 2026 both called mild by management | OPEN | BISP EBITDA margin >= 12% for a full year | 2027-08-31 |
| Capital allocation outside the core: Australia (standalone write-offs ~Rs 348 cr; A$32.6m more in 2026), buybacks at 3.8-4.8x today's price, new categories (ACs, BLDC fans) in crowded markets | OPEN | Australia breakeven at PBT for FY28 with no new capital | 2028-08-31 |
| Minority voice: s.186 limit raised over 34.5% non-promoter dissent (AGM 2025) and then used for Australia | OPEN | - | 2027-09-30 |
| Gross-margin pass-through: 'entire price increase' from 1-Jul-2026 promised; Q2 FY27 standalone gross margin -2.3 pp | WATCH | Standalone gross margin back to >= 48% in H2 FY27 | 2027-05-31 |
| Other income ~24-41% of PBT; treasury Rs 468 cr | WATCH | - | 2027-11-30 |

**Open soft flags: 4** (4 from the deep dive), plus 2 dated watch item(s). Rule: ≥3 open soft flags means no position without a written variant view.

Override log (a management explanation alone never clears a flag; L10, L12):

| Date | Flag | Decision | Why (external evidence) |
|---|---|---|---|
| 2026-12-04 | Survival cap core-asset threat (v1.4) | not set | L40: no licence/lease/administered price is a core asset; BIS/BEE rules and import duties are cost factors only. |
| 2026-12-04 | Both-flags balance-sheet question (L39 addendum) | not triggered | Pledge 0%. ICR FY26 5.89x (solvency_screen, FY) and ~10x TTM; net cash. S3/S4 fired on FY26 (seasonal inventory) and are noted as soft flags. |
| 2026-12-04 | L44 core EPS | done | TTM reported -19.67 (impairments); adjusted ~17.2 (30x); core ex other income ~13.1 (40x); normalised 23.5 (22.3x) incl. treasury, 19.6 ex treasury. Q3 FY27 land gain to be stripped. |
| 2026-12-04 | L68 basis check | both normalised | nopat_margin_basis and base.eps_basis both 'normalised' (revenue 1,350, OPM 15.5%); no basis warning. |
| 2026-12-04 | L61 order | broken (deviation) | Pi down 04/05-Dec; agy did not read first; no agy job queued; cloud-only dive. |
| 2026-12-04 | Credibility | descriptive only (L71) | 0.37 strict (n=19), absolute, no peer median: not used as a signal. |

## 5. Probabilities (5 years), with base rates alongside
| Event | Model (worksheet) | Base rate | Model ÷ base | Anchored (w=0.50 on base) |
|---|---|---|---|---|
| P(≥3x in 5 yrs) | 10% | 21.3% [95% CI 14.1%–28.7%] | 0.49x | not anchored |
| P(≤0.5x in 5 yrs) | 9% | 11.3% [95% CI 7.0%–16.1%] | 0.80x | 10.1% |
| P(blow-up) | 3% | 15.4% [95% CI 10.2%–21.4%] | 0.20x | 9.2% |

**Outside-view anchoring (v1.2, L36):** anchored P = 0.50 × base rate + 0.50 × model for P(≤0.5x) and P(blow-up) (weight: stated). The expected-value gate and Kelly use the anchored tails; the paper calls keep the raw model probability (with the anchored one alongside), so Brier scoring can tell which was better. This is a calibration safeguard, not a change to the hurdle. The default weight is 0.5; a lower weight needs a written evidence note, never below 0.25.

Base-rate class: **India non-financial, mcap Rs 1,000-20,000 cr at T, 5 yrs from 30-Sep-2016 and 30-Sep-2018 (survivorship-free, dead firms included, stratum-weighted)** (n=208, 5-yr horizon). Source: research_notes/Backtests/base_rates_5y.md; tools/backtests/base_rates_5y/build.py on research_notes/Backtests/solvency_india_outputs/panel.csv (= hard_filters_india_v2_outputs/panel_v2.csv, same 489 rows); outputs research_notes/Backtests/base_rates_5y_outputs/results.json. Caveats: n=208 company-snapshots (54 distress-census D, 153 live L at weight 5.63, 1 delisted-other X at 4.26); 95% CIs (company bootstrap within stratum): P(>=3x) 14.1-28.7%, P(<=0.5x) 7.0-16.1%, P(blow-up) 10.2-21.4%. Two start dates only, and they disagree (2016: >=3x 16%, blow-up 21%; 2018: 26%, 10%). Price return only (no dividends, ~1%/yr). Blow-up = close <=0.2x the close at T, liquidation or compulsory delisting (no fraud field). Remaining survivorship leak toward FEWER failures (IBBI firms renamed/merged and 221 IBBI rows without identifiers missing; voluntary/merger delistings X under-covered). A survivors-only sample from the same frame says P(<=0.5x) 7% instead of 11%.
Blow-up = Close falls >= 80% below the entry price at any point within the horizon, OR delisting/insolvency/suspension, OR a regulator or auditor finding of fraud or misstatement. No class above can measure this yet (survivor samples).

Model probabilities come from the scenario multiples with lognormal dispersion σ=0.33 (worksheet block b). They are only as good as the scenario inputs.

> **Departure from the outside view:** P(≥3x in 5 yrs) is 0.49x the base rate; P(blow-up) is 0.20x the base rate. A model this far from the base rate (either way) is a claim of knowledge the reference class lacks: justify it in §2 (variant view) or by a known bias of the class (see caveats), or pull the probabilities toward the base rate.

## 6. Expected value
| EV of 5-yr multiple | EV CAGR | Median multiple | Hurdle (index 12%/yr) | Prob-weighted DCF value | Bear downside |
|---|---|---|---|---|---|
| 1.52x | 8.7% | 1.37x | 1.76x | 253.9 (-52%) | -68% |

Two views on purpose: the 5-year multiple uses the exit P/E each scenario states (how the market might pay); the DCF value uses this worksheet's cost of equity (what the cash flows justify). When they disagree, the card says so; the gap itself is information.

**Anchored EV (v1.2, used by the gate):** 1.53x (raw model 1.52x). Tails reweighted to P(blow-up) 9.2% and P(≤0.5x) 10.1%; the rest of the distribution is scaled in proportion, its shape kept.

## 7. Position size (written rule)
| Sizing step | Value |
|---|---|
| Full Kelly f* (5-yr bet vs index hurdle, anchored outcomes; raw model 0.0%) | 0.0% |
| × Kelly fraction 0.25 | 0.0% |
| Cap: max % at cost (satellite tier) | 4.0% |
| Cap: liquidity (10% of ADV × 5 days ÷ portfolio) | 169.0% |
| Rule size before gates = min(fractional Kelly, caps) | 0.0% |
| **Size after gates** (blocked by: Expected value vs hurdle) | **0.0%** |

Written rule: size = min(Kelly fraction × f*, tier cap at cost, liquidity cap); any blocking gate → 0. f* maximises E[ln(1 + f·(M/H − 1))] over the scenario outcomes (each scenario spread by 5-point Gauss-Hermite on the same σ, blow-up as a point mass), with H = the index hurdle multiple. Fractional Kelly because the inputs are opinions (strategy:thorp-kelly); tier caps from strategy:position-sizing (max 5% at cost, satellites 3.5–4%, speculative 1–3%).

## 8. Kill criteria (each one dated and checkable)
| # | Kill if… | Measured by | Check by |
|---|---|---|---|
| 1 | Any new equity, loan or guarantee to the Australian subsidiaries beyond regulatory minimums | NSE/BSE Reg-30; AR related-party note | 2028-03-31 |
| 2 | A new acquisition outside India above Rs 100 cr | Reg-30 | 2028-03-31 |
| 3 | Standalone EBITDA margin below 12% in a normal summer year (FY28) | results / media release | 2028-05-31 |
| 4 | Statutory auditor resigns or a modified opinion | Reg-30; AR | 2028-03-31 |

## 9. Pre-mortem ("it is 2031 and this went badly; why?")
1. The franchise stayed flat: coolers lost share to cheap ACs and BLDC fans as AC prices fell, summers were average, EPS stayed at Rs 18-24 and the market moved the P/E from 25-30x to 18x - the stock was where it started five years later, plus a 2% dividend yield.
2. BISP ate the India profit: new categories (ACs, fans) needed price-led entry and service costs, Australia needed 'regulatory' funding again, and consolidated OPM stayed at 11-13%.
3. Capital went out at the wrong price again: another overseas deal or buyback at a high multiple, approved over minority dissent.

## 10. Gate log (how the rule output was reached)
| Gate | Result | Blocks size? |
|---|---|---|
| Stage 2 hard filters | passed (7 rules) | no |
| Stage 3 PEAD avoid flag | clear | no |
| Stage 3 survival cap | clear | no |
| Stage 4 soft flags | 4 open, variant view written | no |
| Expected value vs hurdle | EV 1.53x anchored (raw 1.52x) vs hurdle 1.76x → below hurdle → size 0 | yes |

---
*Research, not SEBI-registered advice. Every probability on this card is also written as a dated paper call so it is scored later (Brier vs base rate). Template: `tools/decision/decision_card.md`; generator: `tools/decision/decision_card.py`.*

