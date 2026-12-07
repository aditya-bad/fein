# JK Paper Ltd (NSE: JKPAPER; BSE 532162) — LIVE deep dive #12 (method test, protocol v1.5, stages 2→7; first Forest Materials / paper draw; first cloud-only dive since L61)

**Date:** 2026-12-04 (price date 04-Dec-2026) · **Analyst:** Claude (cloud) · **Status:** live (not practice). Its paper calls are scored.
**Purpose:** test the deep-dive method on a company **drawn at random**. Test material (L9, L21): **no buy/sell verdict**.
Outputs: decision card v1.5 and dated probabilistic calls, scored later against naive base rates.
**Roadmap:** stage 2 (filters) → 3 (signals) → 4 (deep dive) → 5 (valuation) → 6 (decision) → 7 (scoreboard). New in this dive:
(a) the first **cycle-LOW** draw valued from a normalised start (CHENNPETRO was a peak) — the worksheet v1.4 `eps_path` and `capex_step` used as designed;
(b) a **related-party composite scheme** read to the valuation report (who got the 7% new shares and for what);
(c) the first dive done **without agy reading first** (deviation below). It unlocks: a paper-sector row in `sector_sensitivity.md`, a scheme-fairness
check (L70) and a non-blind agy comparison later. Research, not SEBI-registered advice.

> **DEVIATION (recorded before any work, L61):** Pi down 04/05-Dec; agy did not read first; L61 order broken for dd12; agy jobs stay queued and will be
> scored afterwards as a non-blind second opinion (`second-opinion-jkpaper-2026-12`, `promises-jkpaper-2026-12` — not deleted). Step 0 and step 3 of
> `JKPAPER_plan.md` skipped; step 5 (promise ledger) built by hand from public documents (§8). **NSE was not accessed from the cloud** (403; no workaround):
> all documents come from BSE (api.bseindia.com / bseindia.com AttachLive/AttachHis), jkpaper.com and news; NSE-only items (pledge API, transcript list) come
> from the Pi's selection run of 03-Dec-2026 (`JKPAPER_selection/pi_nse_checks/`).

Source tags:
- `[AR26 p.N]` Annual Report FY2025-26, **revised** version (BSE 12-Aug-2026, 4.0 MB, 305 PDF pages). Page refs are PDF pages of the revised file. The original
  (BSE 06-Aug-2026, 9.7 MB, 293 pages) was diffed against it (§6.4). `[AR25]`, `[AR24]`, `[AR23]` earlier ARs (BSE).
- `[Q2R]`, `[Q2PR]` Q2 FY27 results (with balance sheet) and press release (BSE 02-Nov-2026); `[Q1PR]` Q1 FY27 press release (27-Jul-2026); `[Q3PR26]` Q3 FY26 press release (05-Feb-2026).
- `[SCH]` Composite scheme: shareholder-meeting notice (Sep-2025, 860 pp, annexures scanned — read as page images; notice PDF page = printed page + 6) incl.
  BDO Valuation report (Dec-2024) and projections; NCLT Ahmedabad order (03-Feb-2026); effective date (15-Mar-2026); allotment (20-Mar-2026); SAST (24-Mar-2026).
- `[TR yy]` earnings-call transcripts from jkpaper.com / BSE: May-2022, Aug-2022, May-2023, May-2024 (the last one held). `[IP yy]` investor presentations.
- `[BSE]` Reg-30 filings 2024-2026 (≈60 read); AGM scrutiniser reports (03-Sep-2026, 02-Sep-2025); CRISIL letter (15/16-Sep-2026).
- `[SCR]` screener.in consolidated page (04-Dec-2026; 10-yr P&L, quarters, balance sheet, prices). `[YH]` Yahoo v8 chart (closes, dividends, volatility, ADV).
- `[EST]` my estimate, method shown. `[unverified]` = single source, not checked this session.

Money in ₹ crore. Two sources for P&L lines: Q1/Q2 FY27 PAT in [Q1PR]/[Q2PR] (136.27 / 103.04 incl. associates) = [SCR] (136 / 103); FY26 PAT 273.50 [AR26 p.248] = [SCR] 274.
Q3 FY26 differs: [Q3PR26] 27.40 vs [SCR] 24 (NCI/associate split, not resolved — single-source flag on that quarter).
**Price:** latest available close **04-Dec-2026 Rs 357.00** ([YH] regularMarketTime 15:29:59 IST = [SCR] "Current Price 357"; BSE LTP 356.60). Frame close 02-Dec-2026 Rs 354.20.

---

## 0. Selection (full log in `JKPAPER_selection/`)
Seed 20261209; sector rule picked **Forest Materials** (14 uncovered map sectors); JKPAPER was **walk #3** after 2 skips (ANDHRAPAP: 0 earnings-call transcripts;
SESHAPAPER: 3 AGM transcripts only). Mcap Rs 6,422 cr at the frame close. Checks a–e passed; **S3 fired**; Q2 FY27 SUE +0.23 → **quintile 3** (event 02-Nov-2026).
The Mar-2026 scheme merged already-consolidated subsidiaries → consolidated history comparable (L53); the 7% share issue is a real per-share dilution.

## 0b. Rule zero: edge before depth
**Sector sensitivity:** no paper row existed → written in this dive (`sector_sensitivity.md`, Forest Materials row, paper entry): drivers = imported pulp and
domestic wood/bamboo prices (unhedged), imports of W&P paper and board (ASEAN FTA, China) vs MIP/anti-dumping, coal/energy, INR, government textbook/notebook
demand. Macro (`research_notes/Macro/snapshot_2026-11.md`): **USD/INR 92.49 (25-Nov-2026)**, **CPI 6.09% (Oct-2026)**, **repo 6.00% after +50 bp on 04-Dec-2026**
(memdb event, 04-Dec), Nifty 50 P/E 21.03 (25-Nov-2026). Rate hikes matter here: ICR is 2.6–3.1x.

1. **What the market knows.** A branded copier/W&P paper leader whose earnings fell 77% from FY23 to FY26 (PAT 1,208 → 274 [SCR]) on imports and wood costs,
   which bought out its promoters' share of Sirpur via a scheme, started a pulp plant late, and keeps buying packaging and vet-health companies. Price 633.75
   (02-Jul-2024 peak) → 306.40 (30-Mar-2026 low) → 357.00 [YH]. **Consensus (L47): none** — `consensus.py JKPAPER.NS` returned "ERROR None" (04-Dec-2026). memdb
   had nothing on JKPAPER before this dive. Calls stopped after May-2024 (§6.3), so there is no current guidance — the company's own words end there.
2. **The variable that matters:** the through-cycle EBITDA margin per tonne once imports are capped (MIP) and BCTMP saves pulp — 13–14% now, 22% 10-yr average,
   31% at the FY23 peak. Each 1 pp ≈ Rs 75 cr EBITDA ≈ **Rs 3.1/share EPS**.
3. **Layers:** L2 (normalisation), L3 (capex/acquisition ROIIC), L5 (scheme, pay, votes), L8. Honest limit: we have no edge on paper prices; any edge is in reading
   how much of the cycle reaches minorities after capital allocation and related-party terms.

---

## 1. S2 checklist (disqualifiers v3; every rule dated)
| Rule | Status | Evidence (source, date) |
|---|---|---|
| H1a fake cash | **pass** | Mar-2026 cash 157.29 + other bank 22.02 + current investments 400.52 vs borrowings 2,436.25 `[AR26 p.247]`; Sep-2026 cash 60.39 + 15.85 + current investments 728.71 vs borrowings 2,371.35 `[Q2R]`. Finance cost 225.34 on avg debt ~2,200 |
| H1b implausible economics | **pass** | OPM 13–31% FY17–26 moves with the cycle `[SCR]`; FY26 sales volume 8.19 lakh t (FY25 8.06) `[AR26 p.100]` |
| H1c unverifiable profits | **pass** | Audited; CRISIL AA/Stable + A1+ (15-Sep-2026) and Ind-Ra AA/Stable `[BSE; Q3PR26]` |
| H2 auditor | **pass (EoM)** | Lodha & Co LLP (partner Gaurav Lodha): unmodified FY26 standalone + consolidated; **EoM on Note 46** (scheme restatement of comparatives); KAM: revenue discounts/rebates (Rs 492.90 cr); **audit-trail exception** (Note 44, report para 2(h)(vi)); ETVL figures audited by other auditors `[AR26]`. All three "Change in Auditors" filings are **secretarial** auditors (§6.3) |
| H3 rating | **pass** | CRISIL AA/Stable / A1+ reaffirmed 15-Sep-2026 (bank lines Rs 3,280.50 cr; NCDs 300/50/285/125; CP 250; FD 100) `[BSE 16-Sep-2026]` |
| H4 pump | **pass** | Main board; 6-month median ADV Rs 10.7 cr `[YH]` |
| H5 RPT leakage | **pass (value-transfer watch)** | No cash leakage that fails the rule; the scheme (§6.1), pay (§6.3) and a Rs 133 cr body-corporate loan (§6.5) are soft flags |
| Exit triggers | **none** | Results on time (Q2 FY27 02-Nov-2026) |
| G pledge | **clear** | Promoter 52.94%, pledged 0% (SHP 30-Sep-2026; NSE data via the Pi 03-Dec-2026). Dec-2026 intra-promoter transfer to YPL Trading (§6.5) |
| G accounting trouble | **watch** | Revised AR = layout fix (§6.4); audit-trail exception; Q3 FY26 PAT 27.40 vs 24 unexplained |
| G dilution | **fired** | +1,19,16,427 shares (+7.0%) to promoter entities, 20-Mar-2026 (§6.1) |
| G solvency | **watch (S3)** | solvency_screen FY26 not red; **S3 fired** (short-term borrowings 1,003.81 > cash 179.31 + 0.5 × CFO 773); ICR FY26 **2.62x**; **TTM 3.1x** (EBIT ex OI 626 / finance 201) |
| Q CFO/PAT | **clear** | FY26 CFO 773 vs PAT 273.5 `[SCR]` |
| Q other income | **watch** | TTM 52 = 11% of PBT 477; treasury income on Rs 729 cr of current investments held alongside Rs 899 cr of short-term debt `[Q2R]` |

**Survival / both-flags (L39) — period stated (L64).** Pledge 0%. ICR **FY26 2.62x** (solvency_screen, FY) and **TTM 3.1x** — both above the 1.5x flag; no flip.
S3 fired on FY26: current borrowings doubled (475.41 → 1,003.81) "for BCTMP" `[AR26 p.247]`; by Sep-2026 they were 898.74 vs cash + liquid funds 805 `[Q2R]`.
Debt: 2,436 Mar-2026 (screener shows 2,578 incl. leases/other) vs 1,885 FY25 and 3,137 FY22 `[SCR]`. With repo now 6.00% (+50 bp), each 100 bp on ~Rs 2,400 cr
of mostly floating debt ≈ Rs 24 cr ≈ Rs 1/share [EST].

**Stage-3 signals.** PEAD: SUE +0.23 → **quintile 3** (02-Nov-2026), not in the avoid window. Credibility: **0.43 (30/69 resolved; 2/5)** from the full ledger in JKPAPER_promises/ — §8.

---

## 2. Map (L1)
- **What it sells.** Uncoated W&P/copier paper (JK Copier, JK Easy Copier, Cedar), coated paper, packaging board (Songadh 1.7 lakh t machine, Jan-2022) and
  corrugated boxes; total ~7.6 lakh t paper & board capacity `[TR May-22: 761,000 t]` + Sirpur. "Others" segment (Quadragen Vethealth, animal health) Rs 192 cr
  revenue FY26 `[AR26 p.284]`.
- **Segments FY26** `[AR26 Note 39 p.284]`: Paper & Packaging revenue 6,890.28, PBIT 519.17, net capital employed 5,151.61 (**10.1% pre-tax**); Others 192.17 /
  27.95 / 634.81 (4.4%). Group 7,076.03 / 547.12 / 5,786.42 (**9.5%**; FY25 10.7%). Capex 544.52 (FY25 214.90).
- **Plants.** Rayagada (Odisha, JKPM), Songadh (Gujarat, CPM; BCTMP since 30-Jun-2026), Sirpur (Telangana, acquired via IBC 2018, 1,36,000 tpa; WOS since 15-Mar-2026).
- **Wood.** Hardwood + bamboo 10.18 lakh t costing Rs 1,472 cr (~Rs 14,460/t) = ~51% of raw-material cost; **no commodity hedges** `[AR26 p.127]`. Plantations
  via farm forestry; 40,000–45,000 acres "good enough" `[TR Aug-22]`.
- **Government inputs (L40 table).**

| Input | Who sets it | Status 04-Dec-2026 | Effect |
|---|---|---|---|
| Minimum import price (MIP) on W&P paper | DGFT | introduced mid-FY26; imports ~30,000 tpm in H1 FY26 then down ~50% `[AR26 p.93, p.98]`; notification date not verified | margin support; can lapse |
| Anti-dumping on board | DGTR | company lobbying `[AR26 p.98]`; not in force (to our knowledge) | upside option |
| GST 2.0 rates | GST Council | inverted duty structure mentioned `[AR26 p.100]` | working-capital cost |
| Import monitoring (2022) | Commerce Ministry | from 01-Oct-2022 `[TR Aug-22]` | historical |
| State incentives (Sirpur, Telangana) | State | Sirpur EBITDA ~30% incl. incentive, 22–23% ex `[TR May-24]` | ~7–8 pp of Sirpur margin depends on it |
| Forest-produce / bamboo supply | State forest corporations; Odisha bamboo policy in consultation (Nov-2026 news) | open | wood cost |

## 3. Financials re-derived (L2) `[AR26 p.247–248; SCR; Q2R]`
| | FY23 | FY24 | FY25 | FY26 | TTM Sep-26 |
|---|---|---|---|---|---|
| Revenue | 6,437 | 6,659 | 6,662 | 7,076 | 7,509 |
| OPM | 31% | 24% | 14% | 13% (EBITDA 984.11 incl. OI) | 13.7% |
| PAT | 1,208 | 1,133 | 410 | 273.5 | 353 |
| EPS (reported count) | 70.59 | 66.22 | 24.13 (22.55 restated) | 14.66 | 19.08 |
| FCF | 1,552 | 1,140 | — | 282 | — |
| Borrowings | — | — | 1,885 | 2,436 (AR) / 2,578 (SCR) | 2,371 |

FY26 detail `[AR26 p.247–248]`: revenue from operations 7,076.03 (after discounts 492.90); materials 4,436.53, employees 696.44, other expenses 1,083.73, finance
225.34, D&A 376.93; PBT before exceptional 381.84; **exceptional 17.36 (New Labour Code)**; PAT 273.50 (owners 265.84). Equity 5,520.53; NCI 265.89; goodwill
459.34; intangibles 437.43 (packaging/vet-health acquisitions); deposits with government 161.13 (from 5.54); loans 198.00 (from 22). Standalone: PAT 241.02,
**ROE 4.92%, ROCE 7.22%**, D/E 0.42, DSCR 1.27, current ratio 1.19 (from 1.67).

Post-AR filings (L64): **Q1 FY27** turnover 1,998.67, EBITDA 320.90, PAT 136.27; BCTMP in commercial production from 30-Jun-2026 `[Q1PR]`. **Q2 FY27** turnover
2,053.69, EBITDA 300.86, PBT 143.72, PAT 102.10 (103.04 incl. associates); **H1** turnover 4,052.36, EBITDA 621.76, PAT 237.76 `[Q2PR]`. Sep-2026 balance sheet:
CWIP 419.55 → 83.01 (BCTMP capitalised), current investments 400.52 → 728.71, inventories 1,348 → 1,172, NCI 265.89 → 208.28 (Radhesham buyout) `[Q2R]`.

**Core vs trailing (L44).** TTM EPS 19.08 includes other income 52 and a labour-code charge 17.36 → **core EPS 17.65**. Trailing P/E **18.7x**, core **20.2x**.

### 3b. Paper-cycle normalisation (cyclicals rule, L38/L68)
10-yr consolidated EPS restated to 18.13 cr shares (FY17–FY25 × 16.94/18.13) `[SCR; AR26 Note 47]`: 10.30, 13.87, 22.39, 24.92, 13.23, 29.92, **65.95, 61.87**,
22.54, 14.66 → **average 28.0**; ex the FY23–24 boom **19.0**. OPM FY17–FY26: 20/22/27/28/20/25/31/24/14/13% → average 22.4%, median 23%.
**Normalised start: 18% EBITDA margin** on TTM revenue 7,509 = 1,352; D&A ~410; EBIT 942; interest ~200; PAT ~557; NCI ~7 → **EPS ~30**. Why below the 22% average:
management called FY23's 35–40% an outlier `[TR May-23]`; wood cost +30–35% in FY24 `[TR May-24]` and unhedged; imports; lower-margin packaging/vet mix. BCTMP
adds ~Rs 115–170 cr/yr at full use (~1.5–2.3 pp; §4).

| Basis | EPS | P/E at 357 |
|---|---|---|
| Trailing (TTM) | 19.08 | **18.7x** |
| Core (ex OI, ex exceptional) | 17.65 | **20.2x** |
| Normalised (18% EBITDA) | ~30 | **11.8x** |
| 10-yr average (restated) | 28.0 | 12.8x |
| Boom (FY23-type, ~30% OPM) | ~68 [EST] | 5.3x |

Sensitivity: 16% → EPS 24 (14.8x); 20% → 36.5 (9.8x); 22% → 42.7 (8.4x); 13% (TTM) → 14.8. **Peak-cycle test:** not a peak — a trough draw. But the market
already prices recovery: own FY-end P/Es on reported EPS were 8.6/9.1/6.0/2.8/10.6/9.5/5.4/4.9/12.9/20.9 (FY17–FY26) — high on trough EPS, low on boom EPS.
P/B 1.14x (book/share 312 at Sep-2026) against a through-cycle ROE ~10% [EST] below CoE 12.5%.

## 4. Unit economics, capex and acquisitions (L3) — ROIIC and payback two ways (L42)
| Project | Cost | Status | Promised return | Our ROIIC / payback |
|---|---|---|---|---|
| **BCTMP pulp, 125,000 ADMT, Songadh** | Rs ~650 cr (board 24-Jul-2023) | promised Q2 FY26 → Q4 FY26 (29-Sep-2025) → Q1 FY27 (30-Mar-2026); **commercial production 30-Jun-2026** `[BSE; Q1PR]` | "something around 15%"; $100–150/t saving vs bought pulp `[TR May-24]` | saving 125k × $100–150 × 92 = **Rs 115–173 cr pre-tax** at full use → post-tax 86–129 → **ROIIC 13–20%**; payback (a) simple pre-tax 3.8–5.7 yrs; (b) post-tax incl. ramp (60% yr1) ~6–8 yrs [EST] |
| **Hybrid RE 83 MW** | Rs ~500 cr (05-Feb-2026) | commissioning Q3 FY28 | not stated | ~254 GWh × ~Rs 3/kWh ≈ Rs 75 cr pre-tax [EST] → ROIIC ~11%; payback ~6.7 yrs pre-tax |
| **Packaging acquisitions** (Horizon, Securipax, Manipal → merged; Borkar 72% Jul-2025 → 87.36% Jun-2026, investment Rs 193.57 cr incl. Rs 60 cr subscription, FY24 turnover 393.20; Radhesham last 20% for Rs 44.02 cr Sep-2026, book 100.76) | ~Rs 800 cr by May-2024 `[TR May-24]` + ~240 since | integrated; not separately reported | "minimum 14% to 15% return on investment" `[TR May-24]` | not visible: group segment PBIT/CE 9.5%; goodwill 363 → 459 |
| **Quadragen Vethealth** (animal health) | book Rs 304.72 cr for 65%; +5.46% Nov-2026 → heading to ~72% `[BSE 04-Nov-2026]` | "Others" segment: PBIT 27.95 on CE 634.81 = **4.4%** `[AR26 p.284]` | — | below CoE |

**Group ROIIC.** FY25 → FY26: segment PBIT −50.5 on net CE +193 → negative (cycle). Through-cycle: capital employed roughly doubled since FY19 (Songadh board machine
Rs ~2,000 cr `[TR Aug-22]`, Sirpur, acquisitions) while normalised EBIT (~940) is ~1.4x FY19's ~700 [EST from SCR] → incremental return ~7–9% pre-tax [EST]. The
capex step for the worksheet is the RE project (Rs 27.6/share over 2 years, uplift ~2.5/share from year 3).

## 5. Cost drivers (L4), ranked (FY26 consolidated, % of revenue 7,076)
1. **Materials 4,436.53 (62.7%)** — wood/bamboo ~Rs 1,472 cr (~51% of RM), imported pulp (BCTMP now replaces part), chemicals. No hedges `[AR26 p.127]`.
2. **Other expenses 1,083.73 (15.3%)** — power & fuel (coal), freight. RE project targets power.
3. **Employees 696.44 (9.8%)** — incl. labour-code charge 17.36 (exceptional).
4. **D&A 376.93 (5.3%)** — rising (BCTMP from Q1 FY27: Q2 D&A 103).
5. **Finance 225.34 (3.2%)** — BCTMP interest expensed after capitalisation; rate hikes.

### 5b. Administered-price / trade calendar (L45)
| Date | Item | Source |
|---|---|---|
| 01-Oct-2022 | Paper import monitoring system | `[TR Aug-22]` |
| mid-FY26 (date not verified) | MIP on W&P paper imports; imports fell ~50% | `[AR26 p.93, p.98]` |
| open | Anti-dumping on board (company petitioning) | `[AR26 p.98]` |
| 2026 | GST 2.0 inverted duty | `[AR26 p.100]` |
| 04-Dec-2026 | RBI repo +50 bp to 6.00% | memdb event (04-Dec) |

## 6. Governance, ownership, related parties (L5)
### 6.1 The Mar-2026 composite scheme — who got the 7% and was it fair (L53, L42) `[SCH; BSE]`
**Timeline.** Board 13-Dec-2024 → shareholder/creditor meetings 02-Nov-2025 → NCLT Ahmedabad 03-Feb-2026 → effective 15-Mar-2026 → **allotment 20-Mar-2026 of
1,19,16,427 shares** (16.94 → 18.13 cr). JK Paper absorbed JKPL Utility Packaging, Securipax, Horizon Packs (wholly owned) and **Enviro Tech Ventures Ltd (ETVL)**;
ETVL's other undertaking was demerged to PSV Agro (renamed **Enviro Tech Ventures Pvt Ltd**, now an associate: 2,04,32,052 shares, Rs 32.68 cr). Sirpur became a WOS.

**Who got the shares.** BACL SAST (24-Mar-2026): essentially all to the **promoter group** — J.K. Credit & Finance Ltd **1,00,49,991** + Accurate Finman Services
Ltd ~18.66 lakh (scan ambiguous). Promoter 8,40,80,211 (**49.63%**) → 9,59,96,633 (**52.94%**), +3.31 pp, no open offer (scheme exemption). On 03-Dec-2026 these
shares (1,19,16,422) were moved again, inside the group, to **YPL Trading Pvt Ltd** (incorporated 2025) under an NCLT Chandigarh scheme effective 12-Oct-2026;
total promoter holding unchanged `[BSE SAST 03/04-Dec-2026]` — the news headline "promoter group shifts 6.57% stake" (04-Dec-2026) is confirmed and is not a sale.

**Why the promoters held ETVL value.** JK Paper owned 96.08% of ETVL's equity (20.43 mn shares), but promoter entities held **ETVL CCPS**: Series 1 30 lakh, Series 2
10 lakh, Series 3 23 lakh, Rs 100 face = **Rs 63 cr**. Swap per 10,000 ETVL instruments: equity 2,635 JK Paper shares; CCPS S1/S2 21,958; S3 12,668 → the CCPS
carried **~69% of ETVL's diluted economics** (65.66 mn diluted shares).

**Valuation (BDO Valuation, Mandar Gadkari, 13/27-Dec-2024; notice Annexure 29/30, printed p.790–794).** ETVL equity **Rs 813.37 cr** = EV 3.13 + Sirpur investment
1,055.03 + surplus 0.11 − ETVL's debt to JK Paper (RPS converted to a loan) 244.90 → Rs 123.9 per ETVL share; JK Paper share value **Rs 470.1** (market 12/13-Dec-2024
467.70 / 454.90). Without the RPS-to-loan conversion the equity ratio would have been 3,429 per 10,000 (794 more).

**Fairness read.** *Against the valuation report:* fair by construction — promoters' ~69% × 813 ≈ Rs 560 cr = 1.19 cr shares × 470.1. *Against what the promoters
paid:* Rs 63 cr of CCPS became shares worth **Rs 560 cr at the swap price / Rs 425 cr at Rs 357** — an ~8.9x / 6.7x on money put in around the 2018 Sirpur
acquisition [CCPS issue date and terms NOT seen — the fairness question sits there]. JK Paper's own capital in ETVL (equity + RPS) bore Sirpur's turnaround risk too.
*Accounting:* NCI 142.41 and the CCPS equity component 63.00 were eliminated; owners' equity fell 36.20; **book per share ~299 → ~279 (−7%) [EST]** `[AR26 Note 46/47]`.
*Vote (02-Nov-2025):* 99.66% for; public institutions 2,61,54,061 for / 0 against (88% turnout); non-institutions 1,29,21,924 for / 4,14,581 against → **1.05% against
net of promoter**. Minorities approved it; the cost to them is ~7% of book and ~3.3 pp of ownership.

**Projections inside the scheme (promise material, §8):** consolidated JKPL FY26 revenue 7,291.03 / EBITDA 1,204.76 (16.5%); FY27 7,633.68 / 1,497.12 (19.6%); FY28
7,928.98 / 1,588.42; FY29 8,070.57 / 1,660.98. Sirpur FY26 revenue 927.69 / EBITDA 168.41.

### 6.2 Vote results — dissent net of promoter votes (L42) `[AGM scrutiniser report, 02/03-Sep-2026]`
Promoter voted 95,996,633; non-promoter polled 40,870,259.
| Resolution | Against (non-promoter) | % against net of promoter |
|---|---|---|
| **CMD Harsh Pati Singhania re-appointment from 01-Jan-2027** (salary Rs 1 cr/month, range 0.9–1.4 cr; commission ≥2% of net profit; PLI; **may exceed 5% of net profits**; minimum remuneration in loss years) | 19,714,834 | **48.2%** (institutions 70.55% against) |
| Vinita Singhania (continuation past 75) | 7,710,441 | 18.9% |
| Neotia (ID re-appointment) | 6,691,520 | 16.4% |
| Amit Dalal (new ID) | 985,188 | 2.4% |
| Accounts, dividend | ~0 | ~0% |

### 6.3 Board, management exits, pay
- **ID resignation:** Anoop Seth (Audit Committee chairman; re-appointed for a 2nd term May-2025) resigned **27-Jul-2026**, "personal reasons", confirming no other
  material reason; **Amit Dalal** (MD, Tata Investment Corp) appointed the same day `[BSE 27-Jul-2026]`.
- **CS:** Pradeep Joshi (appointed 13-Dec-2024 after the previous CS resigned 04-Nov-2024) resigned eff. **26-Jun-2026**, "personal reasons… as was discussed earlier";
  Arvind Kumar from 01-Sep-2026 — **two CS exits in 20 months** `[BSE]`.
- **Secretarial auditor:** Namo Narain Agarwal (appointed May-2025 for 5 years) resigned by letter 08-May-2026 (health); replaced 18-May-2026 by Ronak Jhuthawat & Co
  (firm reg. P2025RJ104300 — registered 2025, Rajasthan), 5-year term approved at the AGM `[BSE]`.
- Other: Head-IT left 06-Mar-2026 (successor 18-May-2026); Gunjan Shah (ex-Bata MD) President (Paper) 12-Oct-2026 — a professional hire.
- **Pay:** KMP short-term benefits **Rs 44.95 cr** (FY25 49.98) = **18.6% of standalone PAT 241** `[AR26 p.222]`; CMD **598.24×** median employee `[AR26 p.150]`;
  advisory fees to promoter relatives Bharat Hari Singhania Rs 2.75 cr, Chaitanya Hari Singhania Rs 1.11 cr.
- **Calls stopped:** last earnings call 21-May-2024; jkpaper.com lists nothing later and BSE shows no analyst-meet intimations after May-2024 → no guidance for
  2.5 years (a disclosure choice, not a filing gap).

### 6.4 The revised FY26 AR (filed 12-Aug-2026, letter: "alignment error")
Text diff of original (06-Aug, 293 pp) vs revised (12-Aug, 305 pp): **4,898 numeric tokens in both; 2 differ** — 1,638.66 → 1,638.65 (p.188 → p.193) and 72.55 → 72.56
(p.211 → p.218); the extra 12 pages are headers and re-flow. **Verdict: a layout revision; no restatement.**

### 6.5 Related parties, legal tails, other items `[AR26]`
- Purchases from Sirpur Rs 814.38 cr (AOC-2 831.18) — now intra-group. Sirpur bought ~Rs 60 cr of shares in **Bengal & Assam** (promoter holdco) as a "treasury
  investment… from the open market" `[TR May-24]` — minority cash in a promoter-group listed company.
- **Loan to a body corporate Rs 133 cr** (standalone, new in FY26); consolidated loans 22 → 198 → 272 (Sep-2026). Counterparty not identified in what we read — open.
- Contingent liabilities 23.44 (excise/GST 14.50, VAT 1.28, other 7.66) = **0.4% of net worth**; capital commitments 99.75 `[AR26 p.285]`. Tax demands: GST Rs 2.54 cr
  (Dec-2025), Rs 2.54 cr (Sep-2026); IT appeal order 27-Mar-2026 `[BSE]`. Myanmar plantation JCE: Rs 15.38 cr provided of 22.59 `[AR26 p.285]`.
- NCDs up to Rs 500 cr approved 28-Jul-2025.

### 6.6 News (run 04-Dec-2026, `tools/news/news.py --tickers JKPAPER --since 30d`; JKPAPER added to `watchlist.csv`) and L50 verification
| Date | Item | Verified? |
|---|---|---|
| 04-Dec-2026 | "Promoter group shifts 6.57% stake to YPL Trading via scheme" | **yes** — BSE SAST 03-Dec-2026 (YPL Trading letter): intra-group, no change in total |
| 20-Nov-2026 | "Q2 FY27 PAT up 32.31% to Rs 103.04 cr" | yes — [Q2PR] 103.04 |
| 21-Nov-2026 | Odisha bamboo policy consultations | context (wood supply); not company-specific |
| 20–23 Nov-2026 | "near 52-week high", "massive upside" listicles | noise (52-wk high close was 430.60 on 18-Sep-2026; price 357) |

## 7. Override table (L7)
| Date | Flag | Decision | Why |
|---|---|---|---|
| 04-Dec-2026 | L61 order | broken (deviation) | Pi down; cloud-only; agy scored later as non-blind |
| 04-Dec-2026 | Survival core-asset threat | not set | no government input expired/withdrawn; MIP is a support, not a licence |
| 04-Dec-2026 | Both-flags (L39) | not triggered | pledge 0; ICR 2.62x FY / 3.1x TTM |
| 04-Dec-2026 | L44 core EPS | done | core P/E 20.2x vs trailing 18.7x; normalised 11.8x binding |
| 04-Dec-2026 | L68 basis | both normalised | no basis warning |
| 04-Dec-2026 | Anchoring warning on P(≤0.5x) | raw tail kept as honest number | raw 15% vs class 11.3%: the bear case is a trough that persists with rising debt (company-specific: S3, ICR 2.6x, continuing acquisitions) — size is 0 either way |

## 8. Promise credibility — **0.43 (n=69), credibility 2/5** (full ledger: `JKPAPER_promises/credibility.md`, landed 04-Dec)

**Full ledger (second agent, 04-Dec-2026):** 76 rows / 62 unique promises from 11 management Q&A documents (May-2018..May-2024), every quote
page-matched. Resolved 69: delivered 30, partly 14, missed 25 → **43%** (54% with partly as half); on-time 46%; 2018–21 statements 29%, 2022–24 54%.
Project dates 2 of 17 met (Songadh, Sirpur ~20 months late and ~2x the refurbishment budget, BCTMP 3 quarters late after four restatements);
every corrugated-box target missed (FY24 Rs 1,000–1,100 cr / EBITDA Rs 100–120 cr vs ~815 / ~80; margin floor 20% broken); restraint promises
broken (Rs 650 cr BCTMP approved two months after the "Rs 1,500 cr war chest before we do anything" remark). Existing-mill volume, utilisation and
debt promises kept. **Card use:** add 2–4 quarters to dates and 20–40% to project costs; treat new-business targets as ceilings. The card now
carries 0.43 (absolute only: no peer median → not a signal, L18); rerun 04-Dec: unchanged, size 0, EV 1.10x vs 1.76x.

The provisional hand count below is kept as a cross-check only (superseded).
Change of plan (coordinator, 04-Dec-2026): step 5 is built by a second agent in `research_notes/Deep dives/JKPAPER_promises/` (promises.csv +
credibility.md); its score replaces this section and the card's credibility input when it lands. The table below was drafted before that message
arrived; it is a **provisional cross-check only** and is not used in the card.
| # | Promise (date, source) | Outcome | Score |
|---|---|---|---|
| 1 | "no question of any additional CAPEX for at least 2-3 year for the volume" (Aug-2022, [TR Aug-22]) | no new paper machine; but BCTMP Rs 650 cr approved Jul-2023 and ~Rs 800 cr acquisitions by May-2024 | met (narrow) |
| 2 | "no major borrowing… more repayment to reduce the net debt" (Aug-2022) | borrowings 3,137 (FY22) → 1,885 (FY25) | met |
| 3 | "can't expect… a 35% or a 40% margin in time to come" (May-2023) | OPM FY24 24%, FY25 14% | met |
| 4 | BCTMP "operational by 2nd quarter of FY 2025-26" (24-Jul-2023, BSE) | 30-Jun-2026 | **missed** (~3 qtrs) |
| 5 | "coming year is likely to be tougher" (May-2024) | FY25 PAT 410 vs 1,133 | met |
| 6 | FY26 consolidated revenue 7,291.03 (scheme projection, Dec-2024) | 7,076.03 (−2.9%) | met (±5%) |
| 7 | FY26 consolidated EBITDA 1,204.76 (same) | 984.11 (−18%) | **missed** |
| 8 | BCTMP by Q4 FY26 (29-Sep-2025) | 30-Jun-2026 | **missed** |
| 9 | BCTMP by Q1 FY27 (30-Mar-2026) | 30-Jun-2026 | met |
| — | acquisitions ≥14–15% ROI; BCTMP ~15% ROI (May-2024) | not separately disclosed | unresolved |
| — | FY27 EBITDA 1,497.12 (scheme projection) | H1 621.76 → needs H2 875 | pending (call D) |

**Provisional count 6/9 = 0.67 (under-powered, n = 9 < 10, L49) — superseded by the full ledger above (0.43, n=69).** Pattern: direction and financial policy met; **dates and projected margins missed** (the scheme's FY26
EBITDA projection, made in Dec-2024 with 9 months of FY25 known, was 18% too high — and it is the projection the swap valuation rested on).

## 9. agy comparison (L61 scoring) — first pass 07-Dec-2026 (NON-BLIND)
agy did not read first (Pi down 04/05-Dec), so `second-opinion-jkpaper-2026-12` (Gemini 4 Neon High, 12.7 min; AR FY26 + 4 calls 2022–24) ran after this
file was public and is scored as a **non-blind** second opinion. Output: `research_notes/Antigravity/queue/second-opinion-jkpaper-2026-12/second_opinion.md`.

**P(3x in 5 yrs): agy 11% vs ours 2%, base 21.3%.** Both move down; agy needs FY31 PAT Rs 1,285–1,605 cr (above the FY23 peak) and still gives 11%,
which reads as anchoring on the base rate rather than on its own arithmetic. We keep 2%.

| agy point | vs this file |
|---|---|
| Earnings collapse despite record volume; ROCE 5.9% | agreed (§3–4) |
| Wood-cost / import pincer; MIP cut imports | agreed |
| Packaging/vet/defence M&A dilutes returns; goodwill + intangibles Rs 897 cr | agreed in substance; goodwill figure new to us — unverified |
| ETVL scheme dilution 7.03%, "no exchange ratio disclosed in the AR" | **disputed in part**: the ratio and BDO valuation are in the scheme notice (§6.1); agy only had the AR |
| CMD pay Rs 33.30 cr, NRC membership, re-appointment terms | agreed (§6.3, 48.2% vote) |
| Audit-trail exception incl. shared privileged credential | agreed; "shared credential" detail new — unverified |
| Sirpur holds B&A shares (Rs 42.87 cr) | agreed (§6.5) |
| Loan to body corporate 133 standalone / 183 consol, unnamed | agreed (§6.5, open) |
| **NEW: "excess provision written back" Rs 85.43 cr consol (FY25 80.00) inside other operating revenue, ~23% of PBT** | new to us — **VERIFIED 07-Dec** (Pi, `pi_verify.md`: Std Note 28 p.179 77.41/80.00, Consol Note 30 p.253 85.43/80.00; the AR never says which provisions) |
| **NEW: CARO vii(b) disputed income tax Rs 157.03 cr vs contingent liabilities 23.44 with income tax unquantified** | new to us; our §6.5 "0.4% of net worth" omits it — **VERIFIED 07-Dec** (CARO p.146: 65.56 AY20-21 ITAT + 91.47 AY23-24 CIT(A); Note 36 p.182 lists only 23.44 with income tax unquantified) |
| Plantation 90,239 acres vs MD&A 87,840 cumulative | new, immaterial |

Loan to body corporate also verified: 133.00 std / 183.00 consol, "general business purpose", borrower and rate never named; the extra 50 cr consolidated is unexplained.
**Effect on the card:** none — the card is frozen (v1.5) until after the season. Both NEW items verified: the write-back is recurring
(80 → 85), so it is a quality-of-earnings question (is it a standing over-accrual of rebates?), not a one-off; our normalised EPS 30 does not depend on it
being removed or kept. The tax dispute is ~2.8% of net worth — a soft flag, not a kill. Both go on the post-season soft-flag list (8 → 10 soft flags).
Promise ledger comparison (`promises-jkpaper-2026-12`, 07-Dec, NON-BLIND): agy extracted 61 items from the 4 calls it had (May-22, Aug-22,
May-23, May-24). Of our §8 ledger rows dated on those calls (35 of 76), agy has **33 by quote overlap ≥0.5, 34 counting JKP-37**, whose net-debt
promise agy quotes from the same answer. Missed: JKP-67 ("at an appropriate time … expand our footprint in packaging"), undated, which the prompt
told agy to skip as vague. The other 41 rows are from calls (2017–21) that were not in agy's docs.

## 10. Valuation, card and forward calls (L8)
**Worksheet** (`tools/valuation/live/JKPAPER_worksheet.md`, **v1.4**; normalised start EPS 30, NOPAT 9.4%; `eps_path` years 1–2 = 24/28 base, 18/17 bear, 28/36 bull;
`capex_step` RE Rs 13.8/share × 2 years, uplift 2.5 from year 3; both bases "normalised" → no basis warning). Scenarios (written before running): bear 30% / base
50% / bull 14% / blow-up 6% (×0.35). Results: base IRR **9.4%** vs CoE 12.5%; margin needed by year 10 for the price **18.1% NOPAT** (vs base 9.4%); scenario
5-yr multiples bear **0.61x** / base **1.27x** / bull **1.87x**; **EV 1.10x** (EV CAGR 2.0%); P(≥2x) 11%, **P(≥3x) 2%**, P(≤0.5x) 15%, P(blow-up) 6%.
Probability-weighted DCF Rs 151 (−58%): on a 12.5% CoE, a ~10%-ROIC business is worth less than book. Exit-bet table: at DCF-consistent P/Es EV 0.90x; at the own
median P/E (8.8) 0.83x.

**Our P(3x in 5 yrs), recorded before any calls:** **2%** (worksheet 1.8%; judgement 2–4%) vs the **21.3%** class base rate
(`thesis:forecast:CLAUDE:JKPAPER:p3x-5y-2026-12`). A 3x needs ~Rs 1,070 in 2031: EPS ~80 at 13x or ~70 + a boom at a non-boom multiple — the FY23 boom produced
EPS ~66 at a 5.4x P/E. agy's number: pending (non-blind).

**Card** (`tools/decision/live/JKPAPER_card.md`, **card v1.5**, code unchanged): **size 0** — EV **1.10x anchored (raw 1.10x)** vs hurdle **1.76x**. Gates: S2 7/7
pass; PEAD Q3 clear; survival clear (FY 2.62x / TTM 3.1x); 8 soft flags (6 open); credibility 0.43 (n=69, 2/5). P(≥3x) 1.8% vs 21.3%; P(≤0.5x) 15% vs 11.3%
(anchored 13.2%, the "anchoring lowered documented tails" warning fired — raw kept as the honest number, §7); P(blow-up) 6% vs 15.4% (anchored 10.7%).
**12 of 12 live cards are size 0.** This one fails because even a normalised recovery earns ~10% on capital at a 1.14x P/B — the cheapness is only on trough EPS
in reverse (trailing 18.7x looks expensive; normalised 11.8x looks fair; neither clears a 12% hurdle).

**Forward calls (live; tags paper-call, deepdive-generated, live, india, sector-paper; specs appended to `tools/scoreboard/specs.json`).**
Starting price = **latest available close 04-Dec-2026, Rs 357.00** (Nifty 500 24,066.25 the same day) [YH].
| id (thesis:paper-call:JKPAPER:…) | Claim | P | Base | Base reasoning | Resolver |
|---|---|---|---|---|---|
| q3fy27-net-profit-90cr-plus | Q3 FY27 consolidated PAT ≥ ₹90 cr | 0.55 | 0.67 | last 4 quarters 24 / 90 / 136 / 103 → 3/4 ≥ 90 → Laplace 4/6 | india_fin structured |
| fy27-net-profit-450cr-plus | FY27 consolidated PAT ≥ ₹450 cr (H2 ≥ ~212) | 0.50 | 0.50 | coin flip around our bottom-up ~450 (H1 238 + H2 ~210) | india_fin structured |
| fy28-net-profit-550cr-plus | FY28 consolidated PAT ≥ ₹550 cr (≈ normalised EPS 30) | 0.35 | 0.50 | coin flip; needs ~18% EBITDA margin | india_fin structured |
| beats-nifty500-to-sep27 | JKPAPER total return beats Nifty 500 from 04-Dec-2026 to 30-Sep-2027 | 0.45 | 0.50 | coin flip | price_relative structured |
| board-antidumping-by-sep27 | Final anti-dumping (or safeguard) duty on paperboard/W&P paper imports notified, or JK Paper discloses such a duty, by 30-Sep-2027 | 0.25 | 0.25 | [EST] petition stage; DGTR cases take ~12–18 months | doc_scan assisted |
| card 5y-ge3x / le0p5x / blowup | from the card | 0.018 / 0.15 / 0.06 | 0.213 / 0.113 / 0.154 | class base rates | human |
Reasoning: Q3 FY26 (24) had planned shutdowns and a labour-code charge; Q3 FY27 has BCTMP savings and the MIP but higher D&A/interest and the RE capex — a bit
better than a coin flip but below the naive 3-of-4. FY27 ≥ 450 needs H2 ≈ H1 less seasonality; the scheme projection (EBITDA 1,497) would give ~PAT 600+, but that
projection missed FY26 by 18%. FY28 ≥ 550 = our normalised year arriving on time: below a coin flip given the track record on dates.

## 11. What this run taught the method (lesson candidates)
1. **Related-party schemes: price the instrument, not the swap ratio (→ L70).** The swap was "fair" to the valuer's number and to the market price, yet Rs 63 cr of
   promoter CCPS became Rs 425–560 cr of listed shares and owners' book per share fell ~7%. Rule candidate: in any scheme that issues shares, list every instrument
   holder, what they paid and when, and what they receive at today's price; read the valuation report's annexure (here scanned, notice p.790–794).
2. **Projections inside schemes are scoreable promises.** BDO/management's FY26 EBITDA (1,204.76) missed by 18% within 15 months; the swap rested on it. Add scheme
   projections to the promise ledger by default.
3. **A cloud-only dive works for BSE-listed names** (≈60 BSE filings + 4 ARs + company site) — the NSE block cost us only the pledge API and the transcript list,
   which the Pi had already fetched. But we lost the blind second reader (L61) — record agy as non-blind when it lands.
4. **Trough draw, same answer:** 12/12 cards size 0. CHENNPETRO (peak) and JKPAPER (trough) both fail on normalised inputs because through-cycle ROIC ≈ or < CoE.
   Candidate check before a dive: through-cycle ROIC vs CoE as a cheap pre-filter for cyclicals.
5. **Calls that stop are a signal.** No call since May-2024 while the company did a related-party scheme, three acquisitions and a delayed project. Candidate detector:
   "no earnings call for ≥ 6 quarters while Reg-30 activity is high".
6. **Scanned annexures need page images** (no tesseract in the cloud): `pdftoppm -r 90` + reading images worked for 5 key pages of an 860-page notice.

## 12. Open items
- CCPS issue date, price and conversion terms (ETVL, ~2018): the fairness question (§6.1). Sirpur's shareholding pattern before the scheme.
- Counterparty of the Rs 133 cr body-corporate loan; loans 272 at Sep-2026.
- MIP notification date and expiry (DGFT); status of the board anti-dumping petition.
- Consensus (Pi retry: `consensus.py JKPAPER.NS` failed in the cloud); peer multiples (West Coast, TNPL, Andhra, Seshasayee) on normalised EPS.
- Q3 FY26 PAT 27.40 vs 24 reconciliation; FY23/FY24 sales volumes for a realisation-per-tonne series.
- agy outputs when the Pi is back: score as a non-blind second opinion (§9).
- Accurate Finman's exact allotment (scan ambiguous ~18.66 lakh); the Oct/Dec-2026 SAST chain (YPL Enterprises → YPL Trading).

## Sources
- BSE corporate filings (https://www.bseindia.com/xml-data/corpfiling/AttachLive/ or AttachHis/ + file): AR FY26 revised 5637adf3-f386-46c9-8063-bdebcc6b9ab8.pdf ;
  AR FY26 original c423f126-b843-4661-ba6f-ca9d2d1f5126.pdf ; AR FY25 780966ca-fc31-4245-a078-4036e0bab228.pdf ; AR FY24 68d88172-95f9-4a73-9e83-58099d4713f0.pdf ;
  Q2 FY27 results 30226112-c5c4-490a-924a-2e6220b6a67f.pdf ; Q1 FY27 results 0d8685c7-4ac4-4c95-9ad7-00351d9865cc.pdf ; FY26 results 8a6a3896-3f90-448b-82f4-200e39f98621.pdf ;
  Q3 FY26 results ac415d3a-24f1-448d-ab86-e8a3e503ea5a.pdf ; ID resignation d7558325-9354-4d92-88df-af251952f365.pdf ; CS resignation 9d1c75df-fda3-4336-8041-2637d2300b80.pdf ;
  AGM scrutiniser 91cd62e0-d847-400b-a0d5-9edf6b703478.pdf ; CRISIL 6b5ec586-2599-4105-8e22-e7bafaaa8efa.pdf ; allotment 5728d354-365c-4f85-bfce-867381e5e3f5.pdf ;
  scheme effective f0864276-2bef-4920-a569-b680aee26a36.pdf ; NCLT 05babdda-368b-41cc-aae7-99904c4920f2.pdf ; scheme 13-Dec-2024 d6d6cc84-a33c-4f0a-bc18-1172ae5051b9.pdf ;
  SAST 24-Mar-2026 26002C49_862F_4755_A7AE_BBDFF33AF344_180628.pdf ; SAST 14-Oct-2026 8A70AA26_B5A1_455C_8060_0E3C21F621F8_102411.pdf ;
  SAST 04-Dec-2026 0DAFE14B_1A29_487A_8259_DB59EF46C830_112355.pdf ; acquisitions f8f71be3-c27c-4e08-864a-dc8e2c80fcdd.pdf (Borkar), f0d63c71-ca1f-47eb-8960-9a5fe9251fc7.pdf,
  231f2d1c-ee4a-4050-a316-20d7ba3947f8.pdf (Radhesham), 6367213f-85e8-4fbc-8113-25e73765fe98.pdf (Quadragen); creditor/shareholder scrutiniser reports Nov-2025.
- Company site: https://www.jkpaper.com (investor section: transcripts 2018–2024, presentations).
- screener.in consolidated (04-Dec-2026); Yahoo v8 chart JKPAPER.NS, ^CRSLDX (04-Dec-2026).
- Pi NSE checks: `research_notes/Deep dives/JKPAPER_selection/pi_nse_checks/` (pledge, transcripts, AR list).
- News: Google News items via `tools/news/news.py` (04-Dec-2026), verified against BSE filings as noted.

## Post-dive watch (added 05-Dec-2026)
- **Orient Paper (ORIENTPPR, CK Birla group) credit rating downgraded, 03-Dec-2026** (NSE filing; the PDF returned HTTP 503 to the cloud and the
  agency rationale was not found — unread). Context: Orient Paper reported losses in the Dec-2025 quarter (pre-tax ≈ −₹31 cr, MarketsMojo, single
  source). Globally, Moody's downgraded **Sappi** (28-Nov-2026, TimesLive) on mounting debt. Read: sector stress at the cycle low is spreading to
  weaker balance sheets; consistent with our normalised (not trailing) view and with the S3/ICR watch on JKPAPER. Action: read the ORIENTPPR
  rationale when NSE serves it (Pi or retry); if it cites realisations/imports, it bears on the JKPAPER Q3 FY27 ≥ ₹90 cr call (P 0.55).
- **Consensus (filled 05-Dec-2026; the dive's run errored):** `consensus.py JKPAPER.NS` → prev close ₹355.55, trailing P/E 18.3, **forward P/E 6.0
  from 2 analysts (next FY)** → implied forward EPS ≈ ₹59, about 2x our normalised ₹30 and 3x TTM. Single source (Yahoo), thin coverage: L47 says
  thin-coverage consensus tends to be optimistic — this is the season test case. If consensus is right, the FY28 ≥ ₹550 cr call (P 0.35) is too
  low; if L47 is right, it is fine. No call edited (frozen); logged for scoring.
